---
type: kg-entity
kg_id: factory-score-traces
entity_kind: step
aliases: ["Score production attempts"]
tags: ["kg/step", "topic/evaluation", "topic/software-factories"]
---
# Score production attempts

Evaluate traced attempts and aggregate recurring failures.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-online-scoring|Factory online scoring]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-ead038c40e79|How to Build a Software Factory That Improves Itself]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-propose-fix|Propose factory definition changes]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-6480d00b6038|How to Build a Software Factory That Improves Itself]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-a1fdc0852ccb|How to Build a Software Factory That Improves Itself]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-trace-ingest|Capture production traces]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-40ce448bd782|How to Build a Software Factory That Improves Itself]]
