---
type: kg-entity
kg_id: pstack-chart-render-report
entity_kind: step
aliases: ["Render chart and disclose bounds"]
tags: ["kg/step", "topic/agent-skills"]
---
# Render chart and disclose bounds

Produce Mermaid with escaped labels and a report explaining verification, limitations and fallbacks.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-publish|Publish complete rendering output]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-916c50651e7f|Pstack Architecture: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/mermaid-state-diagram|Mermaid state diagram]] · description · report = Explain flattened fallback and bounds that can make an apparent deadlock inconclusive. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b4a576e7b2c4|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-lift-common|Lift identical outgoing transitions]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-84d48905997f|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-a250254c8b8e|Pstack Architecture: A Bottom-Up Analysis]]
