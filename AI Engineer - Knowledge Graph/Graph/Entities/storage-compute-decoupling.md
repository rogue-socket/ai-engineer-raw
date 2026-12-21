---
type: kg-entity
kg_id: storage-compute-decoupling
entity_kind: method
aliases: ["Storage-compute decoupling"]
tags: ["kg/method", "topic/infrastructure"]
---
# Storage-compute decoupling

Keep the authoritative durable state in storage while independently scaling compute serving.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-356385bcfc64|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] **applies** this entity · proposal · design = Run maintenance off the live request path; coordinate reference updates rather than parallelizable object storage, validation and scanning. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-86d6f3899591|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-new-storage-benchmark|GitHub new storage architecture test]] **evaluates** this entity · reported · condition = Separate internal results for wider redesign. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-97d611d2b283|Building Git Infrastructure for Agent-Scale Development]]
