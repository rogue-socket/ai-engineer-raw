---
type: kg-entity
kg_id: coyle-validate-tool-input
entity_kind: step
aliases: ["Validate tool input types"]
tags: ["kg/step", "topic/verification"]
---
# Validate tool input types

Check structured parameters before the operation proceeds.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/tool-input-type-validation|Tool input type validation]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-dc514c4ace3a|Why Agentic Systems Need Ontologies]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-domain-state|Validate domain state and proposed effect]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = The input has the required types. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-7d8a9ec1f093|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-tool-proposal|Propose a structured tool action]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-536acdce9c6b|Why Agentic Systems Need Ontologies]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-5203eda7e4a0|Why Agentic Systems Need Ontologies]]
