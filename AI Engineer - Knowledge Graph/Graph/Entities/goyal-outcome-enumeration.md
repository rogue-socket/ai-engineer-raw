---
type: kg-entity
kg_id: goyal-outcome-enumeration
entity_kind: step
aliases: ["Check whether outcomes are enumerable"]
tags: ["kg/step", "topic/model-serving"]
---
# Check whether outcomes are enumerable

Determine if the task can be reduced to named alternatives.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-llm|Use general generation]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Output cannot be enumerated. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-f67fba4fc893|Stop Paying LLM Prices for Yes-or-No Answers]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Output can be enumerated. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-7b298f69262d|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-906e83788ef1|Stop Paying LLM Prices for Yes-or-No Answers]]
