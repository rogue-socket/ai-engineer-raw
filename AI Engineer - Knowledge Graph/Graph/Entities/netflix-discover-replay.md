---
type: kg-entity
kg_id: netflix-discover-replay
entity_kind: method
aliases: ["AI Discover offline request replay"]
tags: ["kg/method", "topic/search-recommendations"]
---
# AI Discover offline request replay

Re-run recorded requests against prompts, models or rules and evaluate behavior.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-record|AI Discover request evidence]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-2b56d574cc8c|Engineering AI Discover]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] · description · other checks = ['automated evaluators', 'human assessment'] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-d0d9d3857131|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] **proposes** this entity · proposal · future = Generate candidate improvements, replay safely, and retain only validated gains. Current process includes manually selected changes. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-740917ae81ba|Engineering AI Discover]]
