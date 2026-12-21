---
type: kg-entity
kg_id: audit-agent-files-memory
entity_kind: step
aliases: ["Review retained memory separately"]
tags: ["kg/step", "topic/agent-memory"]
---
# Review retained memory separately

Inspect persistent preferences for instructions already stale or removed elsewhere.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-memory-inspection|Claude Code /memory inspection]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-ba24ee987177|Audit Your Agent Files]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-5b19b38ced14|Audit Your Agent Files]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-aa8cfbe0f952|Audit Your Agent Files]]
