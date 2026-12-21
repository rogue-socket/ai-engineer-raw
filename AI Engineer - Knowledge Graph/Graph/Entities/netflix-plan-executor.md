---
type: kg-entity
kg_id: netflix-plan-executor
entity_kind: implementation
aliases: ["AI Discover executor"]
tags: ["kg/implementation", "topic/search-recommendations"]
---
# AI Discover executor

Run typed steps with deadlines, fallbacks, and parallel execution of independent work.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-plan|AI Discover capability plan]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-cd2364113045|Engineering AI Discover]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-contract|AI Discover capability contract]] · description · execution = Typed transfers, deadlines, fallbacks, and parallel independent steps. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-64750e24c704|Engineering AI Discover]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-record|AI Discover request evidence]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-f6c725a276eb|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **has part** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-53532aad546f|Engineering AI Discover]]
