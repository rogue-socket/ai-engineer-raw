---
type: kg-entity
kg_id: azure-blob-storage
entity_kind: technology
aliases: ["Azure Blob Storage"]
tags: ["kg/technology", "topic/infrastructure"]
---
# Azure Blob Storage

Object storage serving as authoritative durable repository storage in the proposed design.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github-repository-migration-step|Move repository replicas]] **uses** this entity · uncertain · scope = Migration is described as moving repository replicas to Azure; object storage is authoritative in the new design. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-f0e13af32a6f|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/storage-compute-decoupling|Storage-compute decoupling]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-356385bcfc64|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-read-replica|Git virtual read replica]] **uses** this entity · description · condition = Cache warms from object storage and read nodes stay outside write quorum. · ratio = Typically 100–1,000 reads per write. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-d0217e22f01a|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-write-replica|Git virtual write replica]] **uses** this entity · description · durability = Acknowledge after object-store persistence; batch I/O for transactions on distinct references; does not serve reads. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-4315b16b4d13|Building Git Infrastructure for Agent-Scale Development]]
