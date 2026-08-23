// HATA Dynamic-Static Ontology Schema (Cypher)
// Aligned with SPE-234438-MS & HATA Preprint 2026 (CNPC Mature Wells Re-assessment)

// ====================================================================
// SECTION 1: CREATE STATIC ONTOLOGY OS = {E, W, H, RS}
// ====================================================================

CREATE (f:OilField {name: 'CNPC Western China Basin', region: 'Western China'})
CREATE (w1:Well {wellId: 'Yue59-010', type: 'ShaleOilWell', depth: 2850.0, status: 'Active'})
CREATE (w2:Well {wellId: 'Zhao 101', type: 'TightGasWell', depth: 3650.0, status: 'AwaitingReassessment'})
CREATE (w3:Well {wellId: 'HuaH38-2', type: 'ShaleOilWell', depth: 2920.0, status: 'Benchmark'})

CREATE (f)-[:HAS_WELL]->(w1)
CREATE (f)-[:HAS_WELL]->(w2)
CREATE (f)-[:HAS_WELL]->(w3);

CREATE (form:Formation {name: 'Shihezi Formation (石盒子组)', age: 'Permian'})
CREATE (sub:Subzone {name: 'He 8 Member (盒8段)', topDepth: 3000.0, bottomDepth: 3080.0})
CREATE (w2)-[:PENETRATES_FORMATION]->(form)
CREATE (form)-[:HAS_SUBZONE]->(sub);

CREATE (h:HumanRole {role: 'Logging Engineer', organization: 'CNPC Kunlun Digital Tech', duty: 'Log Interpretation & Re-assessment'})
CREATE (h)-[:SUPERVISES_WELL]->(w2);

// ====================================================================
// SECTION 2: EXISTED WELL RE-ASSESSMENT GRAPH TRAVERSAL
// ====================================================================

MATCH (w:Well {wellId: 'Zhao 101'})-[:PENETRATES_FORMATION]->(f:Formation)-[:HAS_SUBZONE]->(sz:Subzone)
OPTIONAL MATCH (w)-[:HAS_LOG_DATA]->(lc:LoggingCurve)
OPTIONAL MATCH (sz)-[:HAS_POTENTIAL_ZONE]->(pz:PotentialZone)
RETURN w.wellId AS Well, f.name AS Formation, sz.name AS Subzone, pz.recommendation AS Recommendation;

// ====================================================================
// SECTION 3: REASONABLE IMAGINATION & DYNAMIC PRODUCTION FORECASTING
// ====================================================================

MATCH (w:Well {wellId: 'Zhao 101'})
CREATE (ph:ProductionHistory {avgRate: 0.80, unit: '10^4 m3/d'})
CREATE (pp:ProductionPrediction {predictedRate: 2.50, unit: '10^4 m3/d', model: 'LSTM_Trend_Analysis'})
CREATE (oa:OptimizationAdvice {action: 'Implement Acid Fracturing in He 8 Member Sublayer 3'})

CREATE (w)-[:HAS_HISTORY]->(ph)
CREATE (ph)-[:ANALYZES]->(oa)
CREATE (oa)-[:GENERATES_ADVICE]->(pp);
