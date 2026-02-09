"""
config.py

作用：
集中管理项目配置与密钥加载（如 USDA API Key、环境变量等），
避免在业务代码中硬编码敏感信息，提升安全性与可维护性。

职责：
- 加载 .env 环境变量
- 提供全局配置项给其他模块使用
"""

import os
from dotenv import load_dotenv

load_dotenv()

USDA_API_KEY = os.getenv("USDA_API_KEY")
