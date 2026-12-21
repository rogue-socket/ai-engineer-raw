---
type: kg-entity
kg_id: osmani-simplify-active-file-contract
entity_kind: rule
aliases: ["Osmani filtered-file authority contract"]
tags: ["kg/rule", "topic/agent-skills"]
---
# Osmani filtered-file authority contract

During a session, the working file plus expansion map represents current state; backup is fallback.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] **enforces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-3fac9f83f51d|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-recover-blocks|Restore edited regions with preserved blocks]] **enforces** this entity · description · fallback = Exact line, reindented line, or matching hash token. Missing placeholder is a hard stop. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-16921f46be91|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-stop-reconcile|Reconcile active file on stop]] **enforces** this entity · description · cases = A matching whole file written elsewhere is kept; a missing block preserves edited bytes and recovers the last good copy. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-062a07968985|Agent Skills Architecture: A Bottom-Up Analysis]]
