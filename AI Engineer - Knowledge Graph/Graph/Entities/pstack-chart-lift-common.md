---
type: kg-entity
kg_id: pstack-chart-lift-common
entity_kind: step
aliases: ["Lift identical outgoing transitions"]
tags: ["kg/step", "topic/agent-skills"]
---
# Lift identical outgoing transitions

Compress repeated transitions into parent-state edges when semantics remain unchanged.

## Outgoing

- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/mermaid-state-diagram|Mermaid state diagram]] · description · invariant = Lift only identical outgoing transitions to the common parent. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ae12d96ef592|Pstack Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-render-report|Render chart and disclose bounds]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-84d48905997f|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-547bc635ac17|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-8ec9303ddb8c|Pstack Architecture: A Bottom-Up Analysis]]
