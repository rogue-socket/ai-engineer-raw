---
type: kg-entity
kg_id: audit-agent-files-test-removal
entity_kind: step
aliases: ["Test task behavior without local skills"]
tags: ["kg/step", "topic/verification", "topic/agent-skills"]
---
# Test task behavior without local skills

Compare to the underlying model and harness with the local skill disabled.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · recommendation · scope = Run the task using the raw model and harness as the comparison arm. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-9c17f1a281f7|Audit Your Agent Files]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-349f55e73d97|Audit Your Agent Files]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-9b42ff9add43|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-inventory|Inventory project context and skills]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-e097c0e6a65b|Audit Your Agent Files]]
