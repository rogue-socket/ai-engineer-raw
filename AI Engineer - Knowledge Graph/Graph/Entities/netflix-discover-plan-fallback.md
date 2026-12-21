---
type: kg-entity
kg_id: netflix-discover-plan-fallback
entity_kind: step
aliases: ["Use tested plan when live proposal fails"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Use tested plan when live proposal fails

Select a known plan when the live planner is slow or submitted an invalid proposal.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Selected fallback plan is submitted to the same checks. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-de2f7fc04be9|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-select|Select established or live plan]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Live planner exceeds its deadline. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-63122ad7b55b|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Live planner output fails validation. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-098614e9ac87|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-c13cf0a7ee7b|Engineering AI Discover]]
