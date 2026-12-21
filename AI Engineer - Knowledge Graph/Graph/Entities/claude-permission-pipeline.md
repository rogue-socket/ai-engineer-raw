---
type: kg-entity
kg_id: claude-permission-pipeline
entity_kind: process
aliases: ["Claude permission decision pipeline"]
tags: ["kg/process", "topic/agent-safety"]
---
# Claude permission decision pipeline

Apply deterministic prohibitions before classifying permitted candidate actions.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-classify-action|Classify remaining action]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-36b64e21ac01|Rethinking Claude Code Best Practices]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-deny-check|Apply deny rules]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-cb1131e2d91e|Rethinking Claude Code Best Practices]]
