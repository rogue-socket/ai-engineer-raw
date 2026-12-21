---
type: kg-entity
kg_id: alphago-training-pipeline
entity_kind: process
aliases: ["AlphaGo network training pipeline"]
tags: ["kg/process", "topic/rl-case-studies", "topic/post-training"]
---
# AlphaGo network training pipeline

Pretrains supervised move predictors, improves a policy with self-play, and trains a value network on resulting game outcomes.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **uses** this entity · reported · dataflow = Human positions train rollout and supervised policy networks. Policy gradient and self-play improve the policy; game positions and outcomes fit the value network by Monte Carlo evaluation. Supervised accuracy was 57% versus 44.4% cited prior work. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-5178c6699cd1|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
