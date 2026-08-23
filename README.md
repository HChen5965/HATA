# HATA 老井再评价后端代码包 (Existed Wells Re-assessment Engine)

## 1. 简介 (Overview)
本代码包包含 **HATA 井筒运维与老井再评价系统** 的完整后端 Python 引擎与 Neo4j Cypher 动静态本体图谱 Schema。
严格遵循 **SPE-234438-MS** 标准与 **HATA 2026** 最新架构设计。

---

## 2. 包含文件目录 (Directory Structure)
- `main.py`: FastAPI REST API 服务器，提供老井再评价评估接口与 HIL 交互端点。
- `hata_agents.py`: Dynamic Three-Agent 协同引擎 (Planner, Traveller, Supervisor) 与 HIL 弱干预算法。
- `log_interpolation.py`: 测井曲线插值重构算法 (AC 崩塌修补) 与四性关系评价。
- `ontology_schema.cypher`: Neo4j 动静态本体知识图谱 Schema 与 Cypher 查询脚本。
- `requirements.txt`: 后端依赖包清单。
- `README.md`: 本使用指南说明文件。

---

## 3. 快速启动指南 (Quick Start)

### 步骤 1: 创建虚拟环境并安装依赖
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 步骤 2: 启动 FastAPI REST API 服务器
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
服务启动后，访问浏览器接口文档：[http://localhost:8000/docs](http://localhost:8000/docs)

---

## 4. 核心 API 端点示例 (API Endpoints)

### (1) 老井再评价自主评估
**POST** `/api/v1/reassessment/evaluate`
```json
{
  "well_id": "Zhao 101",
  "formation": "Shihezi Formation He 8 Member",
  "intent_description": "召101井石盒子组盒8段剩余气再评价"
}
```

### (2) HIL 人工弱干预校准
**POST** `/api/v1/hil/intervene`
```json
{
  "well_id": "Zhao 101",
  "human_prompt": "对于召101井，请增加 15% 螯合酸浸泡措施并校准产气量预测",
  "interaction_rounds": 20,
  "mode": "reassessment"
}
```

---

## 5. 版权与致谢 (License)
CNPC & HATA Agentic OS Team 2026.
