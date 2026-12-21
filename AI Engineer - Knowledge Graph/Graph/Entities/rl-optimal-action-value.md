---
type: kg-entity
kg_id: rl-optimal-action-value
entity_kind: concept
aliases: ["Optimal action value"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Optimal action value

Maximum achievable return after first taking a specified action and then behaving optimally.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d00f3221f879|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** q_*(s,a) = E[Rₜ₊₁ + γv_*(Sₜ₊₁) ∣ Sₜ=s,Aₜ=a] · definition · equation = 3.17 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-2d48425fa27f|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** q_*(s,a) = max_π q_π(s,a) · definition · equation = 3.16 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-4745708a9686|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] · description · scope = Knowing q* avoids successor search at selection. Exact solving requires suitable representation, dynamics and computation. Approximate planning, DP and sampled learning relax requirements. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-860a7c7f2e47|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-600b1c55bdac|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-golf|Golf club-selection example]] **uses** this entity · illustration · condition = First use the driver, then select the better club for each later stroke · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-8a0c74c8ae53|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-golf|Golf club-selection example]] **uses** this entity · illustration · figure = 3.3 · scope = Each stroke costs one. Putt-only value is 0 in the hole, −1 on the green, −∞ in sand; farther contours count required strokes. First use the driver and then follow optimal play when evaluating q*. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-8dd8f1d2ce24|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
