import argparse
from src.manga2anime.pipeline import Manga2AnimePipeline

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input_dir', required=True, help='Папка с изображениями манги')
    parser.add_argument('--transcript', required=False, help='Путь к transcript.txt')
    parser.add_argument('--output_dir', default='output', help='Куда сохранить результат')
    args = parser.parse_args()

    pipeline = Manga2AnimePipeline()
    pipeline.run(args.input_dir, args.transcript, args.output_dir)