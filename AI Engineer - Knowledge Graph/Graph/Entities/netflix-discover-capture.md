---
type: kg-entity
kg_id: netflix-discover-capture
entity_kind: step
aliases: ["Gather request context"]
tags: ["kg/step", "topic/context-engineering"]
---
# Gather request context

Collect signals about the selected theme and current context.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-select|Select established or live plan]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-d40368e2f5a1|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-825db985a214|Engineering AI Discover]]
