---
type: kg-entity
kg_id: audit-agent-files-apply-result
entity_kind: step
aliases: ["Keep valuable context and enforce invariants"]
tags: ["kg/step", "topic/context-engineering"]
---
# Keep valuable context and enforce invariants

Retain configuration with evidence of value, archive obsolete guidance and make invariants executable.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] · recommendation · scope = Permanent invariants should be executable in tests, hooks, or permissions. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-c375c60705fc|Audit Your Agent Files]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-skill-creator|Anthropic Skill Creator]] · recommendation · scope = Use benchmark and quality checks on descriptions, triggers, steps and examples. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-889144664046|Audit Your Agent Files]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-8dc5b36aaa3b|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-memory|Review retained memory separately]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-5b19b38ced14|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-test-removal|Test task behavior without local skills]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-349f55e73d97|Audit Your Agent Files]]
