---
type: kg-entity
kg_id: glean-test-customer
entity_kind: step
aliases: ["Run customer-facing A/B test"]
tags: ["kg/step", "topic/verification"]
---
# Run customer-facing A/B test

Compare configurations with externally deployed traffic after internal validation.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-3e151604a195|Stop Paying LLM Prices for Yes-or-No Answers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-soak-internal|Run internal soak]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-6ef53660db07|Stop Paying LLM Prices for Yes-or-No Answers]]
