import os
import soundfile as sf
from bark import SAMPLE_RATE, generate_audio

def generate_audio_files(panel_transcripts, generate_audio, sample_rate=SAMPLE_RATE, out_dir='audio'):
    os.makedirs(out_dir, exist_ok=True)
    results = []
    for panel_path, reps in panel_transcripts.items():
        panel_base = os.path.basename(panel_path)
        for i, (char, text) in enumerate(reps):
            audio_arr = generate_audio(text)
            out_wav = os.path.join(out_dir, f"{os.path.splitext(panel_base)[0]}_{i+1}.wav")
            sf.write(out_wav, audio_arr, sample_rate)
            results.append((out_wav, char, text))
    print("Аудиофайлы готовы.")
    return results