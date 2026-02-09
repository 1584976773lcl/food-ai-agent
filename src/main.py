"""
main.py

作用：
作为项目主逻辑入口，负责启动 Agent Pipeline 并展示输出结果。

职责：
- 调用 Agent 执行完整流程
- 统一输出识别与营养结果
- 作为 CLI / 服务入口的核心控制器

说明：
这是“控制层（Controller Layer）”。
"""

from src.agent import agent_pipeline

def run(image_path):
    result = agent_pipeline(image_path)

    print("\n===== RESULT =====")
    for k, v in result.items():
        print(f"{k}: {v}")
