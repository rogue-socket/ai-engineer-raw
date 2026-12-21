---
type: kg-entity
kg_id: rl-action-value
entity_kind: concept
aliases: ["Action value function"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Action value function

Expected return after choosing an action in a state, then following the specified policy.

## Outgoing

- **has value** q_π(s,a) = E_π[Gₜ ∣ Sₜ=s,Aₜ=a] · definition · equation = 3.13 · condition = Take the specified action first and then follow π. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-2be74bcbe9bd|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-705850a43633|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-b7e2fd01db55|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-action-exercises|State and action value backup exercises]] **addresses** this entity · illustration · task = Express q_π as the expected next reward plus discounted successor value, then expand with transition probabilities. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-58a09b57a334|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-notation|Sutton and Barto notation]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-861388e7312f|Sutton and Barto · Front matter and notation (PDF 1–22)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **uses** this entity · reported · metric = Estimated probability of winning the game for each legal bet. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-01c9075c56cb|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
