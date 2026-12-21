---
type: kg-entity
kg_id: raschka-grpo-no-kl-experiment
entity_kind: experiment
aliases: ["Qwen3 0.6B simplified GRPO training experiment"]
tags: ["kg/experiment", "topic/reasoning-models", "topic/reinforcement-learning", "topic/post-training"]
---
# Qwen3 0.6B simplified GRPO training experiment

Fine-tune the base Qwen3 checkpoint with grouped verifiable math rewards, evaluating against MATH-500.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-2ef24a103cb8|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-reasoning|Qwen3 0.6B official reasoning variant]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-45a2e1d3f82c|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-no-kl-checkpoint|Qwen3 0.6B GRPO no-KL checkpoint]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-c3344275800d|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has value** Table 6.1 accuracy %, mean evaluation tokens: base (15.2,78.85), reasoning (48.2,1369.79), 50-step GRPO 256-token training cap/4 rollouts (43.2,560.22), 512 cap/4 (45.6,579.81), 512 cap/8 (47.4,586.11). Eval uses up to 2048 tokens. Larger training cap and groups can improve quality but cost memory/compute. More steps do not guarantee improvement because updates may destabilize; chapter 7 investigates this. · reported · table = 6.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-33eb318bd98b|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/math-full-minus-math500|MATH training subset excluding MATH-500]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-1eaa2bc57a2a|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
