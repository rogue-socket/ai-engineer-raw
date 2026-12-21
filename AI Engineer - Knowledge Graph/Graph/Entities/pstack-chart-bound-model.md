---
type: kg-entity
kg_id: pstack-chart-bound-model
entity_kind: step
aliases: ["Generate a bounded model-checking module"]
tags: ["kg/step", "topic/verification"]
---
# Generate a bounded model-checking module

Add a constraint once an interesting counterexample has been found.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chartbound-module|Pstack ChartBound module]] · description · artifact = Generated ChartBound module after first failure. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-740ac7cdedf9|Pstack Architecture: A Bottom-Up Analysis]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = The bound is generated and remaining rules still need judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-3d7297c7b271|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = An earlier checked property has failed and exploration must remain bounded. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-6a8753233895|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-84f6a3e4f673|Pstack Architecture: A Bottom-Up Analysis]]
