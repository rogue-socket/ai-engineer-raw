---
type: kg-entity
kg_id: netflix-ai-discover
entity_kind: implementation
aliases: ["Netflix AI Discover"]
tags: ["kg/implementation", "topic/search-recommendations", "topic/orchestration"]
---
# Netflix AI Discover

TV application feature for selecting themes and exploring catalog suggestions.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-ui-surface|AI Discover remote-only interaction]] · description · scope = Themes, selection and feedback. Generated labels and explanations were safety-evaluated before launch. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-5b251aa706fa|Engineering AI Discover]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] · description · product = Theme-based discovery for governed, catalog-backed TV results. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-459b17d614f4|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-063d10caa129|Engineering AI Discover]]
