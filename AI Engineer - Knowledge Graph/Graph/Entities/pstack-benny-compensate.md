---
type: kg-entity
kg_id: pstack-benny-compensate
entity_kind: step
aliases: ["Compensate verified partial failure"]
tags: ["kg/step", "topic/verification", "topic/software-factories"]
---
# Compensate verified partial failure

Undo an earlier tracker write when verdict delivery fails and verify the compensation.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-idempotent-operations|Idempotent operations]] · description · verification = Confirm reversal or record failure rather than retrying blindly. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ea3d89d5b855|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · condition = A tracker write succeeded but verdict delivery failed. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-c23646063a25|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-62b60eecbf97|Pstack Architecture: A Bottom-Up Analysis]]
