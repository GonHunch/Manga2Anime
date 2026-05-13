
import os
import numpy as np
from tqdm import tqdm
from PIL import Image
from moviepy.editor import VideoFileClip, concatenate_videoclips, CompositeAudioClip, ImageSequenceClip, AudioFileClip
import torch

from diffusers import StableVideoDiffusionPipeline

from TTS.api import TTS

class VideoGenerator:
    def __init__(self, pipe_model="stabilityai/stable-video-diffusion-img2vid", device="cuda", frame_count=14, out_dir="video/panels"):
        self.frame_count = frame_count
        self.out_dir = out_dir
        os.makedirs(self.out_dir, exist_ok=True)
        self.pipe = StableVideoDiffusionPipeline.from_pretrained(
            pipe_model, torch_dtype=torch.float16
        ).to(device)

    def pil2vid(self, pil_img, text_prompt):
        res = self.pipe(
            image=pil_img,
            prompt=text_prompt,
            num_frames=self.frame_count,
        )
        return res.frames[0]

    def generate_video(self, panel_replicas, panel_replicas_text, audio=True, out_fname='final_manga_dubbed.mp4'):
        video_results = {}
        audio_results = {}

        for img_path in tqdm(sorted(panel_replicas.keys())):
            pil_img = Image.open(img_path).convert("RGB").resize((576, 320))
            out_frames = self.pil2vid(pil_img, panel_replicas[img_path])

            video_file = os.path.join(
                self.out_dir,
                os.path.basename(img_path).replace('.png', '.mp4').replace('.jpg', '.mp4')
            )
            wavfile = None
            if audio:
                replica_text = panel_replicas_text.get(img_path, "")
                wavfile = self.text2audio(replica_text)
                audio_results[img_path] = wavfile

            clip = ImageSequenceClip([np.array(frame) for frame in out_frames], fps=8)
            if audio and wavfile is not None and os.path.exists(wavfile):
                audioclip = AudioFileClip(wavfile)
                clip = clip.set_audio(audioclip)
            clip.write_videofile(video_file, audio=audio, verbose=False, logger=None)
            video_results[img_path] = video_file

        def natural_key(path):
            name = os.path.basename(path).replace(".png", "")
            if "_panel_" in name:
                page, panel = name.split("_panel_")
            else:
                page, panel = name.split("_panel_")
            return int(page), int(panel)

        sorted_keys = sorted(panel_replicas.keys(), key=natural_key)

        clips = []
        for fname in sorted_keys:
            vid = VideoFileClip(video_results[fname])
            clips.append(vid)

        final = concatenate_videoclips(clips)
        final.write_videofile(out_fname, audio_codec="aac")

        for wav in audio_results.values():
            if os.path.exists(wav):
                os.remove(wav)
        return out_fname