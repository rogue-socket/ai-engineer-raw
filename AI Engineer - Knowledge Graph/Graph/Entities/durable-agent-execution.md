---
type: kg-entity
kg_id: durable-agent-execution
entity_kind: process
aliases: ["Durable agent execution"]
tags: ["kg/process", "topic/agent-harnesses"]
---
# Durable agent execution

Persist an agent and sandbox's execution state and resume long-running work after interruption.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · proposal · scope = Avoid expensive idle resources during delayed inference and allow discounted scheduling. · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-2d252d039b55|Build the Workshop Before the Software Factory (AI Engineering)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-checkpoint|Checkpoint agent state]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-a2370411b61e|Build the Workshop Before the Software Factory (AI Engineering)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-resume|Resume checkpointed execution]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-71bc62c15ead|Build the Workshop Before the Software Factory (AI Engineering)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-suspend|Suspend agent and sandbox]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-d2ce71c602c2|Build the Workshop Before the Software Factory (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-workshop-talk|Build the Workshop Before the Software Factory]] **proposes** this entity · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-c81d7acf652f|Build the Workshop Before the Software Factory (AI Engineering)]]
