---
type: kg-entity
kg_id: gsd-new-project-workflow
entity_kind: process
aliases: ["GSD new-project workflow"]
tags: ["kg/process", "topic/orchestration"]
---
# GSD new-project workflow

Parallel research funnels into synthesis, requirements, roadmap, approval, and initial state.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-fresh-agent-context|GSD fresh context per worker]] · description · parallelism = Four independent research roles feed one synthesizer. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c40092b533c2|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-approval|Request human approval]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-9afa16d23767|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-initialize|Initialize project state]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-e591cbd83d8e|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-requirements|Extract requirements]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-3d4aa73cdfa4|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-research|Run independent project researches]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-effdaa38e359|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-roadmap|Write roadmap]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-a4f54946a7e5|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-synthesize|Synthesize research bundle]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-0e247e7950df|GSD Core Architecture: A Bottom-Up Analysis]]
