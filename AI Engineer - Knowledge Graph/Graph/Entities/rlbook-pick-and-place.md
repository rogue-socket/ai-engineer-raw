---
type: kg-entity
kg_id: rlbook-pick-and-place
entity_kind: environment
aliases: ["Pick-and-place robot example"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Pick-and-place robot example

An illustrative motor-control problem shaped by successful placement and movement smoothness.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · reward = +1 per placement success and possible negative per-step movement jerk penalty · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9d6c92b079e1|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · illustration · state = Current joint angles and velocities · actions = Joint motor voltages · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-7ce4d8ba56db|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-ecaa298417e1|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
