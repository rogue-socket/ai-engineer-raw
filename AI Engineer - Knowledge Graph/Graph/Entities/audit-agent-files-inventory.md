---
type: kg-entity
kg_id: audit-agent-files-inventory
entity_kind: step
aliases: ["Inventory project context and skills"]
tags: ["kg/step", "topic/agent-skills", "topic/context-engineering"]
---
# Inventory project context and skills

Read configuration diagnostics and inspect instruction relevance, thresholds and overlap.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-in-session-doctor|Claude Code in-session /doctor audit]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-b7a2a7c72040|Audit Your Agent Files]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-test-removal|Test task behavior without local skills]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-e097c0e6a65b|Audit Your Agent Files]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-efed472740b1|Audit Your Agent Files]]
