# HATA Wellbore Evaluation System
> **Human- and Entity-Centric Agentic Travelling Approach (HATA) for Shale Oil Asset Lifecycle Management**

## 📖 Overview
This repository contains the complete implementation of the **HATA** dynamic-static ontology system for shale oil wellbore maintenance and asset lifecycle evaluation.

### Core Mathematical Formulations:
1. **Static Ontology Base ($O_S$)**:
   $$O_S = {W, B, E, RS}$$
   Where $W$ = Wells, $B$ = Wellbore Equipment, $E$ = Events, $RS$ = Static Relations.

2. **Planner Candidate Sampling ($P$)**:
   $$P = {p_1, p_2, ..., p_t mid Fit(p_t, E_{current}, O_S) ge delta}$$

3. **Traveller Multi-Objective Loss Function ($F(p_t)$)**:
   $$F(p_t) = omega_1 C(p_t) + omega_2 T(p_t) + omega_3 Q(p_t) + omega_4 L(p_t)$$

4. **Supervisor Dynamic Update ($O_D$)**:
   $$O_D = O_S cup {P_{best}, S_{best}, M_{best}, C_{best}}$$

5. **Human-in-the-Loop Weak Intervention ($O_D'$)**:
   $$O_D' = O_D oplus H(I_H)$$

---

## 🛠️ Project Structure
```
├── main.py                  # FastAPI Backend REST API
├── hata_agents.py           # Planner, Traveller & Supervisor Agent Core
├── ontology_schema.cypher   # Neo4j Knowledge Graph Creation Scripts
├── requirements.txt         # Python Dependencies
├── Dockerfile               # Container Deployment Config
└── frontend/
    └── index.html           # Full Interactive Web Interface
```

## 🚀 Quick Start
```bash
# 1. Clone repository
git clone https://github.com/your-org/hata-wellbore-evaluation.git
cd hata-wellbore-evaluation

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run FastAPI backend server
uvicorn main:app --reload --port 8000
```

Open `frontend/index.html` in your browser or serve via web server.

<img width="2207" height="992" alt="e68650a6-a1a2-426c-b011-7a64c175e806" src="https://github.com/user-attachments/assets/1f682ec0-b813-44f6-859c-c4d81aeecbca" />
<img width="2142" height="1330" alt="ae2a815c-612a-449e-8da3-aa3d3a40d7f7" src="https://github.com/user-attachments/assets/ecad25de-c7e6-4e32-9513-8bc7a2060d02" />


