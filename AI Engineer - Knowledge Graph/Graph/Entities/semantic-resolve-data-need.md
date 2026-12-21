---
type: kg-entity
kg_id: semantic-resolve-data-need
entity_kind: step
aliases: ["Resolve business data need"]
tags: ["kg/step", "topic/ontologies"]
---
# Resolve business data need

Use domain meaning, mappings, and governance to find candidate sources.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-data-governance|Shared data governance]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-db59920b2602|Thinner Agents on a Smarter Substrate]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-execute-source|Use a mapped data source]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-e16a71200cf5|Thinner Agents on a Smarter Substrate]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-data-mapping|Business-to-physical-source mapping]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-fe33f87674fe|Thinner Agents on a Smarter Substrate]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-guide-future-selection|Update guidance for future runs]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] · condition = A subsequent agent run needs to choose a source. · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-5b95dce49bfb|Thinner Agents on a Smarter Substrate]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Semantic-layer source-selection feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer#^a-bf76cc82a382|Thinner Agents on a Smarter Substrate]]
