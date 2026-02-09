"""
agent.py

作用：
实现 AI Agent 调度逻辑，将多个模块串联为智能流水线。

职责：
- 调用 Vision 模块识别食物
- 对识别结果进行语义清洗与规范化
- 调用 USDA 模块查询营养信息
- 统一整理并输出最终智能结果

说明：
这是“决策层（Agent Layer）”，负责协调多个工具并做中间推理。
"""

from src.vision import recognize_food
from src.usda import search_food

def normalize_food_name(name):
    name = name.lower()
    name = name.replace("pie", "")
    name = name.replace("food", "")
    return name.strip()

def agent_pipeline(image_path):
    print("📸 Loading image...")

    raw_food = recognize_food(image_path)
    print("🧠 Vision detected:", raw_food)

    normalized_food = normalize_food_name(raw_food)
    print("🧹 Normalized food:", normalized_food)

    print("🥗 Querying USDA...")
    nutrition = search_food(normalized_food)

    if not nutrition:
        return {
            "food": raw_food,
            "error": "No nutrition data found"
        }

    return {
        "food": nutrition["name"],
        "calories": nutrition["calories"],
        "brand": nutrition["brand"]
    }
