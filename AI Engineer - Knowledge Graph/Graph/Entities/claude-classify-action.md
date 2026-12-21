---
type: kg-entity
kg_id: claude-classify-action
entity_kind: step
aliases: ["Classify remaining action"]
tags: ["kg/step", "topic/agent-harnesses"]
---
# Classify remaining action

Use auto mode on eligible actions after hard denials have been checked.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/action-risk-classifier|Action risk classifier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-9901b9ff1473|Rethinking Claude Code Best Practices]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-deny-check|Apply deny rules]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/claude-permission-pipeline|Claude permission decision pipeline]] · condition = No deny rule blocked the action. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-fefbdea09817|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-permission-pipeline|Claude permission decision pipeline]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-36b64e21ac01|Rethinking Claude Code Best Practices]]
