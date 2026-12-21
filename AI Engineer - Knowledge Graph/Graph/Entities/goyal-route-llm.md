---
type: kg-entity
kg_id: goyal-route-llm
entity_kind: step
aliases: ["Use general generation"]
tags: ["kg/step", "topic/model-serving"]
---
# Use general generation

Route open-ended text production to a general model.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/general-generative-llm|General-purpose generative LLM]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-6d1bb556644f|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-1eff9364d2ee|Stop Paying LLM Prices for Yes-or-No Answers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-outcome-enumeration|Check whether outcomes are enumerable]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Output cannot be enumerated. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-f67fba4fc893|Stop Paying LLM Prices for Yes-or-No Answers]]
