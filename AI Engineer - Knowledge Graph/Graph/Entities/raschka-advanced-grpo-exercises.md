---
type: kg-entity
kg_id: raschka-advanced-grpo-exercises
entity_kind: task
aliases: ["Advanced GRPO exercises"]
tags: ["kg/task", "topic/reinforcement-learning"]
---
# Advanced GRPO exercises

Test delimiter rewards and condition the reward on answer correctness.

## Outgoing

- **has value** Confirm valid start/end tag reward; try typo, reversed, or missing delimiter (zero); implement conditional format reward and compare training behavior. · description · exercises = 7.1–7.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-60914b20502f|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **has value** The test cases confirm correct think-tag order→1; typo, reversed order and missing end tag→0. Use reasoning tokenizer with known IDs, encode prompt plus rollout, slice generated suffix, and test reward_format. · description · solution = 7.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-510558451d64|Raschka · Exercise solutions (PDF 339–360)]]
