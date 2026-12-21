---
type: kg-entity
kg_id: supervised-fine-tuning
entity_kind: method
aliases: ["Supervised fine-tuning", "SFT"]
tags: ["kg/method", "topic/post-training"]
---
# Supervised fine-tuning

Update model weights using target outputs from supervised demonstrations.

## Outgoing

- **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/pretraining|Pretraining]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/karpathy-practitioner-llm-workflow#^a-2abe53312758|Andrej Karpathy: 99% Use AI & LLMs Wrong]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-tuned-checkpoint|Instruction-tuned checkpoint]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-3920a12994d8|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reference-token-likelihood|Reference-token likelihood]] · definition · sequence source = Teacher or existing demonstrations · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-046781afdc59|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/distillation|Distillation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-f3b9baa36099|Raschka · Understanding reasoning models (PDF 26–42)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/han-qwen3-math-run|Han’s Qwen3 mathematics run]] **applies** this entity · reported · role = Prime response formatting before RL. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-cc0f4287f926|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-33d0a39415fb|Raschka · Understanding reasoning models (PDF 26–42)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-hard-distillation|Hard distillation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-3c339af0f1d2|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-training-example|Synthetic training example]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-rl-environments-scale-2025#^a-e4f2c8b4de85|RL Environments at Scale]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-supervised-warmup|Tic-tac-toe supervised warm-up]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-81dcd6b45e89|Let LLMs Wander]]
