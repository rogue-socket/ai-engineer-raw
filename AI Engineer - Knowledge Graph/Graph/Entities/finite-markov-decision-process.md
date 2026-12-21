---
type: kg-entity
kg_id: finite-markov-decision-process
entity_kind: concept
aliases: ["Finite Markov decision process"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Finite Markov decision process

Discrete controlled process with finite state, action, and reward sets and Markov transition dynamics.

## Outgoing

- **has constraint** Finite state, action, and reward sets in the textbook’s formulation · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-8bf02e09bd97|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d80ad8fe5959|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Agent, environment, and action correspond to controller, plant, and control signal. The book emphasizes discrete time and can use a common action set A when available actions agree. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-660c93d44406|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-54bad32c3410|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/markov-decision-process|Markov decision process]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-06d20a5c9e08|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **addresses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-714c9697d99b|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **implements** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-eacb4548e5b8|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **applies** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f290599e9aba|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **instance of** this entity · illustration · states = High and low battery charge · agent = High-level can-search decisions · environment detail = Office, sensors and arm with a gripper and onboard collection bin · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-e3b133d614ee|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
