---
type: kg-entity
kg_id: github-repository-migration-step
entity_kind: step
aliases: ["Move repository replicas"]
tags: ["kg/step", "topic/software-design", "topic/infrastructure"]
---
# Move repository replicas

Move some repository replicas to Azure before migrating write coordination.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/github-per-ref-migration-step|Switch to per-reference coordination]] · reported · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-8dbef3f21fad|Building Git Infrastructure for Agent-Scale Development]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · uncertain · scope = Migration is described as moving repository replicas to Azure; object storage is authoritative in the new design. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-f0e13af32a6f|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] **has step** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-b6d53b8b2396|Building Git Infrastructure for Agent-Scale Development]]
