---
type: kg-entity
kg_id: glean-soak-internal
entity_kind: step
aliases: ["Run internal soak"]
tags: ["kg/step", "topic/model-serving"]
---
# Run internal soak

Release to the internal environment and collect active feedback.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-test-customer|Run customer-facing A/B test]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-6ef53660db07|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-58c37ebcb7bc|Stop Paying LLM Prices for Yes-or-No Answers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-run-golden-eval|Run task-specific golden eval]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-acf8827a7559|Stop Paying LLM Prices for Yes-or-No Answers]]
