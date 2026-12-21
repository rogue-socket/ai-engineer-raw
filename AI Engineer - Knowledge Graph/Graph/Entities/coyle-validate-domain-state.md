---
type: kg-entity
kg_id: coyle-validate-domain-state
entity_kind: step
aliases: ["Validate domain state and proposed effect"]
tags: ["kg/step", "topic/verification"]
---
# Validate domain state and proposed effect

Check allowed states, entities, relations, and effects before committing a protected change.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-domain-validation|Semantic domain validation]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-d57fc6542a2f|Why Agentic Systems Need Ontologies]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-execute-tool|Execute allowed external action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = Applicable constraints pass and authorize the effect. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-a8204dc99060|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-tool-input|Validate tool input types]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = The input has the required types. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-7d8a9ec1f093|Why Agentic Systems Need Ontologies]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-75359f15f827|Why Agentic Systems Need Ontologies]]
