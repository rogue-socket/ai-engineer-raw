---
type: kg-entity
kg_id: netflix-discover-request-workflow
entity_kind: process
aliases: ["AI Discover request workflow"]
tags: ["kg/process", "topic/search-recommendations"]
---
# AI Discover request workflow

Capture request context, choose and check plans, load required context, execute, and deliver a page.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-acknowledge|Acknowledge a generation request]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-49f566baca9f|Engineering AI Discover]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-capture|Gather request context]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-825db985a214|Engineering AI Discover]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-deliver|Present the resolved page]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-2d6ab0808c37|Engineering AI Discover]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-4ccefcd699d7|Engineering AI Discover]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-8ca872e846b7|Engineering AI Discover]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-fallback|Use tested plan when live proposal fails]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-c13cf0a7ee7b|Engineering AI Discover]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-select|Select established or live plan]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-94f0c939f2c9|Engineering AI Discover]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-1ceeff6f9027|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-2a768e4ca4f6|Engineering AI Discover]]
