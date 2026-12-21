---
type: kg-entity
kg_id: verify-frontend-interact
entity_kind: step
aliases: ["Interact and capture evidence"]
tags: ["kg/step", "topic/verification"]
---
# Interact and capture evidence

Exercise the actual UI behavior and record before and after state.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-console|Check the browser console]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-a3fbb1811689|Practical Loop Engineering]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · description · outputs = ['visible state change', 'before and after screenshots'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-296071e7c7fb|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-007ad8cb1d85|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-start|Start development server]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-6dd3a86279b1|Practical Loop Engineering]]
