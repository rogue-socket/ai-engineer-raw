---
type: kg-entity
kg_id: pinterest-legacy-rank
entity_kind: step
aliases: ["Rank and diversify journeys"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Rank and diversify journeys

Apply a pointwise ranker and similarity penalty.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-classify|Infer journey lifecycle stage]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-7d2cf1f815d6|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-be776d753368|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-name|Name the cluster]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-2502d816676e|From Activity to Intent]]
