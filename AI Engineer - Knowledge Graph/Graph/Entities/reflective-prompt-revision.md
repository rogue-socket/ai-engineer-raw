---
type: kg-entity
kg_id: reflective-prompt-revision
entity_kind: activity
aliases: ["Reflective prompt revision"]
tags: ["kg/activity", "topic/prompt-optimization", "topic/context-engineering"]
---
# Reflective prompt revision

Use a model and diagnostic feedback to propose a change to a prompt.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/diagnostic-feedback|Diagnostic feedback]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-b225d3bc1062|Beating RL With Reflection]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-b6636cfb1fa9|Beating RL With Reflection]]
- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · output = Revised candidate prompt · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-cb0e5775fd54|Beating RL With Reflection]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reflection-model|Reflection model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-51e80ea10015|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-reflective-revision|GEPA reflective revision]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-25339c03a9e3|Beating RL With Reflection]]
