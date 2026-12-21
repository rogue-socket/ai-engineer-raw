---
type: kg-entity
kg_id: pstack-chart-choose-graph
entity_kind: step
aliases: ["Choose full reachable graph or witness paths"]
tags: ["kg/step", "topic/agent-skills"]
---
# Choose full reachable graph or witness paths

Use the observed state graph when small enough and minimal counterexample paths for large models.

## Outgoing

- **has value** 500 states · reported · metric = above this threshold use shortest counterexample paths · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-794afe392087|Pstack Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-label-regions|Infer and label state regions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-88420c79ae3b|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tlc-model-checker|TLC model checker]] · description · large space path = Construct shortest counterexample witnesses in the same graph representation. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-030fb3864914|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-parse|Parse TLC results and values]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b7c41d338217|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-f75787c1aa52|Pstack Architecture: A Bottom-Up Analysis]]
