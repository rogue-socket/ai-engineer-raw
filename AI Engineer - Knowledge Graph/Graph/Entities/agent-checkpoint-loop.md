---
type: kg-entity
kg_id: agent-checkpoint-loop
entity_kind: process
aliases: ["Agent commit and checkpoint loop"]
tags: ["kg/process", "topic/agent-harnesses", "topic/orchestration"]
---
# Agent commit and checkpoint loop

Agent records intermediate code state in Git while iterating.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/git-push-latency|Git push latency]] · description · reason = Many small checkpoint pushes; even single-agent progress depends on push turnaround. · [[AI Engineer - Knowledge Graph/Graph/Sources/github-agent-scale-git-2026#^a-64568e697db3|Building Git Infrastructure for Agent-Scale Development]]
