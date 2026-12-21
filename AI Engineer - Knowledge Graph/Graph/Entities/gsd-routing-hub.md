---
type: kg-entity
kg_id: gsd-routing-hub
entity_kind: implementation
aliases: ["GSD CommandRoutingHub"]
tags: ["kg/implementation", "topic/orchestration"]
---
# GSD CommandRoutingHub

Returns a typed dispatch result under a closed error taxonomy.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-gate-result-contract|GSD GateResult contract]] · description · behavior = Gates own pure verdicts; router translates into output. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-d03151bacca5|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-capability-registries|GSD capability dispatch registries]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-5ea00c9abafd|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-command-router-migration|GSD command dispatcher migration]] **modifies** this entity · reported · status = Family registry shipped; leaf table transition still staged under ADR-2346. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-53e09901933f|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-tools-cli|GSD tools CLI]] **has part** this entity · description · errors = ['UnknownCommand', 'InvalidArgs', 'HandlerRefusal', 'HandlerFailure', 'VerificationStatusInvalid'] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-1444373fd0dc|GSD Core Architecture: A Bottom-Up Analysis]]
