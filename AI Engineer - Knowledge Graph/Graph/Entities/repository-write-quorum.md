---
type: kg-entity
kg_id: repository-write-quorum
entity_kind: rule
aliases: ["Repository-wide write quorum"]
tags: ["kg/rule", "topic/infrastructure"]
---
# Repository-wide write quorum

Coordinate writes across replicas under a repository-level lock.

## Outgoing

- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/git-push-latency|Git push latency]] · description · condition = Approximately 25 ms per round trip to distant replica; several round trips under the repository lock. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-525ba35913b9|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/spokes|GitHub Spokes]] **uses** this entity · description · replicas = 5 · protocol = Three-phase commit · tradeoff = Slowest participating replica delays writes; losing quorum stops them. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-ada66cd790ac|Building Git Infrastructure for Agent-Scale Development]]
