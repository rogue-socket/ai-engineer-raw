---
type: kg-entity
kg_id: cloudflare-search-enable
entity_kind: step
aliases: ["Enable zone search"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Enable zone search

Select the dashboard action or call the supported configuration API.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-advertise|Advertise site-owned search endpoint]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-c878f5fddee3|Introducing Search for Agents]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-index|Provision and index the zone]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-0074d84807ad|Introducing Search for Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-7a1ce079156f|Introducing Search for Agents]]
