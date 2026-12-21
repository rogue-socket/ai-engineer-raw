---
type: kg-entity
kg_id: github-azure-bridge
entity_kind: process
aliases: ["GitHub Azure bridge migration"]
tags: ["kg/process", "topic/software-design"]
---
# GitHub Azure bridge migration

Move replicas first and subsequently evolve the write coordination topology.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/github-per-ref-migration-step|Switch to per-reference coordination]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-266fa9cc4a5d|Building Git Infrastructure for Agent-Scale Development]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/github-repository-migration-step|Move repository replicas]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-b6d53b8b2396|Building Git Infrastructure for Agent-Scale Development]]
- **has value** 99.99999 % repositories · reported · condition = Two of five replicas in Azure at publication; Azure serving approximately half of Git traffic · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-2b3929fe693c|Building Git Infrastructure for Agent-Scale Development]]
