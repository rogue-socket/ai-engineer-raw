---
type: kg-entity
kg_id: on-policy-self-distillation
entity_kind: method
aliases: ["On-policy self-distillation"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/post-training"]
---
# On-policy self-distillation

Distillation where a student generates outputs and a demonstration-conditioned copy provides token-level supervision.

## Outgoing

- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-distillation|On-policy distillation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-c4718a48d39d|Learning New Skills Without Forgetting]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/demonstration-conditioned-teacher|Demonstration-conditioned teacher]] · description · signal = Token-level KL objective; student samples its own answer. · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-0f82773eb245|Learning New Skills Without Forgetting]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **applies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-37ff7997db70|Learning New Skills Without Forgetting]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-a8e7b9118fa2|Learning New Skills Without Forgetting]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **applies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-956e95e6669d|Learning New Skills Without Forgetting]]
