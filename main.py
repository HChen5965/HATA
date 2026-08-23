"""
HATA Existed Wells Re-assessment REST API Server
FastAPI backend implementing SPE-234438-MS & HATA Preprint 2026.
Focuses on mature well potential re-evaluation, logging curve repair,
and Human-in-the-Loop (HIL) agentic decision support.
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

from hata_agents import StaticOntology, DynamicOntology, PlannerAgent, TravellerAgent, SupervisorAgent, HILEngine
from log_interpolation import LogInterpolationEngine

app = FastAPI(
    title="HATA Dual-Engine API Server",
    description="Agentic Travelling Ontology System for Wellbore Maintenance & Existed Wells Re-assessment",
    version="2.0.0"
)

# Enable CORS for browser access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Agent Swarm & Log Engines
planner = PlannerAgent(delta_threshold=0.80)
traveller = TravellerAgent(w1=0.35, w2=0.25, w3=0.25, w4=0.15)
supervisor = SupervisorAgent()
hil_engine = HILEngine(alpha=0.90)
log_engine = LogInterpolationEngine()

class WellboreOMRequest(BaseModel):
    well_id: str = Field(..., example="Yue59-010")
    fault_type: str = Field(..., example="Pump leakage")
    submergence_m: float = Field(..., example=165.0)

class ExistedWellReassessmentRequest(BaseModel):
    well_id: str = Field(..., example="Zhao 101")
    formation: str = Field(..., example="Shihezi Formation He 8 Member")
    intent_description: str = Field(..., example="Evaluate remaining gas potential in Well Zhao 101")

class HILInterventionRequest(BaseModel):
    well_id: str
    human_prompt: str
    interaction_rounds: int = Field(default=20, example=20)
    mode: str = Field(default="reassessment", example="reassessment")

@app.get("/")
def read_root():
    return {
        "system": "HATA Dual-Engine System",
        "status": "Active",
        "supported_scenarios": [
            "1. Shale Oil Wellbore Operations & Maintenance (O&M Fault Diagnostics)",
            "2. Existed Wells Re-assessment & Potential Discovery (Logging Data Reconstruction)"
        ],
        "version": "2.0.0 (SPE-234438-MS & HATA 2026 Aligned)"
    }

@app.post("/api/v1/wellbore/evaluate")
def evaluate_wellbore_om(req: WellboreOMRequest):
    """Scenario 1: Evaluates shale oil wellbore maintenance faults (Pump leakage, wax, scaling)."""
    static_base = StaticOntology(
        wells=[{"well_id": req.well_id, "submergence": req.submergence_m}],
        events=[{"type": req.fault_type, "severity": "HIGH"}]
    )
    
    # 1. Planner Agent samples paths
    candidates = planner.sample_wellbore_om_paths(req.well_id, req.fault_type)
    best_candidate = candidates[0]
    
    # 2. Traveller retrieves analogous wells
    analogous = traveller.retrieve_analogous_wells(req.well_id, n=5)
    
    # 3. Supervisor validates & builds Dynamic Ontology OD
    dyn_ontology = supervisor.validate_and_build_dynamic_ontology(static_base, best_candidate, req.well_id, mode="om")
    
    return {
        "well_id": req.well_id,
        "mode": "WELLBORE_OM",
        "candidate_paths": candidates,
        "selected_p_best": dyn_ontology.p_best,
        "s_best_procedure": dyn_ontology.s_best,
        "c_best_economic": dyn_ontology.c_best,
        "analogous_wells": analogous,
        "mcp_code": dyn_ontology.mcp_extraction_code
    }

@app.post("/api/v1/reassessment/evaluate")
def evaluate_existed_well(req: ExistedWellReassessmentRequest):
    """Scenario 2: Evaluates existed mature wells (e.g., Zhao 101) for potential re-discovery."""
    static_base = StaticOntology(
        wells=[{"well_id": req.well_id, "formation": req.formation}],
        events=[{"type": "EXISTED_WELL_REASSESSMENT", "intent": req.intent_description}]
    )

    # 1. Reconstruct missing log curves (e.g. AC curve collapse)
    df_reconstructed = log_engine.reconstruct_missing_log_curves(req.well_id)
    potential_zones = log_engine.evaluate_potential_zones(df_reconstructed)

    # 2. Planner Agent samples paths
    candidates = planner.sample_existed_well_reassessment_paths(req.well_id, req.formation)
    best_candidate = candidates[0]

    # 3. Traveller generates "Reasonable Imagination"
    imagination = traveller.generate_reasonable_imagination(req.well_id, req.formation)

    # 4. Supervisor validates & builds Dynamic Ontology OD
    dyn_ontology = supervisor.validate_and_build_dynamic_ontology(static_base, best_candidate, req.well_id, mode="reassessment")

    return {
        "well_id": req.well_id,
        "mode": "EXISTED_WELL_REASSESSMENT",
        "intent": req.intent_description,
        "log_curve_reconstruction_summary": {
            "total_depth_points": len(df_reconstructed),
            "interpolated_ac_collapse_points": int(df_reconstructed["COLLAPSE_INTERPOLATED"].sum()),
            "potential_zones": potential_zones
        },
        "candidate_paths": candidates,
        "selected_p_best": dyn_ontology.p_best,
        "reasonable_imagination_node": imagination,
        "s_best_procedure": dyn_ontology.s_best,
        "c_best_economic": dyn_ontology.c_best,
        "mcp_code": dyn_ontology.mcp_extraction_code
    }

@app.post("/api/v1/hil/intervene")
def hil_intervene(req: HILInterventionRequest):
    """Applies HIL Weak Prompt Intervention Dfinal = alpha*Dagent + (1-alpha)*Ihuman."""
    static_base = StaticOntology(wells=[{"well_id": req.well_id}])
    best_candidate = {"path_id": "P1", "action": "Base Strategy"}
    
    dyn_ontology = supervisor.validate_and_build_dynamic_ontology(static_base, best_candidate, req.well_id, mode=req.mode)
    calibrated_ontology = hil_engine.apply_weak_intervention(dyn_ontology, req.human_prompt, req.interaction_rounds)

    return {
        "well_id": req.well_id,
        "hil_calibrated": True,
        "interaction_rounds": req.interaction_rounds,
        "calibrated_p_best": calibrated_ontology.p_best,
        "calibrated_procedure": calibrated_ontology.s_best
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
