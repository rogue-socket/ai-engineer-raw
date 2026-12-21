---
type: kg-entity
kg_id: rlbook-recycling-robot
entity_kind: artifact
aliases: ["Sutton and Barto recycling robot"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Sutton and Barto recycling robot

Finite MDP example with an energy-level state, search/wait/recharge choices and different costs.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f290599e9aba|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-rescue|Battery depletion and rescue]] · illustration · condition = Search while low depletes the battery with probability 1−β. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-68131ec5f38b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-213b63cc3bc2|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** v*(h)=max{r_s+γ[αv*(h)+(1−α)v*(l)], r_w+γv*(h)}; v*(l)=max{βr_s−3(1−β)+γ[(1−β)v*(h)+βv*(l)], r_w+γv*(l), γv*(h)} · definition · example = 3.9 · scope = Unique joint solution for 0≤γ<1 and probabilities α,β in [0,1]. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-7b1dc9a1a9f1|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · illustration · states = High and low battery charge · agent = High-level can-search decisions · environment detail = Office, sensors and arm with a gripper and onboard collection bin · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-e3b133d614ee|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · can collected = 1 · battery depletion = -3 · wait reward = r_wait · search reward = r_search > r_wait unless depleted · recharge reward = 0 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-e6968e89b0a5|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-1c63b844305b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
