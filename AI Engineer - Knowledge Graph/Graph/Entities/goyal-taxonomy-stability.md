---
type: kg-entity
kg_id: goyal-taxonomy-stability
entity_kind: step
aliases: ["Assess label stability and traffic"]
tags: ["kg/step", "topic/model-serving"]
---
# Assess label stability and traffic

Check whether labels change and whether training or hosting investment pays off.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-classifier|Use task-trained classifier]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Labels are stable and volume supports a trained classifier. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-436aa67551f4|Stop Paying LLM Prices for Yes-or-No Answers]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-decision-model|Use flexible decision model]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Taxonomy changes frequently. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-4710ab5457bd|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-82da5c30b27f|Stop Paying LLM Prices for Yes-or-No Answers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-outcome-enumeration|Check whether outcomes are enumerable]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Output can be enumerated. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-7b298f69262d|Stop Paying LLM Prices for Yes-or-No Answers]]
