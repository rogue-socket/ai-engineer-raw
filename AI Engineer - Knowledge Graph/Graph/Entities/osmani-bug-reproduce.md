---
type: kg-entity
kg_id: osmani-bug-reproduce
entity_kind: step
aliases: ["Reproduce reported behavior"]
tags: ["kg/step", "topic/software-factories"]
---
# Reproduce reported behavior

Establish that the software bug can be reproduced.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-diagnose|Identify the cause]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = The reported behavior is reproduced. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-5302b006d17f|Software Factories, Light and Dark]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-needs-info|Request missing behavior information]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = Reproduction lacks required information. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-34495ff914ee|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-2c64420c160d|Software Factories, Light and Dark]]
