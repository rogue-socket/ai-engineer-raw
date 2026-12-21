---
type: kg-entity
kg_id: osmani-bug-review
entity_kind: step
aliases: ["Approve the tested change"]
tags: ["kg/step", "topic/software-factories"]
---
# Approve the tested change

Ask the reviewer to judge the evidence and change.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-done|Mark the bug-fix workflow done]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = The reviewer approves. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-20c9cafc2cb6|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-3e45d12fe804|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-test|Verify the candidate fix]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = Tests pass. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-ed245df30fee|Software Factories, Light and Dark]]
