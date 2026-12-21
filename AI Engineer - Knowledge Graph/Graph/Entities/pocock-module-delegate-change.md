---
type: kg-entity
kg_id: pocock-module-delegate-change
entity_kind: step
aliases: ["Delegate bounded implementation"]
tags: ["kg/step", "topic/software-design"]
---
# Delegate bounded implementation

Ask for a controlled change and inspect how much exploration and verification it needs.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-boundary|Architecture boundary]] · recommendation · measure = ['unrelated files explored', 'verification time'] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-codebase-readiness#^a-fa936aa690ec|Your Codebase Is Not Ready for AI]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-boundary-check|Add a behavior test through interface]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-codebase-readiness#^a-8459ee1c7ddc|Your Codebase Is Not Ready for AI]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-codebase-readiness#^a-9bdcfc02a5e7|Your Codebase Is Not Ready for AI]]
