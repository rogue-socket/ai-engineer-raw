---
type: kg-entity
kg_id: reasoning-model
entity_kind: model
aliases: ["Reasoning model"]
tags: ["kg/model", "topic/reasoning-models"]
---
# Reasoning model

Model trained or configured to spend inference effort on multi-step problem solving.

## Outgoing

- **has value** A reasoning-enhanced model generates intermediate solution steps before the final answer. The steps may be displayed or enclosed in <think> tags, and improve performance on some multistep tasks. The ability exists on a continuum and often aids agent planning, tool use and error recovery. · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-1cf9b9c9f5f3|Raschka · Understanding reasoning models (PDF 26–42)]]
- **has value** The concluding discussion forecasts ongoing work on RLVR and distillation, adaptive inference compute, process rewards, judging full responses, and deploying reasoning models as components of agents. Combine distillation, subsequent RLVR and inference-time scaling with evaluation at each stage. · reported · scope = Author’s suggested future directions · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-c741d736c9bb|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/chain-of-thought|Chain-of-thought reasoning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-38473f70b019|Raschka · Understanding reasoning models (PDF 26–42)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/distillation|Distillation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-ea0d29ed10b5|Raschka · Understanding reasoning models (PDF 26–42)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-inference-time-scaling|Inference-time compute scaling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-3c5df40630cc|Raschka · Understanding reasoning models (PDF 26–42)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-cae74f2407c5|Raschka · Understanding reasoning models (PDF 26–42)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **supports** this entity · description · scope = Karpathy describes math and code problems as contexts for learning backtracking and checks. · [[AI Engineer - Knowledge Graph/Graph/Sources/karpathy-practitioner-llm-workflow#^a-ae4512ccb954|Andrej Karpathy: 99% Use AI & LLMs Wrong]]
