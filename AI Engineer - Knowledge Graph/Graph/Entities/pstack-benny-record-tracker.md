---
type: kg-entity
kg_id: pstack-benny-record-tracker
entity_kind: step
aliases: ["Write tracker issue when needed"]
tags: ["kg/step", "topic/software-factories"]
---
# Write tracker issue when needed

Create an issue only in the appropriate path.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0cf63222edc5|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage-dedupe|Classify and deduplicate report]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · condition = A new tracker issue is warranted. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-5c9d975dc647|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-2dc6265b30dd|Pstack Architecture: A Bottom-Up Analysis]]
