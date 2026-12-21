---
type: kg-entity
kg_id: pstack-chart-check-loop
entity_kind: step
aliases: ["Verify counterexample loops"]
tags: ["kg/step", "topic/verification"]
---
# Verify counterexample loops

Ensure witness loops remain reachable as drawn.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-lift-common|Lift identical outgoing transitions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-547bc635ac17|Pstack Architecture: A Bottom-Up Analysis]]
- **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/mermaid-state-diagram|Mermaid state diagram]] · description · scope = Validate chart paths along infinite liveness witness loops. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-c326b23b34ec|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-flatten|Use conservative flat chart]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Use the flattened conservative representation for remaining checks. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-e8335d33fa08|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Verify implied region transitions]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Chart edge interpretation agrees with the modeled transitions. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-5e7d03e86892|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-f5adfa45f38e|Pstack Architecture: A Bottom-Up Analysis]]
