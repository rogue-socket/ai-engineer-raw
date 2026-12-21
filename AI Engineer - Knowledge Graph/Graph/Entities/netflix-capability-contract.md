---
type: kg-entity
kg_id: netflix-capability-contract
entity_kind: artifact
aliases: ["AI Discover capability contract"]
tags: ["kg/artifact", "topic/search-recommendations"]
---
# AI Discover capability contract

Versioned unit declaring approved operation, typed inputs and outputs, permitted context, and failure behavior.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/generative-recommendation|Generative recommendation]] · description · scope = Wrappers call proven search and ranking. Narrow LLM tasks generate themes, titles or explanations. · design tradeoff = Capability granularity balances composition against planner errors. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-43ad4f6a1434|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-plan|AI Discover capability plan]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-11b7d190ffed|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-executor|AI Discover executor]] **enforces** this entity · description · execution = Typed transfers, deadlines, fallbacks, and parallel independent steps. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-64750e24c704|Engineering AI Discover]]
