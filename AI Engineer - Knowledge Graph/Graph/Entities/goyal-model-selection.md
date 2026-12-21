---
type: kg-entity
kg_id: goyal-model-selection
entity_kind: process
aliases: ["Goyal bounded-task model selection procedure"]
tags: ["kg/process", "topic/model-serving"]
---
# Goyal bounded-task model selection procedure

Choose an open-ended language model, fine-tuned classifier or decision model according to output form, taxonomy and volume.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · recommendation · tested approaches = ['general LLM', 'base open model', 'self-hosted fine-tuned open model', 'Jev'] · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-59ebb6ee3aaf|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-outcome-enumeration|Check whether outcomes are enumerable]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-906e83788ef1|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-classifier|Use task-trained classifier]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-41c99a0ae4dc|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-decision-model|Use flexible decision model]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-49ff92ca2cbd|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-llm|Use general generation]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-1eff9364d2ee|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-82da5c30b27f|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-decisions-talk|Stop Paying LLM Prices for Yes-or-No Answers]] **proposes** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-dda073e303a3|Stop Paying LLM Prices for Yes-or-No Answers]]
