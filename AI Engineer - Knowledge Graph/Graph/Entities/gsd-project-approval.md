---
type: kg-entity
kg_id: gsd-project-approval
entity_kind: step
aliases: ["Request human approval"]
tags: ["kg/step", "topic/agent-safety"]
---
# Request human approval

Obtain approval for the resulting project plan.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-initialize|Initialize project state]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · condition = A human approves the roadmap. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-7151b0535a31|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-9afa16d23767|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-roadmap|Write roadmap]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-df6485370d5d|GSD Core Architecture: A Bottom-Up Analysis]]
