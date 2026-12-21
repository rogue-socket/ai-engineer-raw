---
type: concept
status: active
tags: ["kg/topic", "topic/post-training", "topic/model-serving", "topic/reinforcement-learning"]
---
# Model Training Routing and Inference

## Core idea

Choose models and serving methods against the actual task, cost, latency, and quality requirements.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal's model selection procedure]] separates open-ended generation from enumerated decisions and incorporates label stability.
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-trtllm-cost-measurement|Spotify's serving cost comparison]] scopes results to beam and scoring workloads on Qwen3 1.7B.
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] links per-request marginal value to region, hardware, and host decisions. The [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|agentic optimization loop]] tracks proposed system changes through experiments and human approval.

## Implications and trade-offs

Bounded decisions may suit classifiers or decision models; distillation and reinforcement learning have different forgetting risks; serving systems allocate scarce compute by expected value. Evaluate alternatives on representative workloads.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]

## Sources by category

### Books

- [[AI Engineer - Knowledge Graph/Graph/Books/Sutton and Barto — Reinforcement Learning|Sutton and Barto · Reinforcement Learning: An Introduction]]

### AI Engineering

- [[AI Engineer - Structured/From Activity to Intent — Pinterest Engineering|From Activity to Intent — Pinterest Engineering]]
- [[AI Engineer - Structured/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg]]
- [[AI Engineer - Structured/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash]]
- [[AI Engineer - Structured/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering]]
- [[AI Engineer - Structured/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean]]
- [[AI Engineer - Structured/Intelligent Delivery — Zhaojun Zhang et al., Meta|Intelligent Delivery — Zhaojun Zhang et al., Meta]]
- [[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor]] reports the effect of reinforcement learning on APEX-Agents corporate-law tasks.
- [[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset]] demonstrates supervised warm-up followed by two reinforcement learning rounds in a verifiable game.
- [[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|RL Environments at Scale — Will Brown, Prime Intellect]] shows how to reuse an environment for evaluation, synthetic data generation, and reinforcement learning.
- [[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe]] reports accuracy, cost, and latency for a GRPO-trained model on email question answering.
- [[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect]] explains asynchronous rollouts, token fidelity, and configurable learning signals in PrimeRL.
- [[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth]] explains group-relative advantage in GRPO and the accuracy and memory trade-offs of selective quantization.
- [[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA]] compares reflective prompt optimization with GRPO while holding model weights fixed for the prompt edits.
