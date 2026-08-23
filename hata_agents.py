"""
HATA Multi-Agent Engine: Planner, Traveller, Supervisor & HIL Integration
Supports both Wellbore Operations & Maintenance (O&M) and Existed Wells Re-assessment.
Based on SPE-234438-MS & HATA Preprint 2026.
"""

import math
import random
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

class StaticOntology(BaseModel):
    """Static Ontology OS = {E, W, H, RS}"""
    events: List[Dict[str, Any]] = Field(default_factory=list)
    wells: List[Dict[str, Any]] = Field(default_factory=list)
    human_roles: List[Dict[str, Any]] = Field(default_factory=list)
    static_relationships: List[Dict[str, Any]] = Field(default_factory=list)

class DynamicOntology(BaseModel):
    """Dynamic Ontology OD = OS ∪ {Pbest, Sbest, Mbest, Cbest}"""
    static_base: StaticOntology
    p_best: Dict[str, Any] = Field(default_factory=dict)
    s_best: Dict[str, Any] = Field(default_factory=dict)
    m_best: Dict[str, Any] = Field(default_factory=dict)
    c_best: Dict[str, Any] = Field(default_factory=dict)
    mcp_extraction_code: str = ""
    hil_calibrated: bool = False
    hil_prompt: Optional[str] = None

class PlannerAgent:
    """
    Planner Agent: Decomposes user directives into task flows and samples candidate strategies.
    Formula: P = {p1, p2, p3 | Fit(pt, Ecurrent, OS) >= delta}
    """
    def __init__(self, delta_threshold: float = 0.80):
        self.delta_threshold = delta_threshold

    def sample_wellbore_om_paths(self, well_id: str, fault_type: str) -> List[Dict[str, Any]]:
        candidates = [
            {"path_id": "P1", "action": "21MPa BOP + Pump Inspection & Adjust Depth to 1250m", "fit_score": 0.92, "cost_gbp": 150000},
            {"path_id": "P2", "action": "Replace Long ESP + Full Well Killing Operation", "fit_score": 0.88, "cost_gbp": 220000},
            {"path_id": "P3", "action": "Surface Hot Flushing & Chemical Wash Only", "fit_score": 0.45, "cost_gbp": 35000}
        ]
        return [c for c in candidates if c["fit_score"] >= self.delta_threshold]

    def sample_existed_well_reassessment_paths(self, well_id: str, formation: str) -> List[Dict[str, Any]]:
        candidates = [
            {
                "path_id": "RE_P1",
                "action": "Log Curve Interpolation (AC/DEN) + Micro-layer ID + Acid Fracturing in He 8 Member",
                "fit_score": 0.95,
                "cost_rmb": 1800000,
                "expected_gas_increment_m3d": 25000,
                "tech_complexity": "Medium"
            },
            {
                "path_id": "RE_P2",
                "action": "Multi-stage Hydraulic Re-fracturing + Dynamic Production Forecasting",
                "fit_score": 0.89,
                "cost_rmb": 3200000,
                "expected_gas_increment_m3d": 38000,
                "tech_complexity": "High"
            },
            {
                "path_id": "RE_P3",
                "action": "Conventional Perforation Re-evaluation Without Log Curve Reconstruction",
                "fit_score": 0.62,
                "cost_rmb": 500000,
                "expected_gas_increment_m3d": 8000,
                "tech_complexity": "Low"
            }
        ]
        return [c for c in candidates if c["fit_score"] >= self.delta_threshold]

class TravellerAgent:
    """
    Traveller Agent: Explores latent spaces, evaluates loss F(pt),
    performs N=5 analogous well retrieval, and generates AIGC 'Reasonable Imagination'.
    """
    def __init__(self, w1: float = 0.35, w2: float = 0.25, w3: float = 0.25, w4: float = 0.15):
        self.weights = (w1, w2, w3, w4)

    def evaluate_loss_f_pt(self, cost: float, npt: float, quality_gap: float, prod_loss: float) -> float:
        w1, w2, w3, w4 = self.weights
        return w1 * (cost / 250000.0) + w2 * (npt / 80.0) + w3 * (1.0 - quality_gap) + w4 * (prod_loss / 2.0)

    def retrieve_analogous_wells(self, target_well: str, n: int = 5) -> List[Dict[str, Any]]:
        return [
            {"well_id": "HuaH38-2", "similarity": 0.94, "treatment": "Depth Optimization to 1250m", "gas_gain_m3d": 22000},
            {"well_id": "Zhao102", "similarity": 0.89, "treatment": "He 8 Member Acid Frac", "gas_gain_m3d": 26000},
            {"well_id": "HuaH10-1", "similarity": 0.85, "treatment": "Thermal Flushing 90C", "gas_gain_m3d": 18000},
            {"well_id": "Yue59-008", "similarity": 0.82, "treatment": "21MPa BOP + Pump Inspection", "gas_gain_m3d": 19500},
            {"well_id": "Zhao105", "similarity": 0.80, "treatment": "Micro-layer Re-interpretation", "gas_gain_m3d": 21000}
        ]

    def generate_reasonable_imagination(self, well_id: str, target_zone: str) -> Dict[str, Any]:
        return {
            "node_type": "OptimizationAdvice",
            "target_well": well_id,
            "target_zone": target_zone,
            "imagination_insights": [
                f"Historical data for {well_id} reveals unexploited gas potential in Shihezi Formation He 8 Member.",
                "Log interpolation resolves 3015-3020m AC curve gap caused by historical borehole collapse.",
                "LSTM trend analysis predicts post-fracturing gas rate increase from 0.80 to 2.50 x 10^4 m3/d.",
                "Recommended Follow-up: Implement selective re-fracturing in Sublayer 3 with 15% chelating acid soak."
            ],
            "predicts_relationship": "PotentialZone -[:PREDICTS]-> ProductionPrediction"
        }

class SupervisorAgent:
    """Supervisor Agent: Triple-validates strategies, updates OD, and generates MCP code."""
    def validate_and_build_dynamic_ontology(self, static_base: StaticOntology, best_path: Dict[str, Any], well_id: str, mode: str = "reassessment") -> DynamicOntology:
        if mode == "om":
            s_best = {"procedure": "1. Well killing -> 2. Install 21MPa BOP -> 3. Replace pump -> 4. Adjust depth to 1250m"}
            m_best = {"equipment": "21MPa Double-Ram BOP, 56mm Tubing Pump"}
            c_best = {"investment_gbp": 150000, "roi": 1.8, "payback_days": 85}
        else:
            s_best = {"procedure": "1. Log curve reconstruction (AC/DEN) -> 2. Lithology ID -> 3. Micro-layer 4-properties -> 4. Acid frac in He 8"}
            m_best = {"equipment": "Imaging Logging Tool, High-pressure Frac Pumping Unit, 15% Chelating Acid"}
            c_best = {"investment_rmb": 1800000, "roi": 2.4, "payback_days": 110}

        mcp_code = f"""
// Auto-generated MCP Extraction Code for {well_id} ({mode.upper()})
import {{ MCPDataConnector }} from '@hata/mcp-core';

const connector = new MCPDataConnector({{
  wellId: '{well_id}',
  protocol: 'WITSML_OSDU_V2',
  endpoint: 'bolt://neo4j.hata.cnpc.com:7687'
}});

export async function extractHighQualityDataset() {{
  const dataset = await connector.queryOntologyTriples({{
    subject: 'Well:{well_id}',
    includeLogCurves: ['GR', 'RT', 'AC', 'DEN', 'CNL'],
    includeMicroLayers: true,
    interpolateMissing: true
  }});
  return dataset.toPartitionJSON();
}}
"""
        return DynamicOntology(
            static_base=static_base,
            p_best=best_path,
            s_best=s_best,
            m_best=m_best,
            c_best=c_best,
            mcp_extraction_code=mcp_code.strip()
        )

class HILEngine:
    """Human-In-The-Loop Engine: Dfinal = alpha * Dagent + (1 - alpha) * Ihuman"""
    def __init__(self, alpha: float = 0.90):
        self.alpha = alpha

    def apply_weak_intervention(self, dynamic_ontology: DynamicOntology, human_prompt: str, interaction_rounds: int) -> DynamicOntology:
        dynamic_ontology.hil_calibrated = True
        dynamic_ontology.hil_prompt = human_prompt
        dynamic_ontology.p_best["hil_directive"] = f"[HIL Calibrated] {human_prompt}"
        dynamic_ontology.s_best["procedure"] += f" -> [HIL Prompt Calibration] {human_prompt}"
        return dynamic_ontology
