---
type: kg-entity
kg_id: coyle-execute-tool
entity_kind: step
aliases: ["Execute allowed external action"]
tags: ["kg/step", "topic/ontologies"]
---
# Execute allowed external action

Harness calls the tool within the permitted side-effect boundary.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/guarded-external-effect|Guarded external effect]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-295896770f5e|Why Agentic Systems Need Ontologies]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-b4920ec63f6a|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-domain-state|Validate domain state and proposed effect]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = Applicable constraints pass and authorize the effect. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-a8204dc99060|Why Agentic Systems Need Ontologies]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-5f9d1638b586|Why Agentic Systems Need Ontologies]]
