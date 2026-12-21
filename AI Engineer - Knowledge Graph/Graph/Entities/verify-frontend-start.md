---
type: kg-entity
kg_id: verify-frontend-start
entity_kind: step
aliases: ["Start development server"]
tags: ["kg/step", "topic/verification"]
---
# Start development server

Start the server that can exercise the change.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-interact|Interact and capture evidence]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-6dd3a86279b1|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-400b10a7920e|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-performance|Trace browser performance]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · condition = Any verification part fails. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-f9407d4e8e2d|Practical Loop Engineering]]
