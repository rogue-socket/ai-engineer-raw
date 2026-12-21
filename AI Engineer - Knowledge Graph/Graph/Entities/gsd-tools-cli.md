---
type: kg-entity
kg_id: gsd-tools-cli
entity_kind: implementation
aliases: ["GSD tools CLI"]
tags: ["kg/implementation", "topic/orchestration"]
---
# GSD tools CLI

gsd-tools.cjs centralizes configuration, role resolution, Git operations, phases and verification.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-lazy-cli-load|GSD CLI first-use module loading]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c08bf90bdd82|GSD Core Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-routing-hub|GSD CommandRoutingHub]] · description · errors = ['UnknownCommand', 'InvalidArgs', 'HandlerRefusal', 'HandlerFailure', 'VerificationStatusInvalid'] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-1444373fd0dc|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **has part** this entity · description · reason = Consolidates repeated shell commands from workflows, agent files and hooks. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-123011332378|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-load|Load worker context]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-dfe4aea4466e|GSD Core Architecture: A Bottom-Up Analysis]]
