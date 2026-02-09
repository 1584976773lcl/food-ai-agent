"""
vision.py

作用：
负责对输入图片进行食物识别（Computer Vision 模块）。

职责：
- 使用 HuggingFace 的图像分类模型识别食物
- 将图片转换为食品名称（英文）
- 输出用于后续 USDA 查询的基础食物标签

说明：
这是“感知层（Perception Layer）”，负责“看图识物”。
"""

from transformers import pipeline

classifier = pipeline("image-classification", model="google/vit-base-patch16-224")

def recognize_food(image_path):
    results = classifier(image_path)
    raw_label = results[0]["label"]
    clean_label = raw_label.split(",")[0].strip()
    return clean_label
