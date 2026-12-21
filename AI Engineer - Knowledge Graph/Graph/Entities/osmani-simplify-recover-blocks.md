---
type: kg-entity
kg_id: osmani-simplify-recover-blocks
entity_kind: step
aliases: ["Restore edited regions with preserved blocks"]
tags: ["kg/step", "topic/agent-skills"]
---
# Restore edited regions with preserved blocks

Expand matched placeholders if still present and reject missing references.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-active-file-contract|Osmani filtered-file authority contract]] · description · fallback = Exact line, reindented line, or matching hash token. Missing placeholder is a hard stop. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-16921f46be91|Agent Skills Architecture: A Bottom-Up Analysis]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] · condition = A subsequent relevant read requires the protected regions to be hidden again. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-54a5752a36ad|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-28fa6eda46a2|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-248bc5318d76|Agent Skills Architecture: A Bottom-Up Analysis]]
