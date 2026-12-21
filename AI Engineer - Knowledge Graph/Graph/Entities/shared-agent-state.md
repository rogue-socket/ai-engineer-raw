---
type: kg-entity
kg_id: shared-agent-state
entity_kind: state
aliases: ["Shared agent state"]
tags: ["kg/state", "topic/orchestration"]
---
# Shared agent state

Files, issues, memory, worktrees, or stores concurrently visible to agents.

## Outgoing

- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/correlated-evidence|Correlated evidence]] · description · example = Several workers repeat a single unverified claim. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-309a249c4a6b|Your Sub-Agents Are a Distributed System]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] **uses** this entity · description · condition = Workers share stores or invoke external services. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-8c3caa8382ca|Your Sub-Agents Are a Distributed System]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has constraint** this entity · description · scope = No truth guarantee or global clock; consistency and availability trade-offs remain. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-9ba2fd11ebc1|Your Sub-Agents Are a Distributed System]]
