---
type: kg-entity
kg_id: standard-agent-thread
entity_kind: environment
aliases: ["Standard Agent thread"]
tags: ["kg/environment", "topic/agent-harnesses"]
---
# Standard Agent thread

Isolated working context with messages, tools, state, and optional runtime capabilities.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/authorized-toolset|Authorized toolset]] · description · other scope = Messages, subagents, KV/file state, and optionally code sandboxing and endpoints. · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-0484ae9717a7|Every Company Is Building Agents That Can't Work Together]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-hook|Execution hook]] · description · behavior = Deterministic lifecycle events, including optional parent hooks. · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-5c87dfccf187|Every Company Is Building Agents That Can't Work Together]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-5bfcd8482224|Every Company Is Building Agents That Can't Work Together]]
