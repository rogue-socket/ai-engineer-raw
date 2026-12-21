---
type: kg-entity
kg_id: pstack-chart-flatten
entity_kind: step
aliases: ["Use conservative flat chart"]
tags: ["kg/step", "topic/agent-skills"]
---
# Use conservative flat chart

Replace inconsistent region construction with a flattened parent-state view.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Use the flattened conservative representation for remaining checks. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-e8335d33fa08|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Verify implied region transitions]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Regional chart overstates or omits a modeled edge. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b9aee2af1eb1|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-da504e05f9a5|Pstack Architecture: A Bottom-Up Analysis]]
