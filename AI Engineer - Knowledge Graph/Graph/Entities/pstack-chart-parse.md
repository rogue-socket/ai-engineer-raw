---
type: kg-entity
kg_id: pstack-chart-parse
entity_kind: step
aliases: ["Parse TLC results and values"]
tags: ["kg/step", "topic/agent-skills"]
---
# Parse TLC results and values

Read framed logs, specific result types and state literal or DOT data.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-tlc-evidence|TLC check output]] · description · inputs = Framed messages, formal literals and DOT graph payload; parse type and rule name. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-42520051e7bd|Pstack Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-choose-graph|Choose full reachable graph or witness paths]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b7c41d338217|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-mark-states|Generate state labels for drawing]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-21bf669d6340|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-72cd91f360ee|Pstack Architecture: A Bottom-Up Analysis]]
