---
type: kg-entity
kg_id: pstack-benny-triage
entity_kind: process
aliases: ["Pstack Benny triage workflow"]
tags: ["kg/process", "topic/software-factories"]
---
# Pstack Benny triage workflow

Deduplicate reports and publish a source-thread verdict only under a validated contract.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-compensate|Compensate verified partial failure]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-62b60eecbf97|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-freeze-thread|Freeze source thread]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-1df1c53258dc|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-25cef0a310fe|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-record-tracker|Write tracker issue when needed]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-2dc6265b30dd|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage-dedupe|Classify and deduplicate report]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-7efc390aab76|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny|Pstack Benny pack]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d27014a11c7a|Pstack Architecture: A Bottom-Up Analysis]]
