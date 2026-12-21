---
type: kg-entity
kg_id: action-risk-classifier
entity_kind: implementation
aliases: ["Action risk classifier"]
tags: ["kg/implementation", "topic/agent-safety"]
---
# Action risk classifier

Separate auto-mode classifier that reviews nontrivial tool actions.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode|Claude Code auto mode]] **uses** this entity · description · scope = Nontrivial actions beyond basic edits and reads; tune trusted contexts through settings at talk date. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-63e386592b1c|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-classify-action|Classify remaining action]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-9901b9ff1473|Rethinking Claude Code Best Practices]]
