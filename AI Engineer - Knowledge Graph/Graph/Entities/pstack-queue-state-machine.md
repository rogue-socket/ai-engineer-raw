---
type: kg-entity
kg_id: pstack-queue-state-machine
entity_kind: implementation
aliases: ["Pstack queued-stack state machine"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Pstack queued-stack state machine

Carry typed queue state through planning, applying snapshots and re-evaluation.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-wrong-pr-attribution|Pstack pending-check attribution bug]] · description · correctness = Maintain pending rows under the actual owner rather than accumulate under a frontier. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-9241a11eaf7b|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-decision-core|Pstack pure PR decision core]] **uses** this entity · description · work kinds = ['whole-stack-sweep', 'frontier-poll'] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ab53bd190139|Pstack Architecture: A Bottom-Up Analysis]]
