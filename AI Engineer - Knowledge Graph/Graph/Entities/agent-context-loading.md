---
type: kg-entity
kg_id: agent-context-loading
entity_kind: method
aliases: ["Agent context loading"]
tags: ["kg/method", "topic/context-engineering"]
---
# Agent context loading

Choose which instructions, knowledge, memory, examples, tools, and constraints to supply at each turn.

## Outgoing

- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · description · scope = Too much always-loaded context raises spend and can obscure signal. Too little can omit required rules. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-d5491e0a4c2e|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-agent-context|Dynamic agent context]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-2f054df2be39|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/static-agent-context|Static agent context]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-6b6f889dbfc2|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **proposes** this entity · recommendation · practice = Version and review the division between static and dynamic context. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-1262d632c540|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **applies** this entity · recommendation · pull = Load task-specific skill on demand for implementation. · push = Inject required reviewer rules directly. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-96f776b8eafa|Full Walkthrough Workflow for AI Coding]]
