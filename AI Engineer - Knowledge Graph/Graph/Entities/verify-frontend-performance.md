---
type: kg-entity
kg_id: verify-frontend-performance
entity_kind: step
aliases: ["Trace browser performance"]
tags: ["kg/step", "topic/verification"]
---
# Trace browser performance

Collect performance evidence such as Core Web Vitals.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-start|Start development server]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · condition = Any verification part fails. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-f9407d4e8e2d|Practical Loop Engineering]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · tool = Chrome DevTools MCP · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-4602bca356d7|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-6b13ec5d589a|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-console|Check the browser console]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-05dfe0ef9567|Practical Loop Engineering]]
