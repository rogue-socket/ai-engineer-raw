---
type: kg-entity
kg_id: pstack-benny-triage-dedupe
entity_kind: step
aliases: ["Classify and deduplicate report"]
tags: ["kg/step", "topic/software-factories"]
---
# Classify and deduplicate report

Compare with the tracker and choose the supported verdict.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · condition = Use the existing record or verdict without a new issue. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0083bf6dcf90|Pstack Architecture: A Bottom-Up Analysis]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-record-tracker|Write tracker issue when needed]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · condition = A new tracker issue is warranted. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-5c9d975dc647|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-freeze-thread|Freeze source thread]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b41e63861996|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-7efc390aab76|Pstack Architecture: A Bottom-Up Analysis]]
