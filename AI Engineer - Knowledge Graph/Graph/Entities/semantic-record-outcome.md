---
type: kg-entity
kg_id: semantic-record-outcome
entity_kind: step
aliases: ["Record source outcome and context"]
tags: ["kg/step", "topic/context-engineering"]
---
# Record source outcome and context

Capture which source was tried, the context, and whether it worked.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-guide-future-selection|Update guidance for future runs]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-8cac3496699a|Thinner Agents on a Smarter Substrate]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-runtime-execution-trace|Semantic-layer execution trace]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-5f3d5e8908f1|Thinner Agents on a Smarter Substrate]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-execute-source|Use a mapped data source]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-b13ae9fde813|Thinner Agents on a Smarter Substrate]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-eb3ae6dc7aa2|Thinner Agents on a Smarter Substrate]]
