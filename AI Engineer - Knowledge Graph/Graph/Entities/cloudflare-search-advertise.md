---
type: kg-entity
kg_id: cloudflare-search-advertise
entity_kind: step
aliases: ["Advertise site-owned search endpoint"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Advertise site-owned search endpoint

Attach instructions and request metadata to HTML or Markdown responses.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-2e75393b4c0b|Introducing Search for Agents]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-search-discovery-metadata|Agent search discovery metadata]] · definition · fields = ['agent:instructions', 'agent:endpoint', 'agent:method', 'agent:documentation'] · formats = HTML meta tags or YAML front matter when Markdown conversion is active. · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-d6442b00328f|Introducing Search for Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-enable|Enable zone search]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-c878f5fddee3|Introducing Search for Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents#^a-c05d6a0271ae|Introducing Search for Agents]]
