---
type: kg-entity
kg_id: unknown-effect-outcome
entity_kind: state
aliases: ["Unknown effect outcome"]
tags: ["kg/state", "topic/orchestration"]
---
# Unknown effect outcome

The caller cannot determine whether the operation took effect.

## Outgoing

- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/duplicate-external-write|Duplicate external write]] · description · condition = Caller retries a possibly completed side-effecting operation. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-b1b91f539920|Your Sub-Agents Are a Distributed System]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] **has outcome** this entity · description · condition = Fluent output or timeout alone leaves success unestablished. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-67dcf7994649|Your Sub-Agents Are a Distributed System]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-handoff-outcome|Explicit handoff outcome]] **uses** this entity · recommendation · enum = completed, failed, cancelled, rejected, partial, stale, unknown · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-6305f20a566a|Your Sub-Agents Are a Distributed System]]
