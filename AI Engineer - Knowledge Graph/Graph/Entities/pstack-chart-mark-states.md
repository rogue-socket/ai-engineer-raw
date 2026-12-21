---
type: kg-entity
kg_id: pstack-chart-mark-states
entity_kind: step
aliases: ["Generate state labels for drawing"]
tags: ["kg/step", "topic/agent-skills"]
---
# Generate state labels for drawing

Collect invariant failures from a model-generated marker per visited state.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-parse|Parse TLC results and values]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-21bf669d6340|Pstack Architecture: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chartrun-module|Pstack ChartRun module]] · description · artifact = ChartRun and invariant markers paired with TLC visited states. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b1bab49d0b27|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Rule judging completes under the configured bounds. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d090bb833ea9|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-8c7efdc490e1|Pstack Architecture: A Bottom-Up Analysis]]
