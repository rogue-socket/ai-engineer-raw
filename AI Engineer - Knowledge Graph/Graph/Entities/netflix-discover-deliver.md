---
type: kg-entity
kg_id: netflix-discover-deliver
entity_kind: step
aliases: ["Present the resolved page"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Present the resolved page

Return the grounded recommendations or notify the TV to fetch the generated page.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-48af35368857|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-2d6ab0808c37|Engineering AI Discover]]
