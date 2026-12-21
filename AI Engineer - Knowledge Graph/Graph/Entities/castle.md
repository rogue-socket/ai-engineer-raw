---
type: kg-entity
kg_id: castle
entity_kind: method
aliases: ["CASTLE"]
tags: ["kg/method", "topic/search-recommendations"]
---
# CASTLE

Generate natural-language search data by combining observed listing preferences with LLM-authored contrastive queries.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/natural-language-search-cold-start|Natural-language search cold start]] · description · requirements = Representative synthetic queries and relevance labels at launch. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-b727d3bc195b|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-8c47a03e8289|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-pair-listings|Select contrastive listing pair]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-74b17ff5aba8|CASTLE: Training Natural Language Search Before the First Real Query]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/long-tail-search-intent|Long-tail search intent]] · reported · mechanism = Condition generation on particular listing characteristics even after organic traffic accumulates. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-84c7e2c89388|CASTLE: Training Natural Language Search Before the First Real Query]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-judge|CASTLE Virtual Judge]] · description · condition = No contrastively grounded pair, including some new listings; label assigned directly by LLM. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-046e59e4638a|CASTLE: Training Natural Language Search Before the First Real Query]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/airbnb|Airbnb]] **performs** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-e059a8bb79c6|CASTLE: Training Natural Language Search Before the First Real Query]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-r|CASTLE-R]] **implements** this entity · description · condition = Real query traffic is available for seeds. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-1a0dcf204541|CASTLE: Training Natural Language Search Before the First Real Query]]
