---
type: kg-entity
kg_id: github-quorum-benchmark
entity_kind: experiment
aliases: ["GitHub per-reference quorum test"]
tags: ["kg/experiment", "topic/evaluation", "topic/verification", "topic/infrastructure"]
---
# GitHub per-reference quorum test

Internal throughput comparison of disjoint-reference writes against repository-wide locking.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/per-reference-quorum|Per-reference write quorum]] · reported · baseline = Repository-wide locking · condition = Realistic internal traffic and writes targeting different references. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-7766fb7ff960|Building Git Infrastructure for Agent-Scale Development]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/git-write-throughput|Git write throughput]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-432e801e0e44|Building Git Infrastructure for Agent-Scale Development]]
- **has value** 3 × write throughput · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/git-write-throughput|Git write throughput]] · upper bound = 4 · baseline = Repository-wide locking; lower latency for disjoint references · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-3ae7b0565c88|Building Git Infrastructure for Agent-Scale Development]]
