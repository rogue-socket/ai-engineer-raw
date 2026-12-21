---
type: kg-entity
kg_id: rlbook-blackjack
entity_kind: artifact
aliases: ["Sutton and Barto blackjack examples"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Sutton and Barto blackjack examples

Episodic prediction, exploring starts and off-policy comparisons defined from card game outcomes.

## Outgoing

- **has value** Figure 5.2 plots the learned optimal policy and values with and without a usable ace. The no-usable-ace boundary depends strongly on the dealer card, whereas the usable-ace boundary is near 18 or 19. The values are derived from the action values estimated by Monte Carlo ES. · illustration · figure = 5.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a5e94786df36|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** The evaluated policy sticks at player sums 20 and 21 and hits at lower sums. Figure 5.1 separates states with and without a usable ace, with axes for player sum 12–21 and dealer card ace–10, at 10,000 and 500,000 episodes. · illustration · example = 5.1 · figure = 5.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-590e97b655e8|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** The model counts 200 nonterminal states, using ten player totals from 12 through 21, ten dealer-card values, and two usable-ace possibilities. · illustration · example = 5.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-251b6502d54e|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-9d3807956e06|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-864ef678cc41|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] **observed in** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f6ce2cf901f6|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
