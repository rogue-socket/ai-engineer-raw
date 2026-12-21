---
type: kg-entity
kg_id: execution-trace
entity_kind: artifact
aliases: ["Execution trace", "trajectory trace"]
tags: ["kg/artifact", "topic/prompt-optimization"]
---
# Execution trace

A record of what occurred during an attempted task, such as model outputs, tool results, and errors.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/branching-message-trace|Branching message trace]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-67f4ec6701c3|Modern Post-Training]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **consumes** this entity · reported · other evidence = PRs, decision records and code changes. · examples = Daily suggestions for CI setup, linting, tests and skills. · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-53aba143f88d|40× More Merged PRs With 2.7× the Engineers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-online-scoring|Factory online scoring]] **consumes** this entity · recommendation · signals = Task-specific failure modes alongside DORA and spend metrics. · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-2396edd16e42|How to Build a Software Factory That Improves Itself]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-trace-ingest|Capture production traces]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-5b979ce01957|How to Build a Software Factory That Improves Itself]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-ed6fd0362818|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reflective-prompt-revision|Reflective prompt revision]] **consumes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-b6636cfb1fa9|Beating RL With Reflection]]
