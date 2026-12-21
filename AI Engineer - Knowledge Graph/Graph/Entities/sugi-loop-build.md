---
type: kg-entity
kg_id: sugi-loop-build
entity_kind: step
aliases: ["Build and verify stage"]
tags: ["kg/step", "topic/verification"]
---
# Build and verify stage

Implement and independently verify the selected design.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/builder-verifier|Builder and verifier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-32be0b9f0007|7 Agent Orchestration Patterns Backed by Research]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-review|Specialist findings stage]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-b1973b560707|7 Agent Orchestration Patterns Backed by Research]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-1158f7007d85|7 Agent Orchestration Patterns Backed by Research]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-design|Council design stage]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-90c977c9aecb|7 Agent Orchestration Patterns Backed by Research]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-review|Specialist findings stage]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] · condition = Review findings require implementation rework. · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-be8ffe58dc55|7 Agent Orchestration Patterns Backed by Research]]
