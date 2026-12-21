---
type: kg-entity
kg_id: claude-auto-mode
entity_kind: implementation
aliases: ["Claude Code auto mode"]
tags: ["kg/implementation", "topic/agent-harnesses"]
---
# Claude Code auto mode

Permission mode using a classifier to gate uncertain tool actions.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/action-risk-classifier|Action risk classifier]] · description · scope = Nontrivial actions beyond basic edits and reads; tune trusted contexts through settings at talk date. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-63e386592b1c|Rethinking Claude Code Best Practices]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode-study|Claude auto-mode reviewer comparison]] **evaluates** this entity · reported · scope = Classifier usefulness and residual failures do not establish deterministic guarantees. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-7d3e086aca44|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] **uses** this entity · illustration · other components = ['verification skills', 'dynamic workflow', 'triage/fix/review subagents'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-63a10250ade7|Practical Loop Engineering]]
