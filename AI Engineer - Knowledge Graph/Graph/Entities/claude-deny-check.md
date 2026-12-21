---
type: kg-entity
kg_id: claude-deny-check
entity_kind: step
aliases: ["Apply deny rules"]
tags: ["kg/step", "topic/agent-harnesses"]
---
# Apply deny rules

Test the candidate action against deterministic prohibitions.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-classify-action|Classify remaining action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/claude-permission-pipeline|Claude permission decision pipeline]] · condition = No deny rule blocked the action. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-fefbdea09817|Rethinking Claude Code Best Practices]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/hard-deny-rule|Hard deny rule]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-75f9c2db3dc4|Rethinking Claude Code Best Practices]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-permission-pipeline|Claude permission decision pipeline]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-cb1131e2d91e|Rethinking Claude Code Best Practices]]
