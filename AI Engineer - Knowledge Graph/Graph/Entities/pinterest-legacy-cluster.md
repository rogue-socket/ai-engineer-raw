---
type: kg-entity
kg_id: pinterest-legacy-cluster
entity_kind: step
aliases: ["Embed and cluster terms"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Embed and cluster terms

Group semantically related activity using hierarchical clustering.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-name|Name the cluster]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-c16dc36e653c|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-92c1233509d2|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-extract|Extract action keywords]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-67f54d4133e7|From Activity to Intent]]
