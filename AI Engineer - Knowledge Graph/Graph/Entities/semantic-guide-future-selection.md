---
type: kg-entity
kg_id: semantic-guide-future-selection
entity_kind: step
aliases: ["Update guidance for future runs"]
tags: ["kg/step", "topic/ontologies"]
---
# Update guidance for future runs

Use recent evidence to guide source selection across agents.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/cross-agent-source-learning|Cross-agent source-selection learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-97f44cabd413|Thinner Agents on a Smarter Substrate]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-resolve-data-need|Resolve business data need]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · condition = A subsequent agent run needs to choose a source. · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-5b95dce49bfb|Thinner Agents on a Smarter Substrate]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-record-outcome|Record source outcome and context]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-8cac3496699a|Thinner Agents on a Smarter Substrate]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-85ad027844eb|Thinner Agents on a Smarter Substrate]]
