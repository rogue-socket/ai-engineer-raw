---
type: kg-entity
kg_id: skill-body-load
entity_kind: step
aliases: ["Load matched skill instructions"]
tags: ["kg/step", "topic/agent-skills"]
---
# Load matched skill instructions

Read a skill's full instructions after matching the task.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-reference-load|Retrieve supporting references]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · condition = The execution needs supporting material. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-f49a0267ece6|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-3136768d51f3|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/skill-metadata-load|Expose listed skill metadata]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · condition = A task matches the skill. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-7734bf0f5e40|The New Software Lifecycle]]
