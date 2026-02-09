# Food AI Agent 🍔🤖  
**Food Image Recognition + Nutrition Analysis (USDA)**

一个基于 AI Agent 的智能食物识别系统：  
支持从图片中识别食物，并自动查询 USDA 官方营养数据库，返回卡路里等营养信息。

---

## ✨ 功能 Features

- 📸 从图片中自动识别食物（Vision AI）
- 🧠 Agent 自动清洗与规范化食品名称
- 🥗 调用 USDA FoodData Central API 查询营养数据
- 🔢 输出卡路里（Calories）与品牌信息
- 🏗 模块化工程结构，适合扩展为 Web / App / API
- 🆓 核心功能完全免费（无 OpenAI 依赖）

---

## 🧩 技术架构 Architecture

**Pipeline：**


**模块分层：**

- Perception Layer（感知层） → 图像识别
- Agent Layer（决策层） → 食物名称规范化与调度
- Data Layer（数据层） → USDA 营养查询
- Controller Layer（控制层） → 主流程与输出

---

## 📁 项目结构 Project Structure


---

## ⚙️ 环境安装 Installation

### 1️⃣ 创建虚拟环境（可选）

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
