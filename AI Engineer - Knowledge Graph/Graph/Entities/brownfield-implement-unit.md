---
type: kg-entity
kg_id: brownfield-implement-unit
entity_kind: step
aliases: ["Migrate one complete unit"]
tags: ["kg/step", "topic/software-design"]
---
# Migrate one complete unit

Implement a whole path and remove its obsolete counterpart where appropriate.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/complete-migration-unit|Complete migration unit]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-13d4f031e5e5|Brownfield Agentic Engineering]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-review-parity|Review tests, parity and changed invariants]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-5c16ea5142af|Brownfield Agentic Engineering]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-research|Research the current system]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] · condition = Implementation discovers the research map is incorrect. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-1468ed9e16b1|Brownfield Agentic Engineering]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/codemod|Codemod]] · recommendation · scope = Use mechanical transforms for routine changes and agent judgment on exceptions. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-33a7adb9dd1b|Brownfield Agentic Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-caf52089f9c8|Brownfield Agentic Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-pin-behavior|Characterize existing behavior]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-f470d6a74264|Brownfield Agentic Engineering]]
