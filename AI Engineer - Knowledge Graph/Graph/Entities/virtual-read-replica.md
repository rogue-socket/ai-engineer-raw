---
type: kg-entity
kg_id: virtual-read-replica
entity_kind: implementation
aliases: ["Git virtual read replica"]
tags: ["kg/implementation", "topic/infrastructure"]
---
# Git virtual read replica

Elastic cache-backed read worker excluded from the write quorum.

## Outgoing

- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/git-inline-read-reconciliation|Inline read reconciliation]] · description · condition = Read needs fresher data than background reconciliation supplies. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-cf79fc4eba8b|Building Git Infrastructure for Agent-Scale Development]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · description · condition = Cache warms from object storage and read nodes stay outside write quorum. · ratio = Typically 100–1,000 reads per write. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-d0217e22f01a|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github-new-storage-benchmark|GitHub new storage architecture test]] **evaluates** this entity · reported · outcome = Internal load-testing harness limit reached before read architecture limit. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-6377a0428f94|Building Git Infrastructure for Agent-Scale Development]]
