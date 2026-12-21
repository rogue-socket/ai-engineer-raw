---
type: kg-entity
kg_id: goyal-route-decision-model
entity_kind: step
aliases: ["Use flexible decision model"]
tags: ["kg/step", "topic/model-serving"]
---
# Use flexible decision model

Constrain output to named alternatives while allowing taxonomy updates through instructions.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · recommendation · hybrid = Use general generation for companion tasks needing dynamic text. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-0a14e16b8747|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-49ff92ca2cbd|Stop Paying LLM Prices for Yes-or-No Answers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Taxonomy changes frequently. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-4710ab5457bd|Stop Paying LLM Prices for Yes-or-No Answers]]
