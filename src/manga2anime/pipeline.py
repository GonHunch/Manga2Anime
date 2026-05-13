from .images import auto_split_to_panels
from .transcript import parse_transcript
from .tts import generate_audio_files
from .video import VideoGenerator

class Manga2AnimePipeline:
    def run(self, input_dir, transcript_path, output_dir):
        panel_replicas = auto_split_to_panels(input_dir, output_dir)
        panel_replicas_text = parse_transcript(transcript_path)
        audio_paths = generate_audio_files(panel_replicas, output_dir)
        video_gen = VideoGenerator()
        video_gen.generate_video(panel_replicas, panel_replicas_text, output_dir)

