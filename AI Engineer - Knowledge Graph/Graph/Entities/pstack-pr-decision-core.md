---
type: kg-entity
kg_id: pstack-pr-decision-core
entity_kind: implementation
aliases: ["Pstack pure PR decision core"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Pstack pure PR decision core

Classifies already fetched snapshots and selects the next stack decision.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-boundary-discipline|Boundary discipline]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b20cdcb03592|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-queue-state-machine|Pstack queued-stack state machine]] · description · work kinds = ['whole-stack-sweep', 'frontier-poll'] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ab53bd190139|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-35ce053cf2ce|Pstack Architecture: A Bottom-Up Analysis]]
