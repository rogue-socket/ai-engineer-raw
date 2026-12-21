---
type: kg-entity
kg_id: goyal-route-classifier
entity_kind: step
aliases: ["Use task-trained classifier"]
tags: ["kg/step", "topic/model-serving"]
---
# Use task-trained classifier

Use an existing or custom classifier for stable labels and enough traffic.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fine-tuned-bounded-classifier|Fine-tuned bounded classifier]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-8a12bd51826c|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-41c99a0ae4dc|Stop Paying LLM Prices for Yes-or-No Answers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Labels are stable and volume supports a trained classifier. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-436aa67551f4|Stop Paying LLM Prices for Yes-or-No Answers]]
