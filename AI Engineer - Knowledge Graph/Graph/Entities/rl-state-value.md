---
type: kg-entity
kg_id: rl-state-value
entity_kind: concept
aliases: ["State value function"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# State value function

Expected return from a state for a specified policy.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-368c012fb2fe|Sutton and Barto · Introduction (PDF 23–44)]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f01225740d82|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Average sampled returns for vπ or qπ. A large state set calls for approximation with fewer parameters; the discounted value uniquely solves the Bellman expectation equation. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d091ca87cc7c|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** v_π(s) = E_π[Gₜ ∣ Sₜ=s] · definition · equation = 3.12 · condition = The continuation policy is π; terminal state value is zero. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-1a4a166e9c98|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-33a898d941bb|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-16d3c06fe3c4|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tabular-representation|Tabular value representation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-62c22b0360cb|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-action-exercises|State and action value backup exercises]] **addresses** this entity · illustration · task = Express v_π as an expectation of q_π over π and then as an explicit sum. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f432943c1bb7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-notation|Sutton and Barto notation]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-7f1d2207cb7d|Sutton and Barto · Front matter and notation (PDF 1–22)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **evaluates** this entity · observation · state = Dealer shows two, player sum is 13, usable ace · behavior = Uniform hit or stick · target = Stick only on 20 or 21 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-71ae901e61a7|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-5792bfef289a|Sutton and Barto · Introduction (PDF 23–44)]]
