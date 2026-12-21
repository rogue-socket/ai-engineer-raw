---
type: kg-entity
kg_id: doordash-mixed-curriculum
entity_kind: experiment
aliases: ["DoorDash mixed curriculum"]
tags: ["kg/experiment", "topic/post-training"]
---
# DoorDash mixed curriculum

Self-distillation with the three training datasets interleaved in a single run.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-37ff7997db70|Learning New Skills Without Forgetting]]
- **has value** -4 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/logic-evaluation-theme|Logic benchmark theme]] · condition = After combined training · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-ed25dfbac621|Learning New Skills Without Forgetting]]
- **has value** -6 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-following-evaluation-theme|Instruction-following benchmark theme]] · condition = After combined training · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-6a6d011802a9|Learning New Skills Without Forgetting]]
- **has value** -8 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/math-evaluation-theme|Math benchmark theme]] · condition = After combined training · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-6211289b557d|Learning New Skills Without Forgetting]]
- **has value** 2 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/self-check-rate|Explicit self-check rate]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-5de5587d75f9|Learning New Skills Without Forgetting]]
- **has value** 495 tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/median-reasoning-length|Median reasoning length]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-cd40185e0f67|Learning New Skills Without Forgetting]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/catastrophic-forgetting|Catastrophic forgetting]] · reported · baseline = Sequential self-distillation on the same three skill datasets. · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-3cf5c031ecc7|Learning New Skills Without Forgetting]]
