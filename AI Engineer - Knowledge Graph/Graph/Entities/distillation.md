---
type: kg-entity
kg_id: distillation
entity_kind: method
aliases: ["Distillation"]
tags: ["kg/method", "topic/post-training"]
---
# Distillation

Transfer behavior from a reference model or reference outputs to another model.

## Outgoing

- **has value** Hard distillation uses sampled teacher tokens as targets. Soft distillation matches full teacher token probabilities (often using KL); a combined loss may use both. Hard distillation is practical when full teacher distributions are inaccessible or tokenizers differ. The teacher typically exceeds student model capabilities and transfers behavior through examples. · description · figure = 8.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-61c3f4ba9ca0|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-training-pairs|Pinterest synthetic journey supervision]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-f0f00b3f3120|From Activity to Intent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-f3b9baa36099|Raschka · Understanding reasoning models (PDF 26–42)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/knowledge-distillation-paper|Distilling the Knowledge in a Neural Network]] **proposes** this entity · reported · citation = https://arxiv.org/abs/1503.02531 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appa#^a-dc325a218fae|Raschka · References and further reading (PDF 330–338)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-hard-distillation|Hard distillation]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-e28bb46ac892|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-soft-distillation|Soft distillation]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-d9064619236c|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-distillation|On-policy distillation]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-c132c8a9e06c|Modern Post-Training]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-ea0d29ed10b5|Raschka · Understanding reasoning models (PDF 26–42)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-training-example|Synthetic training example]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-rl-environments-scale-2025#^a-a3880504f124|RL Environments at Scale]]
