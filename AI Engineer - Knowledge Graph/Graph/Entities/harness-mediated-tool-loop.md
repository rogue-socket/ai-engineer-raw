---
type: kg-entity
kg_id: harness-mediated-tool-loop
entity_kind: process
aliases: ["Harness-mediated tool use"]
tags: ["kg/process", "topic/agent-harnesses"]
---
# Harness-mediated tool use

Model proposes an external tool call and the client checks, executes, and evaluates it before continuing.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-9790433b7752|Why Agentic Systems Need Ontologies]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-escalate-tool-result|Escalate unsafe or uncertain tool use]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-09ebbff4aa07|Why Agentic Systems Need Ontologies]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-execute-tool|Execute allowed external action]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-5f9d1638b586|Why Agentic Systems Need Ontologies]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-tool-proposal|Propose a structured tool action]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-9ef8ed26d9fd|Why Agentic Systems Need Ontologies]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-domain-state|Validate domain state and proposed effect]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-75359f15f827|Why Agentic Systems Need Ontologies]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-tool-input|Validate tool input types]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-5203eda7e4a0|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-902a2944783d|Why Agentic Systems Need Ontologies]]
