---
type: kg-entity
kg_id: netflix-discover-plan-select
entity_kind: step
aliases: ["Select established or live plan"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Select established or live plan

Route to a tested plan or a planner's proposal.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-fallback|Use tested plan when live proposal fails]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Live planner exceeds its deadline. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-63122ad7b55b|Engineering AI Discover]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-45202940b30c|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-capture|Gather request context]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-d40368e2f5a1|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-94f0c939f2c9|Engineering AI Discover]]
