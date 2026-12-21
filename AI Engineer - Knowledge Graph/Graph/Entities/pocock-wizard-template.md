---
type: kg-entity
kg_id: pocock-wizard-template
entity_kind: implementation
aliases: ["Pocock wizard template"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Pocock wizard template

Fixed shell toolkit creates staged human-operated delivery routines.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/idempotent-state-operation|Idempotent state operation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-efa11e3af75c|Skills for Real Engineers: A Bottom-Up Analysis]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-safety-contract|Pocock generated wizard safety contract]] · description · behavior = Secret input remains hidden, repeated values upsert preserving existing permissions, unavailable external integration yields a manual fallback, and only current stage is visible. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-1fc79c407de2|Skills for Real Engineers: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-static-trace|Pocock wizard static trace]] · description · scope = Match all expected destinations and CI variable names. Interactive flow is assessed statically rather than executing human-dependent steps. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-3a2c40369d75|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-00579a2c3a29|Skills for Real Engineers: A Bottom-Up Analysis]]
