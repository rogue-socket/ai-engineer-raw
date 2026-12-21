---
type: kg-entity
kg_id: github-per-ref-migration-step
entity_kind: step
aliases: ["Switch to per-reference coordination"]
tags: ["kg/step", "topic/orchestration", "topic/software-design"]
---
# Switch to per-reference coordination

Scope quorums and serialization to independent references to permit remaining migrations.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/per-reference-quorum|Per-reference write quorum]] · reported · constraint = Accepted updates must not be followed by a stale value for the same reference. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-8a1dada99390|Building Git Infrastructure for Agent-Scale Development]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] **has step** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-266fa9cc4a5d|Building Git Infrastructure for Agent-Scale Development]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-repository-migration-step|Move repository replicas]] **precedes** this entity · reported · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-8dbef3f21fad|Building Git Infrastructure for Agent-Scale Development]]
