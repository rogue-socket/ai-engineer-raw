---
type: kg-entity
kg_id: explicit-handoff-outcome
entity_kind: rule
aliases: ["Explicit handoff outcome"]
tags: ["kg/rule", "topic/orchestration"]
---
# Explicit handoff outcome

Return a typed completion, failure, cancellation, rejection, partial, stale, or unknown result.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/unknown-effect-outcome|Unknown effect outcome]] · recommendation · enum = completed, failed, cancelled, rejected, partial, stale, unknown · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-6305f20a566a|Your Sub-Agents Are a Distributed System]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-output-validation|Agent output validation]] **enforces** this entity · recommendation · scope = Validate schema, evidence and freshness in code, and recompute verifiable values. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-0e0f1d6be458|Your Sub-Agents Are a Distributed System]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has part** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-77983c79c380|Your Sub-Agents Are a Distributed System]]
