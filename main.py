"""
HATA Wellbore Evaluation System - FastAPI REST Backend
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from hata_agents import PlannerAgent, TravellerAgent, SupervisorAgent

app = FastAPI(title="HATA Wellbore Evaluation API", version="1.0.0")

planner = PlannerAgent()
traveller = TravellerAgent()
supervisor = SupervisorAgent()

@app.get("/")
def read_root():
    return {"system": "HATA Wellbore Evaluation System", "status": "Active", "wells_loaded": 45}

@app.post("/api/v1/evaluate-well")
def evaluate_well(well_id: str, event_type: str):
    candidates = planner.sample_candidate_paths(well_id, event_type)
    best_candidate = min(candidates, key=lambda x: x["fit_score"])
    validation = supervisor.validate_and_update(best_candidate)
    return {
        "well_id": well_id,
        "event_type": event_type,
        "selected_strategy": best_candidate,
        "validation": validation
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
