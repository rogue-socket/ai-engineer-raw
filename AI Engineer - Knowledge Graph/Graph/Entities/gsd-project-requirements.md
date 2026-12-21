---
type: kg-entity
kg_id: gsd-project-requirements
entity_kind: step
aliases: ["Extract requirements"]
tags: ["kg/step", "topic/orchestration"]
---
# Extract requirements

Derive requirements from shared project understanding.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-roadmap|Write roadmap]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-cc73f8b75438|GSD Core Architecture: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-requirements-file|GSD REQUIREMENTS.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-fa01938659fe|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-3d4aa73cdfa4|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-synthesize|Synthesize research bundle]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-bce4dd07cbae|GSD Core Architecture: A Bottom-Up Analysis]]
