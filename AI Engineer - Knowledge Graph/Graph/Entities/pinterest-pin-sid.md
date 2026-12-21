---
type: kg-entity
kg_id: pinterest-pin-sid
entity_kind: artifact
aliases: ["Pinterest Pin semantic ID"]
tags: ["kg/artifact", "topic/search-recommendations"]
---
# Pinterest Pin semantic ID

64-bit quantized Pin representation unpacked as model vocabulary tokens.

## Outgoing

- **has value** 64 bits · reported · metric = identifier width · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-2c404f2c3da6|From Activity to Intent]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-item-id|Semantic item identifier]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-534213d58e08|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-pin-encoding-policy|Pinterest Pin history encoding policy]] **uses** this entity · description · method = Residual-quantized VAE and continued pretraining; tokens sacrifice direct prompt interpretability. · fallback = Keep tags for sparse engagement and literal text for search queries. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-018768aaac62|From Activity to Intent]]
