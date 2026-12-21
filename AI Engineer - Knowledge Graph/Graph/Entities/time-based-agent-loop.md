---
type: kg-entity
kg_id: time-based-agent-loop
entity_kind: process
aliases: ["Time-based agent loop"]
tags: ["kg/process", "topic/orchestration"]
---
# Time-based agent loop

A recurring interval triggers work on changing inputs or polls an external state.

## Outgoing

- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-3bc30b4059f6|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-loop-command|Claude Code /loop]] **implements** this entity · description · environment = Local session. Turning the machine off stops it. Resuming can restore an unexpired loop. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-124977f6da5c|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-schedule-command|Claude Code /schedule]] **implements** this entity · description · environment = Cloud. Use for work that outlives the local session. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-1ec6e778a529|Practical Loop Engineering]]
