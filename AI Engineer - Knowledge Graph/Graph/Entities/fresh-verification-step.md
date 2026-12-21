---
type: kg-entity
kg_id: fresh-verification-step
entity_kind: step
aliases: ["Fresh verifier step"]
tags: ["kg/step", "topic/verification"]
---
# Fresh verifier step

A separate read-only agent checks the change against requirements.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/read-only-review|Read-only review]] · recommendation · condition = Fresh thread and check against requirements. · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-2bfce96a157f|7 Agent Orchestration Patterns Backed by Research]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/builder-implementation-step|Builder implementation step]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/builder-verifier|Builder and verifier]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-6dd60129b6b6|7 Agent Orchestration Patterns Backed by Research]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/builder-verifier|Builder and verifier]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-c8a133a9ca7f|7 Agent Orchestration Patterns Backed by Research]]
