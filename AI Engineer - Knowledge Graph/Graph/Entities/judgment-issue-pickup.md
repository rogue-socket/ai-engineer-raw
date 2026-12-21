---
type: kg-entity
kg_id: judgment-issue-pickup
entity_kind: step
aliases: ["Pick up labeled issue"]
tags: ["kg/step", "topic/software-factories"]
---
# Pick up labeled issue

Find an eligible issue and read its requirements and repository instructions.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-implement|Implement the acceptance criteria]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-d7872f9a19ea|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/event-driven-factory-dispatch|Event-driven factory dispatch]] **triggers** this entity · illustration · condition = A qualifying work item arrives or is found by scheduled polling. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-2c367b5c0747|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-bf471c504e2d|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
