---
type: kg-entity
kg_id: virtual-write-replica
entity_kind: implementation
aliases: ["Git virtual write replica"]
tags: ["kg/implementation", "topic/infrastructure"]
---
# Git virtual write replica

Ephemeral coordinating member streaming writes to Azure Blob Storage before acknowledgment.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · description · durability = Acknowledge after object-store persistence; batch I/O for transactions on distinct references; does not serve reads. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-4315b16b4d13|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] **uses** this entity · uncertain · evidence limit = Series describes staged transition; exact rollout coverage of virtual replicas is unspecified in these notes. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-1c8b800e3816|Building Git Infrastructure for Agent-Scale Development]]
