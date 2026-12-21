---
type: kg-entity
kg_id: rl-recycling-robot-dynamics
entity_kind: artifact
aliases: ["Recycling robot transition table"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Recycling robot transition table

Transition probabilities and conditional expected rewards for two battery states and state-dependent actions.

## Outgoing

- **has constraint** High: search, wait. Low: search, wait, recharge. · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-31283a45c692|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** -3 · illustration · quantity = Expected reward given transition · state = low · action = search · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-12f0a397032c|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 0 · illustration · quantity = Expected reward given transition · state = low · action = recharge · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-5035229e1f7b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 0 · illustration · quantity = Transition probability · state = high · action = wait · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-c0e61c91395a|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 0 · illustration · quantity = Transition probability · state = low · action = recharge · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-0316eec2b6cf|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 0 · illustration · quantity = Transition probability · state = low · action = wait · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-1f9f18cd1ab0|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 1 · illustration · quantity = Transition probability · state = high · action = wait · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-8d4120c7b438|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 1 · illustration · quantity = Transition probability · state = low · action = recharge · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-59c594c4e355|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 1 · illustration · quantity = Transition probability · state = low · action = wait · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-56d2f8b2b915|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 1−α · illustration · quantity = Transition probability · state = high · action = search · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-856ce6c3dc90|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** 1−β · illustration · quantity = Transition probability · state = low · action = search · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-94fd9789b48c|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** r_search · illustration · quantity = Expected reward given transition · state = high · action = search · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-e4b9f1db4bc5|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** r_search · illustration · quantity = Expected reward given transition · state = high · action = search · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-bd444f2fd99f|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** r_search · illustration · quantity = Expected reward given transition · state = low · action = search · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d4568d199b11|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** r_wait · illustration · quantity = Expected reward given transition · state = high · action = wait · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-37225a563841|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** r_wait · illustration · quantity = Expected reward given transition · state = low · action = wait · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-28bc19b03948|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** α · illustration · quantity = Transition probability · state = high · action = search · next state = high · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-6589aad2df4c|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** β · illustration · quantity = Transition probability · state = low · action = search · next state = low · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-2ce1cc7d0272|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9d7e9ed855ab|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mdp-transition-graph|MDP transition graph]] · illustration · graph = A state points to each available action. For any state and action, outgoing arrows to possible next states carry probability and conditional expected reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-7f042f85cdf7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **has part** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-213b63cc3bc2|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
