---
type: kg-entity
kg_id: netflix-discover-acknowledge
entity_kind: step
aliases: ["Acknowledge a generation request"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Acknowledge a generation request

Let the TV show a waiting state while generation proceeds.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-a16eab84da3d|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Generation is required. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-9f4254eea4bd|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-49f566baca9f|Engineering AI Discover]]
