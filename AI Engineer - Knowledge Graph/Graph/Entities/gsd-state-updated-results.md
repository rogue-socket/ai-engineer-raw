---
type: kg-entity
kg_id: gsd-state-updated-results
entity_kind: artifact
aliases: ["GSD persisted updated-field report"]
tags: ["kg/artifact", "topic/orchestration"]
---
# GSD persisted updated-field report

Reports real dotted-leaf changes, excluding automatic last_updated stamps but including actual head changes.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-report|Report persisted state changes]] **produces** this entity · description · exclusion = Automatic last_updated cannot prove a real patch. state_head reports a truly changed head. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-2a2d1b1afd59|GSD Core Architecture: A Bottom-Up Analysis]]
