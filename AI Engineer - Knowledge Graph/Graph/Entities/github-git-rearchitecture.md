---
type: kg-entity
kg_id: github-git-rearchitecture
entity_kind: process
aliases: ["GitHub agent-scale Git rearchitecture"]
tags: ["kg/process", "topic/infrastructure"]
---
# GitHub agent-scale Git rearchitecture

Live migration and redesign of GitHub repository storage and serving for high concurrency.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-fanout-pressure|Git read fan-out and maintenance pressure]] · description · drivers = CI clone fan-out, merge contention, write growth and compaction/garbage collection. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-2f35d49f5f83|Building Git Infrastructure for Agent-Scale Development]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/storage-compute-decoupling|Storage-compute decoupling]] · proposal · design = Run maintenance off the live request path; coordinate reference updates rather than parallelizable object storage, validation and scanning. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-86d6f3899591|Building Git Infrastructure for Agent-Scale Development]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/per-reference-quorum|Per-reference write quorum]] · description · limit = The write quorum remains the limit for further push throughput. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-5c40d874f692|Building Git Infrastructure for Agent-Scale Development]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-write-replica|Git virtual write replica]] · uncertain · evidence limit = Series describes staged transition; exact rollout coverage of virtual replicas is unspecified in these notes. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-1c8b800e3816|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github|GitHub]] **performs** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-4a43fab5024c|Building Git Infrastructure for Agent-Scale Development]]
