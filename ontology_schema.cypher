// HATA Static & Dynamic Ontology Cypher Graph Schema
// 1. Create Static Entities OS = {W, B, E, RS}
CREATE (w:Well {wellId: 'Yue59-010', name: 'Yue59-010', field: 'Western China Shale'})
CREATE (wb:Wellbore {wellboreId: 'WB-Yue59-010', depth: 2850})
CREATE (e:Event {eventId: 'EV-LEAK-01', type: 'Pump leakage', severity: 'HIGH'})

CREATE (w)-[:HAS_WELLBORE]->(wb)
CREATE (w)-[:HAS_EVENT]->(e);

// 2. Query Workover Decision Path
MATCH (w:Well {wellId:'Yue59-010'})-[:HAS_PRODUCTION_DATA]->(pd)
MATCH (w)-[:HAS_FAULT_DIAGNOSIS]->(fd:FaultDiagnosis)
MATCH (fd)-[:TRIGGERS]->(ws:WorkoverStrategy)
MATCH (ws)-[:RECOMMENDS_EQUIPMENT]->(e:Equipment)
RETURN w, fd, ws, e;
