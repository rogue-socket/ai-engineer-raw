---
type: kg-entity
kg_id: glean-run-golden-eval
entity_kind: step
aliases: ["Run task-specific golden eval"]
tags: ["kg/step", "topic/evaluation"]
---
# Run task-specific golden eval

Test the intelligence change with its dedicated evaluation set.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-soak-internal|Run internal soak]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-acf8827a7559|Stop Paying LLM Prices for Yes-or-No Answers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-874ccd3a0a8d|Stop Paying LLM Prices for Yes-or-No Answers]]
