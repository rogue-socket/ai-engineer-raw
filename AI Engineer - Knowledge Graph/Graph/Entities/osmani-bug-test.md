---
type: kg-entity
kg_id: osmani-bug-test
entity_kind: step
aliases: ["Verify the candidate fix"]
tags: ["kg/step", "topic/verification"]
---
# Verify the candidate fix

Run tests to determine whether the fix works.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-review|Approve the tested change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = Tests pass. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-ed245df30fee|Software Factories, Light and Dark]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix|Implement a candidate fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = Verification fails and the fix needs revision. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-3444eaa8e475|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-d53e16906343|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix|Implement a candidate fix]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-d12047ef285e|Software Factories, Light and Dark]]
