---
type: kg-entity
kg_id: raschka-math500-baseline
entity_kind: experiment
aliases: ["Qwen3 0.6B MATH-500 baseline comparison"]
tags: ["kg/experiment", "topic/reasoning-models"]
---
# Qwen3 0.6B MATH-500 baseline comparison

Book’s comparison of base and official reasoning variants on the held-out benchmark.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-4739d0ce5be8|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-reasoning|Qwen3 0.6B official reasoning variant]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-7ba76d7a55d9|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **has value** Ten-problem test at max 2048 new tokens: base 30% on CPU/CUDA/MPS, reasoning 90% on CPU/CUDA and 80% MPS. On all 500 (CUDA) the text reports base 15.3%, reasoning 50.8%. The short MPS base run took .4 minutes versus ~7 minutes for reasoning, and full H100 base 13.3 vs reasoning 185.4 minutes. Batched evaluation trades extra memory for shorter time. · reported · table = 3.1 · note = Table 3.1 prints 15.3% for the 500-example base run; later tables use 15.2% for a baseline under their reported settings. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-1ccda230dde3|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/math-500|MATH-500]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-d2dff37ed7fe|Raschka · Evaluating reasoning models (PDF 82–118)]]
