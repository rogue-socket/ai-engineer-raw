---
type: kg-entity
kg_id: lifecycle-model-post-training
entity_kind: process
aliases: ["Model post-training"]
tags: ["kg/process", "topic/post-training"]
---
# Model post-training

Adaptation applied to a pretrained model for additional behaviors or capabilities.

## Outgoing

- **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/pretraining|Pretraining]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-a2452b1d655a|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-preference-tuning|Preference tuning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-18339474ef67|Raschka · Understanding reasoning models (PDF 26–42)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-33d0a39415fb|Raschka · Understanding reasoning models (PDF 26–42)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/environment-package|Reusable environment package]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-5ae03ae96a95|Modern Post-Training]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-training-pipeline|LLM training pipeline]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-cf368a75d5d5|Raschka · Understanding reasoning models (PDF 26–42)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/mid-training|Mid-training]] **supports** this entity · description · role = Intermediate stage distinct from later preference or reinforcement learning. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-2bfd291cd337|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/preference-optimization|Preference optimization]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-7212977fce2e|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-intellect-lab|Prime Intellect Lab]] **exposes** this entity · description · scope = Hosted workflow shown at workshop date. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-5f4e5fb93c74|Modern Post-Training]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **supports** this entity · description · also used for = Evaluation · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-cd67932717dd|Let LLMs Wander]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] **supports** this entity · description · role = Training reward or evaluation measure depending on use · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-3ab691523124|RL Environments Explained]]
