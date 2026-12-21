---
type: kg-entity
kg_id: brownfield-pin-behavior
entity_kind: step
aliases: ["Characterize existing behavior"]
tags: ["kg/step", "topic/software-design"]
---
# Characterize existing behavior

Pin behavior in tests or suitable traffic replay before implementation.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/characterization-test|Characterization test]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-12ddcea97022|Brownfield Agentic Engineering]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/shadow-traffic-parity|Shadow-traffic parity verification]] · illustration · scope = Netflix-style production replay on surfaces without reliable unit tests. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-59f44287c9f1|Brownfield Agentic Engineering]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-implement-unit|Migrate one complete unit]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-f470d6a74264|Brownfield Agentic Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-8dfffa57fb41|Brownfield Agentic Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-select-plan|Select a reversible plan]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-8bcd0c37bee0|Brownfield Agentic Engineering]]
