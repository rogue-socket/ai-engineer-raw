---
type: kg-entity
kg_id: coyle-check-tool-result
entity_kind: step
aliases: ["Check tool result"]
tags: ["kg/step", "topic/ontologies"]
---
# Check tool result

Judge whether the result is reasonable and suitable as subsequent model context.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-escalate-tool-result|Escalate unsafe or uncertain tool use]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = The result is unreasonable or needs a human decision. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-61c4ebcee301|Why Agentic Systems Need Ontologies]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-4b1cab4410f1|Why Agentic Systems Need Ontologies]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-tool-proposal|Propose a structured tool action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = Tool result is suitable as further model context and the task continues. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-661e06229d99|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-execute-tool|Execute allowed external action]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-b4920ec63f6a|Why Agentic Systems Need Ontologies]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-9790433b7752|Why Agentic Systems Need Ontologies]]
