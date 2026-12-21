---
type: kg-entity
kg_id: brownfield-select-plan
entity_kind: step
aliases: ["Select a reversible plan"]
tags: ["kg/step", "topic/software-design"]
---
# Select a reversible plan

Use fresh context for options and have a human choose a route and invariants.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-comprehension-memo|Brownfield comprehension memo]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-a2f6a9c363b0|Brownfield Agentic Engineering]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-pin-behavior|Characterize existing behavior]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-8bcd0c37bee0|Brownfield Agentic Engineering]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-7bcd00b93dd9|Brownfield Agentic Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-c0bbb7edcfa6|Brownfield Agentic Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-research|Research the current system]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-b7238db5a2fd|Brownfield Agentic Engineering]]
