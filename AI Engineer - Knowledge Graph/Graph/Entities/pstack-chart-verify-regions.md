---
type: kg-entity
kg_id: pstack-chart-verify-regions
entity_kind: step
aliases: ["Verify implied region transitions"]
tags: ["kg/step", "topic/verification"]
---
# Verify implied region transitions

Compare transitions implied by a chart with actual model edges in both directions.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-prove-it|Prove it works]] · description · test = Both transition sets must agree. Unmatched transition in either direction causes fallback. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d46fdc597de9|Pstack Architecture: A Bottom-Up Analysis]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Chart edge interpretation agrees with the modeled transitions. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-5e7d03e86892|Pstack Architecture: A Bottom-Up Analysis]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-flatten|Use conservative flat chart]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Regional chart overstates or omits a modeled edge. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b9aee2af1eb1|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-label-regions|Infer and label state regions]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-30a9b7f0a15e|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-4178f918eb00|Pstack Architecture: A Bottom-Up Analysis]]
