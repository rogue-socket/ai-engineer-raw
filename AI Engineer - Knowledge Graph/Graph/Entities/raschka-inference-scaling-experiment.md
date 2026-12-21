---
type: kg-entity
kg_id: raschka-inference-scaling-experiment
entity_kind: experiment
aliases: ["MATH-500 inference-time scaling comparison"]
tags: ["kg/experiment", "topic/reasoning-models", "topic/inference-time-scaling", "topic/evaluation"]
---
# MATH-500 inference-time scaling comparison

Tests prompting and sampling methods on both Qwen3 0.6B checkpoints with compute and accuracy measurements.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/chain-of-thought-prompting|Chain-of-thought prompting]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-5d77193049fb|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-self-consistency|Self-consistency sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-a775c05582ee|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-top-p-sampling|Top-p (nucleus) sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-ae94c6a7ddb9|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-5c687418bfa3|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-reasoning|Qwen3 0.6B official reasoning variant]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-9cf16e7aa4fe|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **has value** Table 4.1 accuracy %, runtime min on 500 tasks, DGX Spark CUDA. Base greedy (15.2,10.1); reasoning greedy (48.2,182.1); base CoT (40.6,84.5); base T/p=.9 (17.8,30.7); base top-p with self-consistency n=3 (29.6,97.6), n=5 (27.8,116.8), n=10 (31.6,300.4); base top-p+CoT (33.4,129.2); base top-p+CoT+voting n=3 (42.2,211.6), n=5 (48,452.9), n=10 (52,862.6); reasoning top-p+CoT+voting n=3 (55.2,544.4). Parallel sampling can improve latency given multiple GPUs at comparable total compute. · reported · table = 4.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-3aa01b30d1fb|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/math-500|MATH-500]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-ccb809b25ed5|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
