---
type: kg-entity
kg_id: qwen3-0-6b-base
entity_kind: model
aliases: ["Qwen3 0.6B base"]
tags: ["kg/model", "topic/reasoning-models"]
---
# Qwen3 0.6B base

Pretrained Qwen3 checkpoint with approximately 0.6 billion parameters used as Raschka’s baseline.

## Outgoing

- **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-distillation-student|Distillation student]] · description · scope = Raschka distillation experiment · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-5d9fbe89cdd1|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has value** For reproducibility of the walkthrough, load the base checkpoint with CPU selected and compile disabled, then sample a response to the same math prompt with top-p and temperature. The sanity-check output 58 is incorrect versus 83; it confirms execution rather than performance. · description · listings = 6.1–6.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-93ea39e28633|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has value** The book contrasts a small local checkpoint with the cost of full pretraining, citing DeepSeek V3’s reported 2,048 H800s, about 11 weeks and estimated $5.5 million. Chapters 2–5 are feasible on CPU, while later experiments benefit from an accelerator. The author discusses cloud GPU options and discloses past involvement in Lightning AI. · description · scope = Textbook hardware guidance and reported estimate · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-4f3b9a1c7289|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has value** The pretrained base checkpoint has approximately 600 million weights and is chosen for small consumer-device footprint, open weights, and an official reasoning counterpart for comparison. The book uses a pure local PyTorch implementation focused on readability. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-0d476abdd7e5|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/decoder-only-transformer|Decoder-only transformer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-c56d1e5c1b5b|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-no-kl-experiment|Qwen3 0.6B simplified GRPO training experiment]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-2ef24a103cb8|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-inference-scaling-experiment|MATH-500 inference-time scaling comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-5c687418bfa3|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-load-model-and-tokenizer|load_model_and_tokenizer]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-d352c4da450c|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math500-baseline|Qwen3 0.6B MATH-500 baseline comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-4739d0ce5be8|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **compares** this entity · description · size = 0.6B · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-4cb73165a5c4|Raschka · Using larger LLMs (PDF 383–389)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-93834bdcbe2f|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-refinement-experiment|MATH-500 self-refinement comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-0ef2a19d2271|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
