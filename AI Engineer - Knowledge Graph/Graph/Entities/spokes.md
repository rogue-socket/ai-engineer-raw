---
type: kg-entity
kg_id: spokes
entity_kind: system
aliases: ["GitHub Spokes"]
tags: ["kg/system", "topic/infrastructure"]
---
# GitHub Spokes

Previous design storing full local repository copies across file servers.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-write-quorum|Repository-wide write quorum]] · description · replicas = 5 · protocol = Three-phase commit · tradeoff = Slowest participating replica delays writes; losing quorum stops them. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-ada66cd790ac|Building Git Infrastructure for Agent-Scale Development]]
