---
type: kg-entity
kg_id: coyle-tool-proposal
entity_kind: step
aliases: ["Propose a structured tool action"]
tags: ["kg/step", "topic/ontologies"]
---
# Propose a structured tool action

Model emits tool parameters and a tool-use indicator.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-tool-input|Validate tool input types]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-536acdce9c6b|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = Tool result is suitable as further model context and the task continues. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-661e06229d99|Why Agentic Systems Need Ontologies]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-9ef8ed26d9fd|Why Agentic Systems Need Ontologies]]
