---
type: kg-entity
kg_id: netflix-capability-plan
entity_kind: artifact
aliases: ["AI Discover capability plan"]
tags: ["kg/artifact", "topic/search-recommendations"]
---
# AI Discover capability plan

Directed acyclic graph of approved activities leading to precisely one TV page.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-contract|AI Discover capability contract]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-11b7d190ffed|Engineering AI Discover]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-invariants|AI Discover plan invariants]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-d77f857301e7|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-controller|AI Discover controller]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-9747db9e411f|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-executor|AI Discover executor]] **consumes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-cd2364113045|Engineering AI Discover]]
