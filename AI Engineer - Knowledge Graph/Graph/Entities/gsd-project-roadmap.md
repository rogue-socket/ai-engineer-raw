---
type: kg-entity
kg_id: gsd-project-roadmap
entity_kind: step
aliases: ["Write roadmap"]
tags: ["kg/step", "topic/orchestration"]
---
# Write roadmap

Produce planned phase roadmap from requirements.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-approval|Request human approval]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-df6485370d5d|GSD Core Architecture: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-roadmap-file|GSD ROADMAP.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-89d6e4ef1b39|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-a4f54946a7e5|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-requirements|Extract requirements]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-cc73f8b75438|GSD Core Architecture: A Bottom-Up Analysis]]
