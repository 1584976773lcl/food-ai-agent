"""
usda.py

作用：
连接 USDA FoodData Central API，查询食品营养数据（如卡路里）。

职责：
- 根据食物名称搜索 USDA 数据库
- 提取卡路里与基础营养信息
- 将原始 API 数据转换为结构化结果返回

说明：
这是“数据层（Data Layer）”，负责从权威营养数据库获取食品信息。
"""

import requests
from config import USDA_API_KEY

BASE_URL = "https://api.nal.usda.gov/fdc/v1/foods/search"

def search_food(food_name):
    params = {
        "query": food_name,
        "pageSize": 1,
        "api_key": USDA_API_KEY
    }

    res = requests.get(BASE_URL, params=params)
    data = res.json()

    if not data.get("foods"):
        return None

    food = data["foods"][0]
    nutrients = food.get("foodNutrients", [])

    calories = None
    for n in nutrients:
        if n["nutrientName"] == "Energy":
            calories = n["value"]

    return {
        "name": food["description"],
        "calories": calories,
        "brand": food.get("brandName")
    }
