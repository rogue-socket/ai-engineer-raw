---
type: kg-entity
kg_id: semantic-execute-source
entity_kind: step
aliases: ["Use a mapped data source"]
tags: ["kg/step", "topic/ontologies"]
---
# Use a mapped data source

Select and execute against a candidate source.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-record-outcome|Record source outcome and context]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-b13ae9fde813|Thinner Agents on a Smarter Substrate]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-resolve-data-need|Resolve business data need]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-e16a71200cf5|Thinner Agents on a Smarter Substrate]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-247bdc8d076e|Thinner Agents on a Smarter Substrate]]
