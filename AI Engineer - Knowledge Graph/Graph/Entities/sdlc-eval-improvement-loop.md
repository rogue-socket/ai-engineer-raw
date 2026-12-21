---
type: kg-entity
kg_id: sdlc-eval-improvement-loop
entity_kind: process
aliases: ["Agent evaluation improvement loop"]
tags: ["kg/process", "topic/evaluation"]
---
# Agent evaluation improvement loop

Use benchmark and production failures to revise prompts or tools and check for regressions.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-cluster|Cluster agent failures]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-8d123271ad49|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-monitor|Monitor live behavior]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-756cc8e767a6|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-regression|Check evaluation regressions]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-6ff53f8071d1|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-repair|Revise the prompt or tool]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-fa752dbc9bf2|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-run|Run benchmark]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-2327268a8080|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/software-delivery-lifecycle|Software delivery lifecycle]] **uses** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-e4ada6574c83|The New Software Lifecycle]]
