---
type: kg-entity
kg_id: cloudflare-search-serve
entity_kind: step
aliases: ["Resolve and serve query"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Resolve and serve query

Apply zone access policy and return ranked retrieved excerpts.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-search-governance|Zone search access controls]] · reported · controls = ['bot management', 'AI Crawl Control', 'WAF'] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-ab4c09bd2721|Introducing Search for Agents]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-ranked-markdown-results|Ranked site retrieval excerpts]] · definition · output = Retrieved excerpts with relevance scores. · query types = Keyword and natural language as supported by configured retrieval. · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-437a4dbfd8da|Introducing Search for Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/http-query-method|HTTP QUERY method]] · description · accepted request bodies = ['plain text', 'JSON'] · client adoption = Article discusses work or discussion in browsers, curl and undici. · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-784d25b9baea|Introducing Search for Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-advertise|Advertise site-owned search endpoint]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-2e75393b4c0b|Introducing Search for Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-index|Provision and index the zone]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-d1fdc993b3a1|Introducing Search for Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-1b01fd2891b4|Introducing Search for Agents]]
