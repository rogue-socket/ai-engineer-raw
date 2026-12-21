---
type: kg-entity
kg_id: rl-reward-signal
entity_kind: artifact
aliases: ["Reinforcement learning reward signal"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Reinforcement learning reward signal

Scalar feedback from the environment used to define the agent's objective.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-4e594be82153|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-24ce529b1bf0|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** this entity · reported · settings = Reward is sign of score change; actions selected ε-greedily with decaying ε. Emulator response updates the four-frame stack, and backpropagation adjusts the estimate for the selected action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d0420acf04fc|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **requires** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-b575e3748e60|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-animal-motivation|Motivational state in animal learning]] **uses** this entity · description · analogy = Reward sets the long-term objective; value provides an immediate selection signal. Motivational effects on response vigor extend beyond the basic fixed-time-step model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-e4c631c2552a|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-b2a11a0cabbc|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reinforcement-signal|Reinforcement signal]] **uses** this entity · definition · scope = They coincide for some algorithms. TD errors also use current and successor estimates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-01d5767c5f03|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-design|Reward signal design]] **modifies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-21df2d54afc6|Sutton and Barto · Frontiers (PDF 481–502)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-hypothesis|Reward hypothesis]] **uses** this entity · definition · scope = Convey the goal through a cumulative scalar signal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-bee31ea1b543|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bioreactor-control|Bioreactor control example]] **uses** this entity · illustration · reward = Rate of useful chemical production · actions = Temperature and stirring setpoints passed to lower-level control · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-7f1c6486bd6b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-golf|Golf club-selection example]] **uses** this entity · illustration · reward = −1 per stroke until the hole · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-3673592a663e|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-notation|Sutton and Barto notation]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-4335f5a24147|Sutton and Barto · Front matter and notation (PDF 1–22)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pick-and-place|Pick-and-place robot example]] **uses** this entity · illustration · reward = +1 per placement success and possible negative per-step movement jerk penalty · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9d6c92b079e1|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **uses** this entity · illustration · can collected = 1 · battery depletion = -3 · wait reward = r_wait · search reward = r_search > r_wait unless depleted · recharge reward = 0 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-e6968e89b0a5|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
