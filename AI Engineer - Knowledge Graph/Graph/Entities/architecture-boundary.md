---
type: kg-entity
kg_id: architecture-boundary
entity_kind: rule
aliases: ["Architecture boundary"]
tags: ["kg/rule", "topic/software-design"]
---
# Architecture boundary

Enforced separation restricting dependencies or operations between components.

## Outgoing

- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/change-blast-radius|Change blast radius]] · recommendation · supporting design = ['legible layout', 'small call stacks', 'dependency injection', 'types and test seams'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-60f5afca9aba|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dune-framework|Dune]] **enforces** this entity · reported · example = Separate main/renderer directories and block cross-imports with dependency and lint checks. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-all-code-is-slop-2026#^a-c155dd0e941f|All Code Is Slop (Except Mine) — Combined]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-all-code-is-slop-architecture-2026#^a-4bacbeb465d5|All Code Is Slop (Except Mine) — AI Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/module-public-contract|Module public contract]] **applies** this entity · recommendation · ownership = People own publicly observable guarantees, and agents can change implementations within them. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-codebase-readiness#^a-bcf20b719036|Your Codebase Is Not Ready for AI]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-delegate-change|Delegate bounded implementation]] **uses** this entity · recommendation · measure = ['unrelated files explored', 'verification time'] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-codebase-readiness#^a-fa936aa690ec|Your Codebase Is Not Ready for AI]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-reject-impossible-state|Pstack impossible-state rejection principle]] **supports** this entity · description · example = Do not represent paid and pending at once. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-42adba55e607|Pstack: How a Cursor Engineer Ships Code With AI]]
