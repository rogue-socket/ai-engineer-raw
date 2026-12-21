---
type: kg-entity
kg_id: netflix-memory-hub
entity_kind: implementation
aliases: ["Netflix Memory Hub"]
tags: ["kg/implementation", "topic/agent-memory"]
---
# Netflix Memory Hub

Per-member store of taste summaries and explicit preference feedback.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-member-taste-summary|Netflix member taste summary]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-51066c660056|Engineering AI Discover]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-explicit-member-feedback|Netflix explicit member feedback]] · description · timing = Feedback also applies immediately. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-3d9b65fe1747|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] **uses** this entity · description · scope = Retrieve only what the plan declares. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-02f745088580|Engineering AI Discover]]
