---
type: kg-entity
kg_id: osmani-loop-context
entity_kind: step
aliases: ["Gather loop context"]
tags: ["kg/step", "topic/context-engineering"]
---
# Gather loop context

Collect context required for a single job.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-act|Act inside one loop]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-1c3cb0a24bfb|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-89c05ac9dab9|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-check|Check action result]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · condition = The result has not met the stop condition. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-20814afd19ae|Software Factories, Light and Dark]]
