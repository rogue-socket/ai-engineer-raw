---
type: kg-entity
kg_id: per-reference-quorum
entity_kind: rule
aliases: ["Per-reference write quorum"]
tags: ["kg/rule", "topic/infrastructure"]
---
# Per-reference write quorum

Limit coordination and ordering to writes contending for the same reference.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-reference|Git reference]] · definition · scope = Serialize competing writes for the same ref. Disjoint branches proceed in parallel. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-1d837f8160a0|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] **has constraint** this entity · description · limit = The write quorum remains the limit for further push throughput. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-5c40d874f692|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-per-ref-migration-step|Switch to per-reference coordination]] **enforces** this entity · reported · constraint = Accepted updates must not be followed by a stale value for the same reference. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-8a1dada99390|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-quorum-benchmark|GitHub per-reference quorum test]] **evaluates** this entity · reported · baseline = Repository-wide locking · condition = Realistic internal traffic and writes targeting different references. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-7766fb7ff960|Building Git Infrastructure for Agent-Scale Development]]
