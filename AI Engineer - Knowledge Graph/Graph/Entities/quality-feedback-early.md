---
type: kg-entity
kg_id: quality-feedback-early
entity_kind: step
aliases: ["Apply constraints before work"]
tags: ["kg/step", "topic/verification"]
---
# Apply constraints before work

Guide the eligible agent work before implementation starts.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-live|Validate during implementation]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-987855648c27|Agentic Code Quality]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · recommendation · scope = Push any checks that can run earlier toward the start. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-c6d99bb89589|Agentic Code Quality]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-e89bc52cad57|Agentic Code Quality]]
