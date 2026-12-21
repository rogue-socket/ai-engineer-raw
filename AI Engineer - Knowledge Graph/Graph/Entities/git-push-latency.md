---
type: kg-entity
kg_id: git-push-latency
entity_kind: metric
aliases: ["Git push latency"]
tags: ["kg/metric", "topic/infrastructure", "topic/model-serving"]
---
# Git push latency

Delay to complete a Git push and its durability or acknowledgment checks.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-checkpoint-loop|Agent commit and checkpoint loop]] **has constraint** this entity · description · reason = Many small checkpoint pushes; even single-agent progress depends on push turnaround. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-64568e697db3|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/repository-write-quorum|Repository-wide write quorum]] **contributes to** this entity · description · condition = Approximately 25 ms per round trip to distant replica; several round trips under the repository lock. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-525ba35913b9|Building Git Infrastructure for Agent-Scale Development]]
