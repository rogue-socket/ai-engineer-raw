---
type: kg-entity
kg_id: agents-cli-delivery
entity_kind: process
aliases: ["Agents CLI deployment workflow"]
tags: ["kg/process", "topic/software-design"]
---
# Agents CLI deployment workflow

Single workflow taking an agent from a requirements request through evaluation and deployment.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-deploy|Deploy evaluated agent]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-4c430b3cf0d5|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-evaluate|Generate and run evaluations]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-ebf59b04ebfc|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-scaffold|Scaffold requested agent]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-de275e81af7c|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-to-agent-protocol|Agent2Agent protocol]] · illustration · scope = Agent-to-agent handoff. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-22286bbbb64e|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · illustration · scope = Tool connections. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-7c6dd7deda5a|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/google-agents-cli|Google Agents CLI]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-f1042f1975d3|The New Software Lifecycle]]
