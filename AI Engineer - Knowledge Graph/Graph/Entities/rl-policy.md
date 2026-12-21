---
type: kg-entity
kg_id: rl-policy
entity_kind: concept
aliases: ["Reinforcement learning policy"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Reinforcement learning policy

Rule giving action choice or its conditional probability for a state.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-360cc482f9d5|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/contextual-bandit|Contextual bandit]] **uses** this entity · definition · scope = The situation can affect the best action, but action affects the immediate reward only. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-0927246d756b|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] **uses** this entity · definition · mechanism = Softmax of preferences, not regression to each arm's reward mean. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-0fc767e0295e|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-rollout|LLM rollout]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-84c0dae3f843|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-705850a43633|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-1d296ac85452|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-evolutionary-policy-search|Evolutionary search over policies]] **optimizes** this entity · description · feedback = Aggregate reward per policy over extended interactions · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-57fbe838f8f3|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gaussian-policy|Gaussian continuous-action policy]] **implements** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-4d1478a77753|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **optimizes** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-e1ea106b3713|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-softmax-policy-parameterization|Softmax action-preference policy]] **implements** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-92da13d249dc|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-33a898d941bb|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-learning-agent|Reinforcement learning decision-making agent]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-68a90fb0f43d|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-notation|Sutton and Barto notation]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-7437d0820874|Sutton and Barto · Front matter and notation (PDF 1–22)]]
