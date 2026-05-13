import os
from PIL import Image
import torch
from torchvision import transforms
from magiv3 import Magi  # pip install git+https://github.com/ragavsachdeva/magiv3.git

def auto_split_to_panels(
    chapter_pages_paths,
    panels_dir='panels',
    magi_ckpt='magiv3.pth',
    device='cuda' if torch.cuda.is_available() else 'cpu'
):
    os.makedirs(panels_dir, exist_ok=True)
    panel_image_paths = []

    # 1. Загружаем модель Magi
    model = Magi(weights_path=magi_ckpt, device=device)

    # 2. Преобразования для картинки
    preprocess = transforms.Compose([
        transforms.ToTensor(),
    ])

    for page_idx, page_file in enumerate(chapter_pages_paths):
        page_img = Image.open(page_file).convert('RGB')

        # 3. Инференс
        panels_bboxes = model.get_panels_bbox(page_img)

        for panel_idx, bbox in enumerate(panels_bboxes):
            x0, y0, x1, y1 = map(int, bbox)
            panel_img = page_img.crop((x0, y0, x1, y1))

            page_base = os.path.splitext(os.path.basename(page_file))[0]
            panel_path = os.path.join(
                panels_dir,
                f"{page_base}_panel_{panel_idx+1}.png"
            )
            panel_img.save(panel_path)
            panel_image_paths.append((panel_path, page_file, panel_idx, bbox))

    print(f'Сохранено {len(panel_image_paths)} панелей.')
    return panel_image_paths