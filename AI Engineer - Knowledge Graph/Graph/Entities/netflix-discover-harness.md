---
type: kg-entity
kg_id: netflix-discover-harness
entity_kind: implementation
aliases: ["Netflix AI Discover intelligence layer"]
tags: ["kg/implementation", "topic/agent-harnesses"]
---
# Netflix AI Discover intelligence layer

Controller, validated plan, and executor coordinating recommendation and generation capabilities.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · scope = Common interface, interchangeable capability versions, server-side configuration, automatic checks and LLM judges before switching. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-b137627d9359|Engineering AI Discover]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-async-delivery|Asynchronous AI Discover generation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-a3321d6e39dd|Engineering AI Discover]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-controller|AI Discover controller]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-0849447e90ac|Engineering AI Discover]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-executor|AI Discover executor]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-53532aad546f|Engineering AI Discover]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-2a768e4ca4f6|Engineering AI Discover]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/plan-and-execute-agent-pattern|Plan-and-execute agent pattern]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-7edff44a230a|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover|Netflix AI Discover]] **uses** this entity · description · product = Theme-based discovery for governed, catalog-backed TV results. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-459b17d614f4|Engineering AI Discover]]
