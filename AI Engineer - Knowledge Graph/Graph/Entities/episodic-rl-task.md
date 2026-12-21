---
type: kg-entity
kg_id: episodic-rl-task
entity_kind: task
aliases: ["Episodic task"]
tags: ["kg/task", "topic/reinforcement-learning"]
---
# Episodic task

Interaction divides into episodes with a terminal state and an appropriate reset.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-absorbing-terminal-state|Absorbing terminal state]] · illustration · example = Three +1 rewards then a zero-reward self-loop give the same finite or infinite total. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-3247bb4537ce|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-e1e0538ba6d9|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **requires** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-953051ac8269|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gambler-mdp|Gambler's problem]] **instance of** this entity · illustration · terminal capital = 0 or 100 · actions = Whole-dollar stakes from 0 to min(s, 100−s) · discounting = Undiscounted · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-dfaa699243f8|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pole-balancing|Pole-balancing example]] **instance of** this entity · illustration · condition = Each balance attempt forms an episode and each nonfailure step can receive +1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-11668af2e6ba|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-racetrack|Racetrack task]] **instance of** this entity · illustration · rules = Velocity and position are discrete; a segment crossing the finish terminates the episode and other boundary crossings reset to the start. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-68520862db6a|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
