---
type: kg-entity
kg_id: gsd-eager-import-leak
entity_kind: problem
aliases: ["Conditional eager-import context leak"]
tags: ["kg/problem", "topic/context-engineering"]
---
# Conditional eager-import context leak

Some hosts load an import even within a conditional branch.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-conditional-workflow-read|GSD conditional workflow resource loading]] **mitigates** this entity · description · exception = Always-MVP phase can eagerly import resources it always needs. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-95d682e4a980|GSD Core Architecture: A Bottom-Up Analysis]]
