---
type: kg-entity
kg_id: netflix-discover-execute
entity_kind: step
aliases: ["Execute typed capabilities"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Execute typed capabilities

Run dependent activities in order and independent activities concurrently.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-member-taste-summary|Netflix member taste summary]] · description · scope = Provided to theme or explanation steps when applicable. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-91f94dd54e48|Engineering AI Discover]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-deliver|Present the resolved page]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-48af35368857|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-acknowledge|Acknowledge a generation request]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-a16eab84da3d|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = The accepted plan can execute inline without generation. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-ca7feec82471|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-4ccefcd699d7|Engineering AI Discover]]
