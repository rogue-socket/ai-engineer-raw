---
type: kg-entity
kg_id: rl-transition-model
entity_kind: artifact
aliases: ["Transition and reward dynamics"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Transition and reward dynamics

Joint distribution of next state and immediate reward conditioned on current state and action.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-markov-property|Markov property for control]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-fff79ed5adda|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** p(s′ ∣ s,a) = Σ_r p(s′,r ∣ s,a) · definition · equation = 3.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-fa0e2a59f21b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** p(s′, r ∣ s, a) · definition · meaning = Joint probability of next state and reward conditional on current state and action · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-b9141f016b7b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** p(s′,r given s,a) = Pr(S(t+1)=s′ and R(t+1)=r given S(t)=s and A(t)=a) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-5fcc1ac21231|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** p(s′,r ∣ s,a) = Pr{Sₜ=s′, Rₜ=r ∣ Sₜ₋₁=s, Aₜ₋₁=a} · definition · equation = 3.2 · scope = Current-model convention labels reward from Aₜ as Rₜ₊₁. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-fcb1a1f14a0a|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** r(s,a) = E[Rₜ ∣ Sₜ₋₁=s, Aₜ₋₁=a] = Σ_r r Σ_s′ p(s′,r ∣ s,a) · definition · equation = 3.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9c445ac1fa04|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** r(s,a,s′) = E[Rₜ ∣ Sₜ₋₁=s, Aₜ₋₁=a, Sₜ=s′] = Σ_r r p(s′,r ∣ s,a) / p(s′ ∣ s,a) · definition · equation = 3.6 · domain = Next state with positive probability under the state–action pair · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-09e19420e1eb|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Σ_s′ Σ_r p(s′,r ∣ s,a) = 1 · definition · equation = 3.3 · domain = Every state s and each available action a · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9b99603c013e|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **requires** this entity · definition · scope = Exact DP for a known finite MDP. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-eb8ce7e5e961|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] **has part** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d80ad8fe5959|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] **uses** this entity · description · priority = Spend planning effort on predecessors with promising value changes instead of uniformly picking already observed pairs. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-1306988ce96a|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-2dc107ea3522|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **implements** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9d7e9ed855ab|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-edition-prefaces|Prefaces to the reinforcement learning textbook]] **uses** this entity · description · change = The second edition replaces separate expected reward and transition notation with p(s′,r ∣ s,a), preserving the distribution of outcomes rather than just their mean. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-fe8eb6f8e83a|Sutton and Barto · Front matter and notation (PDF 1–22)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-notation|Sutton and Barto notation]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-563f3659dbf7|Sutton and Barto · Front matter and notation (PDF 1–22)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-windy-gridworld|Windy gridworld]] **contains** this entity · illustration · model = Column-specific upward displacement modifies the selected move. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-a10fef30d594|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
