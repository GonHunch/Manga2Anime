import os
from collections import defaultdict
import numpy as np
from PIL import Image
from images import auto_split_to_panels


def bbox_center(bbox):
    x0, y0, x1, y1 = bbox
    return ((x0 + x1)/2, (y0 + y1)/2)

def bbox_contains(panel_bbox, obj_bbox):
    cx, cy = bbox_center(obj_bbox)
    x0, y0, x1, y1 = panel_bbox
    return (x0 <= cx <= x1) and (y0 <= cy <= y1)

def match_text_to_bubble(bubble_bbox, ocr_bboxes):
    cx, cy = bbox_center(bubble_bbox)
    dists = [
        ((cx - bbox_center((bx0, by0, bx1, by1))[0])**2 + (cy - bbox_center((bx0, by0, bx1, by1))[1])**2)**0.5
        for bx0, by0, bx1, by1 in ocr_bboxes
    ]
    return int(np.argmin(dists))


panel_image_paths = auto_split_to_panels(chapter_pages_paths, detect_panels_func)
panel_transcripts = defaultdict(list)

for panel_path, page_path, panel_idx, panel_bbox in panel_image_paths:
    det = detect_bubbles_and_ocr(page_path)
    bubbles = det['texts']
    ocr_bboxes = det['bboxes']
    ocr_texts = det['ocr_texts']
    text2char = {text_idx: char_idx for text_idx, char_idx in det['text_character_associations']}
    mask = det['is_essential_text']

    panel_bbox_int = list(map(int, panel_bbox))
    # находим текстовые баблы, центр которых попадает внутрь панели
    for i, bubble_bbox in enumerate(bubbles):
        if not mask[i]:
            continue
        if bbox_contains(panel_bbox_int, bubble_bbox):
            char_idx = text2char.get(i, None)
            speaker = f"char_{char_idx}" if char_idx is not None else "unsure"
            try:
                j = match_text_to_bubble(bubble_bbox, ocr_bboxes)
                text = ocr_texts[j]
            except Exception as ex:
                text = "<NO_TEXT_FOUND>"
            panel_transcripts[panel_path].append((speaker, text))

with open("panel_transcript.txt", "w", encoding="utf-8") as f:
    for panel_path, reps in panel_transcripts.items():
        for speaker, text in reps:
            f.write(f"{panel_path} <{speaker}>: {text}\n")

print("Транскрипция по панелям сохранена в panel_transcript.txt")