---
type: kg-entity
kg_id: osmani-bug-diagnose
entity_kind: step
aliases: ["Identify the cause"]
tags: ["kg/step", "topic/software-factories"]
---
# Identify the cause

Locate the cause of the reproducible behavior.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix|Implement a candidate fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-9a53721b5f1e|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-137cb8a2ff66|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-reproduce|Reproduce reported behavior]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = The reported behavior is reproduced. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-5302b006d17f|Software Factories, Light and Dark]]
