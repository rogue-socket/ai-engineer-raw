---
type: kg-entity
kg_id: castle-generate-query
entity_kind: step
aliases: ["Generate distinguishing search query"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Generate distinguishing search query

Prompt an LLM for a query the positive listing satisfies and the negative listing does not.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/contrastive-listing-pair|Contrastive listing pair]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-9fd0158966d7|CASTLE: Training Natural Language Search Before the First Real Query]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-labeled-triplet|CASTLE labeled search triplet]] · description · scope = Preference supplies construction label; human relevance agreement was measured separately. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-1f675c6eca86|CASTLE: Training Natural Language Search Before the First Real Query]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-search-query|Synthetic search query]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-9bdae2e6781f|CASTLE: Training Natural Language Search Before the First Real Query]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-query-generation-controls|CASTLE query generation controls]] · description · controls = Template variation, few-shot seeds, and distinguishing attributes; vary length and phrasing to avoid collapse. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-6e0669490645|CASTLE: Training Natural Language Search Before the First Real Query]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/search-query-seed|Search query seed]] · description · examples = About 500 user research seeds. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-ef3ec764eff9|CASTLE: Training Natural Language Search Before the First Real Query]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-pair-listings|Select contrastive listing pair]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-2c526d47fb54|CASTLE: Training Natural Language Search Before the First Real Query]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-8c47a03e8289|CASTLE: Training Natural Language Search Before the First Real Query]]
