---
type: kg-entity
kg_id: software-delivery-lifecycle
entity_kind: process
aliases: ["Software delivery lifecycle"]
tags: ["kg/process", "topic/software-factories"]
---
# Software delivery lifecycle

Activities for initiating, implementing, verifying, releasing, and learning from a software change.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-architecture-decision|Architecture trade-off decision]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-9f1998d8737a|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-assisted-maintenance|Agent-assisted maintenance]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-ba5a286bf073|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-requirements-work|Agent-assisted requirements work]] · description · outputs = ['specification', 'early working prototype'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-fe5be3b0dfe4|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-e4ada6574c83|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · scope = Deterministic input and output correctness. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-e89288d0a73a|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **modifies** this entity · description · scope = Automate appropriate manual execution within existing practices including issues, checks, rollouts and alerts. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-8027009be519|12 Rules for a Software Factory That Doesn't Ship Slop]]
