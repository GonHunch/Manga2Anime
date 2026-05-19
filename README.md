# Manga2Video

Автоматизация: Разделение сканов манги на панели, генерация аудиореплик с помощью Bark, создание аниме-видео с помощью модели Stable Video Diffusion.

## Быстрый старт

### Клонируем и устанавливаем зависимости
```bash
git clone https://github.com/yourname/Manga2Anime.git
cd Manga2Anime
pip install -r requirements.txt
pip install git+https://github.com/ragavsachdeva/magiv3.git
pip install git+https://github.com/suno-ai/bark.git
```

### Запуск пайплайна на примере
```bash
python scripts/run_pipeline.py --input_dir examples/example_manga --transcript examples/example_transcript.txt --output_dir output/
```

## Инференс

Инференсный colab файл доступен в файле `/notebooks/Manga2Anime_pipeline.ipynb`.
