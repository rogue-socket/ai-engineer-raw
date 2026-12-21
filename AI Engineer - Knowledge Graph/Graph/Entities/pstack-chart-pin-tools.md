---
type: kg-entity
kg_id: pstack-chart-pin-tools
entity_kind: step
aliases: ["Pin reproducible model-checker runtime"]
tags: ["kg/step", "topic/verification", "topic/agent-harnesses"]
---
# Pin reproducible model-checker runtime

Select pinned tool and Java versions with stable checking settings.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-486ba65d32e6|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tlc-model-checker|TLC model checker]] · description · version = TLC 1.7.4 with Temurin 25, one worker and pinned checking settings. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0073f30a5a8c|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-2587c33afe56|Pstack Architecture: A Bottom-Up Analysis]]
