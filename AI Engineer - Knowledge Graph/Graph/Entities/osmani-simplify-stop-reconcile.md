---
type: kg-entity
kg_id: osmani-simplify-stop-reconcile
entity_kind: step
aliases: ["Reconcile active file on stop"]
tags: ["kg/step", "topic/agent-skills"]
---
# Reconcile active file on stop

Accept verified newer source or preserve partial changes then recover content.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-active-file-contract|Osmani filtered-file authority contract]] · description · cases = A matching whole file written elsewhere is kept; a missing block preserves edited bytes and recovers the last good copy. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-062a07968985|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-211a1ed21770|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-ce3b9cdfc40b|Agent Skills Architecture: A Bottom-Up Analysis]]
