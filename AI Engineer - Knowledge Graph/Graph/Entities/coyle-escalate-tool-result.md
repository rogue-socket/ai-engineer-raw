---
type: kg-entity
kg_id: coyle-escalate-tool-result
entity_kind: step
aliases: ["Escalate unsafe or uncertain tool use"]
tags: ["kg/step", "topic/ontologies"]
---
# Escalate unsafe or uncertain tool use

Route blocked or uncertain decisions for human involvement.

## Outgoing

- **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/review-escalation|Review escalation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-04b70334ad95|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = The result is unreasonable or needs a human decision. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-61c4ebcee301|Why Agentic Systems Need Ontologies]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-09ebbff4aa07|Why Agentic Systems Need Ontologies]]
