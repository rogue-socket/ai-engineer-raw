---
type: kg-entity
kg_id: reinforcement-learning
entity_kind: method
aliases: ["Reinforcement learning"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Reinforcement learning

Improve a policy from rewards assigned to its interactions or outputs.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-approximate-optimality|Approximate optimality]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-1dff4d8ed0c6|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/catastrophic-forgetting|Catastrophic forgetting]] · hypothesis · scope = Authors motivate on-policy training with smaller changes to the output distribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-43ec11ab8f11|Learning New Skills Without Forgetting]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-b575e3748e60|Sutton and Barto · Introduction (PDF 23–44)]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026#^a-625e49ed001e|Learning New Skills Without Forgetting]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] · description · scope = Karpathy describes math and code problems as contexts for learning backtracking and checks. · [[AI Engineer - Knowledge Graph/Graph/Sources/karpathy-practitioner-llm-workflow#^a-ae4512ccb954|Andrej Karpathy: 99% Use AI & LLMs Wrong]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-hierarchical-actions|Hierarchical reinforcement learning actions]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-d2dd5ae61bb8|Sutton and Barto · Introduction (PDF 23–44)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/markov-decision-process|Markov decision process]] · description · scope = The book uses the optimal control of incompletely known MDPs to formalize the problem. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-77ccc62a71ee|Sutton and Barto · Introduction (PDF 23–44)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-derived-advantage|Reward-derived advantage]] · definition · sequence source = Current or recent policy · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-81262cddfaf1|Modern Post-Training]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-evolutionary-policy-search|Evolutionary search over policies]] · description · scope = Can solve some reinforcement learning problems by evaluating static candidate policies; the book focuses on learning from interaction. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-53be0858fb1d|Sutton and Barto · Introduction (PDF 23–44)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · definition · exploitation = Choose actions estimated to pay well. · exploration = Try actions to learn whether they pay better. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-605d775b09d3|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-2d2996f187c7|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-rlhf|Reinforcement learning from human feedback]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-fc6ba8ed511e|Raschka · Understanding reasoning models (PDF 26–42)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-neuroeconomic-modeling|Neuroeconomic modeling]] **uses** this entity · description · scope = Quantitative mechanisms of choice. The text notes a distinction between hedonic liking and motivational wanting and related multiple value signals. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-b94b0ff34f38|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/ppo|Proximal Policy Optimization]] **subtype of** this entity · definition · mechanism = Clip the objective using a likelihood ratio against the rollout policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-6c5aa8c976d1|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-cae74f2407c5|Raschka · Understanding reasoning models (PDF 26–42)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **subtype of** this entity · definition · signal = Multiply the log-probability gradient of a sampled action by the return. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-848ec448b2d5|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-based|Model-based reinforcement learning]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-34857f2c1ff5|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-free|Model-free reinforcement learning]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-9993546f0470|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-verifiable-rewards|Reinforcement learning with verifiable rewards]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-65cd50f373f5|Raschka · Understanding reasoning models (PDF 26–42)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-bccb45731fa1|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-a872b122034a|Sutton and Barto · Front matter and notation (PDF 1–22)]]
