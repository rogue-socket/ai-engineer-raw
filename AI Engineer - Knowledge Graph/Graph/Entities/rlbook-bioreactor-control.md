---
type: kg-entity
kg_id: rlbook-bioreactor-control
entity_kind: environment
aliases: ["Bioreactor control example"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Bioreactor control example

An illustrative formulation with target temperature and stirring rate, sensor and symbolic inputs, and a production-rate reward.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · reward = Rate of useful chemical production · actions = Temperature and stirring setpoints passed to lower-level control · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-7f1c6486bd6b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · illustration · state = Sensor readings plus symbolic ingredient and target-chemical inputs · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-750e179bed70|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-704bf8a07257|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
