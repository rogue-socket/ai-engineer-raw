---
type: kg-entity
kg_id: osmani-loop-check
entity_kind: step
aliases: ["Check action result"]
tags: ["kg/step", "topic/software-factories"]
---
# Check action result

Use the loop's feedback to determine whether to finish or continue.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-context|Gather loop context]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · condition = The result has not met the stop condition. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-20814afd19ae|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-fdf3ec3d4cd8|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-act|Act inside one loop]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-512e42c906ea|Software Factories, Light and Dark]]
