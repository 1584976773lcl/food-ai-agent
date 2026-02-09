"""
run.py

作用：
项目启动入口，用于从命令行运行整个 Food AI Pipeline。

职责：
- 指定测试图片路径
- 调用 main.py 启动完整流程

说明：
这是项目的“启动脚本（Bootstrap Entry）”。
"""

from src.main import run

if __name__ == "__main__":
    run("images/food_pisha.png")
