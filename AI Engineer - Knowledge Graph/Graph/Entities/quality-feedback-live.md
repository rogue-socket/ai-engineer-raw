---
type: kg-entity
kg_id: quality-feedback-live
entity_kind: step
aliases: ["Validate during implementation"]
tags: ["kg/step", "topic/verification"]
---
# Validate during implementation

Provide feedback while the candidate change is being produced.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-release|Check production admissibility]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-de2611805d1e|Agentic Code Quality]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-b587b7fa270d|Agentic Code Quality]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-d3447032955b|Agentic Code Quality]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-early|Apply constraints before work]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-987855648c27|Agentic Code Quality]]
