---
type: kg-entity
kg_id: tlc-model-checker
entity_kind: implementation
aliases: ["TLC model checker"]
tags: ["kg/implementation", "topic/verification"]
---
# TLC model checker

Tool computing reachable state and property verdicts for a bounded TLA+ model.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-tlc-evidence|TLC check output]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-36348e539a58|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-choose-graph|Choose full reachable graph or witness paths]] **uses** this entity · description · large space path = Construct shortest counterexample witnesses in the same graph representation. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-030fb3864914|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-pin-tools|Pin reproducible model-checker runtime]] **uses** this entity · description · version = TLC 1.7.4 with Temurin 25, one worker and pinned checking settings. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0073f30a5a8c|Pstack Architecture: A Bottom-Up Analysis]]
