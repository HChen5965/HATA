name: hata-wellbore-reassessment-and-om
version: 2.2.0
title: Human- and Entity-Centric Agentic Travelling Approach (HATA) Skill Specification
description: |
Autonomous log curve reconstruction (AC/DEN collapse interpolation), 4-properties evaluation,
multi-agent strategy planning (Planner/Traveller/Supervisor), Human-in-the-Loop (HIL)
calibration, and autonomous skill self-evolution for mature wells re-assessment and wellbore O&M.
authors:

* Department of Data and AI, Kunlun Digital Technology, CNPC

* HATA Agentic OS Core Team
  tools_required:

* log_interpolation_engine

* neos_cypher_graph_connector

* mcp_dataset_exporter

* hil_weak_intervention_calibrator

* skill_evolution_evaluator

# HATA Agent Skill Specification: Asset Lifecycle Management & Wells Re-assessment

## 1. Supported Foundation Models

This skill specification is optimized for and compatible with the following enterprise foundation model families:

* **OpenAI Series**:

  * **Supported Versions**: GPT-4o, GPT-4.5, GPT-5

  * **Capabilities Used**: Structured Output (JSON Schema Mode), Tool Call Chain, Function Calling, Reasoning

* **Google Gemini Series**:

  * **Supported Versions**: Gemini 1.5 Pro, Gemini 2.0 Flash, Gemini 3 Flash

  * **Capabilities Used**: Multimodal Context Window, Fast Inference Execution, System Instructions, Direct Code Execution

* **DeepSeek Series**:

  * **Supported Versions**: DeepSeek-V3, DeepSeek-R1, DeepSeek-V4

  * **Capabilities Used**: Deep Mathematical Reasoning, Multi-Agent Orchestration, Code Generation, Autonomous Self-Correction

## 2. Domain Context & Mathematical Formulations

This skill operationalises the **HATA Dynamic-Static Ontology Framework** across two primary scenarios:

1. **Existed Wells Re-assessment & Potential Discovery**: Tight gas / mature oil wells (e.g. Zhao 101, Zhao 103) requiring logging curve repair, subzone micro-layer 4-properties evaluation, and AIGC production forecasting.

2. **Wellbore Operations & Maintenance (O&M)**: Downhole fault diagnosis (pump leakage, wax deposition, scaling) and workover strategy optimization.

### Core Mathematical Formulations:

* **Static Ontology Base (**$O_S$**)**:

  $$
  O_S = \{E, W, H, R_S\}
  $$

  Where $E$ = Event set, $W$ = Well/Wellbore entities, $H$ = Human-centric roles (Organization, Role, Duty), and $R_S$ = Static semantic relationships.

* **Planner Path Sampling**:

  $$
  P = \{p_1, p_2, ..., p_t \mid Fit(p_t, E_{current}, O_S) \ge \delta\} \quad (\delta = 0.80)
  $$

* **Traveller Latent Space Multi-Objective Loss Function**:

  $$
  F(p_t) = \omega_1 C(p_t) + \omega_2 T(p_t) + \omega_3 Q(p_t) + \omega_4 L(p_t)
  $$

  $$
  \text{where } \omega_1=0.35, \, \omega_2=0.25, \, \omega_3=0.25, \, \omega_4=0.15
  $$

  $$
  P_{best} = \arg\min_{p_t \in P} F(p_t)
  $$

* **Supervisor Dynamic Ontology Update (**$O_D$**)**:

  $$
  O_D = O_S \cup \{P_{best}, S_{best}, M_{best}, C_{best}\}
  $$

* **Human-in-the-Loop (HIL) Weak Intervention (**$O_D'$**)**:

  $$
  D_{final} = \alpha \cdot D_{agent} + (1 - \alpha) \cdot I_{human} \quad (\alpha = 0.90)
  $$

  $$
  O_D' = O_D \oplus H(I_H)
  $$

## 3. Agent Swarm System Prompts

### 3.1 Planner Agent (`hata_planner`)

```yaml
role: Task Orchestration & Candidate Path Sampling
input_schema:
  well_id: string
  intent_or_event: string
  formation_or_subzone: string
instructions: |
  1. Parse user intent (e.g., "Re-evaluate remaining gas potential in Well Zhao 101").
  2. Query static ontology OS for historical completion records, logging curves, and stratigraphy.
  3. Generate at least 3 candidate operational pathways (P1, P2, P3).
  4. Evaluate path fitness score Fit(p_t, E_current, OS).
  5. Reject any path with Fit < 0.80. Output top candidate set P.
```

### 3.2 Traveller Agent (`hata_traveller`)

```yaml
role: Latent Space Exploration, Loss Minimization & Reasonable Imagination
input_schema:
  candidate_paths: array
  well_id: string
  target_zone: string
instructions: |
  1. Execute N=5 historical analogous mature well retrieval based on reservoir similarity (>=0.80).
  2. If logging curves exhibit gaps/corruptions (e.g., AC collapse at 3015-3020m), invoke `reconstruct_log_curves`.
  3. Compute loss F(p_t) across Cost C, NPT T, Quality Q, and Production Loss L.
  4. Select P_best = argmin F(p_t).
  5. Generate AIGC "Reasonable Imagination" nodes (ProductionHistory -> ProductionPrediction -> OptimizationAdvice).
```

### 3.3 Supervisor Agent (`hata_supervisor`)

```yaml
role: Compliance Validation, Dynamic Ontology Update & MCP Code Generation
input_schema:
  selected_p_best: object
  well_id: string
instructions: |
  1. Perform triple validation:
     a. Safety Check: 21MPa BOP installation, wellhead flare line clearance >= 30m.
     b. Technical Feasibility: Equipment matching (56mm tubing pump, chelating acid concentration).
     c. Financial KPI: Budget cap check, ROI calculation, payback period verification.
  2. Construct Dynamic Skeleton: OD = OS U {Pbest, Sbest, Mbest, Cbest}.
  3. Generate Model Control Protocol (MCP) data extraction TypeScript/Python snippet.
```

## 4. Tool Interface Specifications

### Tool 1: `reconstruct_log_curves`

Reconstructs missing or damaged logging curves (AC, DEN, GR, RT) caused by historical borehole collapse using neighbor polynomial regression and Wyllie/Timur 4-properties formulations.

```python
def reconstruct_log_curves(
    well_id: str,
    depth_start: float = 3000.0,
    depth_end: float = 3080.0,
    corrupted_interval: tuple = (3015.0, 3020.0)
) -> dict:
    """
    Interpolates missing acoustic (AC) and density (DEN) curves using neighbor polynomial 
    regression and Wyllie/Timur equations for porosity, permeability, and gas saturation.
    """
    pass
```

### Tool 2: `retrieve_analogous_wells`

Queries the Neo4j graph database for $N=5$ benchmark wells with highest similarity scores ($\ge 0.80$).

```python
def retrieve_analogous_wells(target_well_id: str, target_formation: str, n: int = 5) -> list:
    """
    Queries Neo4j graph database for highest similarity scores (>0.80).
    """
    pass
```

### Tool 3: `generate_mcp_extraction_code`

Outputs Model Control Protocol (MCP) dataset extraction pipeline snippet for WITSML/OSDU V2 integration.

```typescript
import { MCPDataConnector } from '@hata/mcp-core';

export async function extractHighQualityDataset(wellId: string) {
  const connector = new MCPDataConnector({
    wellId: wellId,
    protocol: 'WITSML_OSDU_V2',
    endpoint: 'bolt://neo4j.hata.cnpc.com:7687'
  });
  
  return await connector.queryOntologyTriples({
    subject: `Well:${wellId}`,
    includeLogCurves: ['GR', 'RT', 'AC', 'DEN', 'CNL'],
    includeMicroLayers: true,
    interpolateMissing: true
  });
}
```

## 5. Human-in-the-Loop (HIL) Weak Intervention Protocol

When human engineers supply natural language prompt directives, the skill applies the formula:

$$
D_{final} = 0.90 \cdot D_{agent} + 0.10 \cdot I_{human}
$$

### Calibration Behavior Rules:

1. **Low Level (1–15 interaction rounds)**: Updates procedural steps ($S_{best}$) with explicit prompt text. Completeness Score = 0.75.

2. **Mild Level (15–30 interaction rounds)**: Recalibrates economic payback period and ROI. Completeness Score = 0.85.

3. **High Level (30+ interaction rounds)**: Triggers full dynamic ontology $O_D'$ re-generation, updates candidate path ranking, and recalculates gas production predictions. Completeness Score = 0.95.

## 6. Skill Memory & Knowledge Caveats (`.memory.md`)

* **Caveat 1: Borehole Collapse AC Curve Distortions**:
  Never use raw AC values in collapsed intervals (e.g., 3015–3020m depth) for porosity calculations. Always trigger `reconstruct_log_curves` polynomial regression backed by GR & DEN.

* **Caveat 2: Pump Leakage vs Wax Deposition Dynamometer Cards**:
  Pump leakage produces a thin-bar signature with delayed upstroke loading; wax deposition produces a high-friction fat-top envelope. Recommend 90°C thermal flushing before physical pump pull if wax friction is detected.

* **Caveat 3: Shihezi Formation He 8 Member Stimulation**:
  Acid fracturing with 15% chelating acid increases post-frac gas production from 0.80 to 2.50 $\times 10^4 \text{ m}^3/\text{d}$ in Sublayer 3.

## 7. Verification & Evaluation Benchmarks

| **Metric** | **Target Benchmark** | **Validation Condition** | 
| **User Intent Comprehension** | 100% (10/10 Wells) | Semantic similarity to expert prompt $\ge 0.82$ | 
| **Task Planning Accuracy** | $\ge 90\%$ (9/10 Wells) | Candidate paths contain $S_{best}, M_{best}, C_{best}$ | 
| **Missing Log Interpolation** | 100% Accuracy | Collapsed AC interval (3015–3020m) completely filled | 
| **Safety Compliance Check** | 100% Pass | 21MPa BOP & 30m flare line verified in $S_{best}$ | 
| **Decision Time Reduction** | $\le 10$ Minutes | End-to-end traversal vs 1.5h manual workflow | 

## 8. Skill Framework Autonomous Evolution & Refinement

To sustain high analytical precision across changing reservoir characteristics and evolving field operation protocols, the HATA framework incorporates an autonomous self-evolving skill lifecycle (aligned with the MUSE protocol).

### 8.1 Evolutionary Architecture & Lifecycle Loop

The framework evolution operates in a closed continuous improvement loop across four distinct phases:

1. **Telemetry & Traversal Logging**: Every execution cycle captures agent decision trajectories, Planner path sampling outcomes, Traveller loss computations $F(p_t)$, and human prompt interactions $I_{human}$.

2. **Automated Evaluation Sandbox**: Candidate skill modifications are benchmarked against historical ground-truth well logs and field workover reports in an isolated evaluation environment.

3. **Memory & Caveat Distillation (`.memory.md`)**: Discovered operational edge cases, unexpected logging anomalies, or repeated expert interventions trigger automatic distillation into structured caveats stored in `.memory.md`.

4. **Autonomous Prompt & Parameter Mutation**: A dedicated Meta-Refiner Agent continuously optimizes prompt structures, adjusts loss weights ($\omega_1, \omega_2, \omega_3, \omega_4$), and updates the path fitness rejection threshold ($\delta$).

```text
[ Field Execution Traces & HIL Feedback ]
                   │
                   ▼
┌───────────────────────────────────────────────────┐
│       1. Automated Evaluation Sandbox             │
│   (Pytest Benchmarks & Ground-Truth Verification) │
└───────────────────────────────────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────────────────┐
│       2. Memory Distillation Engine               │
│   (Synthesize New Insights into `.memory.md`)     │
└───────────────────────────────────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────────────────┐
│       3. Meta-Refiner Mutation Loop               │
│   (Prompt Optimization & Weight Recalibration)    │
└───────────────────────────────────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────────────────┐
│       4. Semantic Verification & Gating           │
│   (E_fit Check -> Release v2.2.0 or Rollback)     │
└───────────────────────────────────────────────────┘
```

### 8.2 Mathematical Formulation of Skill Evolution

The overall skill evaluation metric $E_{fit}(S_k)$ for skill candidate version $S_k$ is defined as:

$$
E_{fit}(S_k) = \beta_1 \cdot \text{Acc}(S_k) + \beta_2 \cdot \text{Comp}(S_k) - \beta_3 \cdot \text{Err}(S_k) + \beta_4 \cdot \text{HIL}_{gain}
$$

$$
\text{where } \beta_1 = 0.40, \, \beta_2 = 0.30, \, \beta_3 = 0.20, \, \beta_4 = 0.10
$$

Where:

* $\text{Acc}(S_k)$: Task planning accuracy score across benchmark wells ($\ge 0.90$).

* $\text{Comp}(S_k)$: Structural completeness of the dynamic ontology $O_D$.

* $\text{Err}(S_k)$: Root Mean Square Error (RMSE) of interpolated logging curves (AC/DEN) or safety parameter violations.

* $\text{HIL}_{gain}$: Relative performance boost derived from weak human prompt calibration $I_{human}$.

### 8.3 Autonomous Memory Accumulation & Caveat Synthesis Rules

When an operational trajectory encounters an unmodeled condition or requires high-level HIL intervention ($>30$ interaction rounds), the evolution module triggers caveat distillation:

$$
\text{If } \text{Err}(S_k) > \epsilon \quad \implies \quad \mathcal{M}_{new} = \text{Distill}(\text{Trace}_{failed}, I_{human})
$$

$$
\text{Memory Register: } .memory.md \leftarrow .memory.md \cup \{\mathcal{M}_{new}\}
$$

#### Synthesized Memory Update Example:

```markdown
* **Caveat 4 (Auto-Synthesized): Deep Subsurface Scaling Identification**:
  When Barium/Calcium scaling occurs alongside high dynamic liquid levels, adjust the 
  chelating acid soak duration to minimum 12 hours before pumping restart.
```

### 8.4 Versioning Control, Verification Gating & Safe Rollback

* **Promotion Gate Condition**: An evolved skill candidate $S_{k+1}$ is promoted to active production release only if:

  $$
  E_{fit}(S_{k+1}) \ge E_{fit}(S_k) + \gamma \quad (\gamma = 0.05)
  $$

* **Safe Rollback Protocol**: If operational field validation yields semantic similarity $< 0.80$ or triggers safety check failures on 2 consecutive wells, the agent system automatically rolls back to the previous stable release version ($v2.1.0$).

*HATA Agent Skill Specification v2.2.0 • CNPC Data & AI Department • SPE-234438-MS & HATA Preprint 2026 Aligned*