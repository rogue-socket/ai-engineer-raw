---
type: kg-entity
kg_id: cloudflare-search-index
entity_kind: step
aliases: ["Provision and index the zone"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Provision and index the zone

Create an AI Search instance and crawl supported content.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-d1fdc993b3a1|Introducing Search for Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-enable|Enable zone search]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-0074d84807ad|Introducing Search for Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-98b55d55f21d|Introducing Search for Agents]]
