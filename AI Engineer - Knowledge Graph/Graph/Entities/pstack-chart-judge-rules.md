---
type: kg-entity
kg_id: pstack-chart-judge-rules
entity_kind: step
aliases: ["Judge property rules iteratively"]
tags: ["kg/step", "topic/evaluation"]
---
# Judge property rules iteratively

Check undecided rules and remove each refuted rule from subsequent runs.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-sequence-verifiable-units|Sequence verifiable units]] · description · stop = No undecided rule or the configured distinct-state cutoff. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-8c54bc2a0fea|Pstack Architecture: A Bottom-Up Analysis]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-bound-model|Generate a bounded model-checking module]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = An earlier checked property has failed and exploration must remain bounded. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-6a8753233895|Pstack Architecture: A Bottom-Up Analysis]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-mark-states|Generate state labels for drawing]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Rule judging completes under the configured bounds. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d090bb833ea9|Pstack Architecture: A Bottom-Up Analysis]]
- **has value** 100000 distinct states · reported · metric = cutoff for repeated judging · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-9cd06fb2f4a4|Pstack Architecture: A Bottom-Up Analysis]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = A checked rule was decided but further undecided rules remain within scope. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-29cf24d82b2e|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-bound-model|Generate a bounded model-checking module]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = The bound is generated and remaining rules still need judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-3d7297c7b271|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = A checked rule was decided but further undecided rules remain within scope. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-29cf24d82b2e|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-pin-tools|Pin reproducible model-checker runtime]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-486ba65d32e6|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0a1aaa8cd092|Pstack Architecture: A Bottom-Up Analysis]]
