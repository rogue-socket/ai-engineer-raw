---
type: kg-entity
kg_id: agents-cli-evaluate
entity_kind: step
aliases: ["Generate and run evaluations"]
tags: ["kg/step", "topic/evaluation"]
---
# Generate and run evaluations

Evaluate the resulting agent on tests or a supplied dataset.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-deploy|Deploy evaluated agent]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-917889660df3|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-ebf59b04ebfc|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-scaffold|Scaffold requested agent]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-f33fcf155d73|The New Software Lifecycle]]
