---
type: kg-entity
kg_id: glean-rollout-workflow
entity_kind: process
aliases: ["Glean multi-phase model rollout"]
tags: ["kg/process", "topic/model-serving"]
---
# Glean multi-phase model rollout

Use a golden evaluation, internal usage and feedback, and customer-facing A/B before broad deployment.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-run-golden-eval|Run task-specific golden eval]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-874ccd3a0a8d|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-soak-internal|Run internal soak]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-58c37ebcb7bc|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-test-customer|Run customer-facing A/B test]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-3e151604a195|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 1500 people · reported · metric = approximate internal instance size · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-1e63965f65c6|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 2 weeks · reported · metric = approximate soak duration · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-8347e600590f|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-assistant|Glean Assistant]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-d7edfd4deaff|Stop Paying LLM Prices for Yes-or-No Answers]]
