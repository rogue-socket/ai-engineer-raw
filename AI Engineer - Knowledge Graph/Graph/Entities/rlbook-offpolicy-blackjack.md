---
type: kg-entity
kg_id: rlbook-offpolicy-blackjack
entity_kind: experiment
aliases: ["Off-policy blackjack state experiment"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/evaluation"]
---
# Off-policy blackjack state experiment

Estimates a single blackjack state from episodes generated using uniform hit/stick choices.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-65957b9150bb|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-6d12697d4cd5|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-1d3882dc5546|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-58d6ac1040d4|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] · observation · state = Dealer shows two, player sum is 13, usable ace · behavior = Uniform hit or stick · target = Stick only on 20 or 21 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-71ae901e61a7|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** -0.27726 · observation · metric = Approximate state value under target policy · method = Reference simulation with 100 million target-policy episodes · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0ad0d8dbf24a|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** For player 13 with usable ace versus dealer 2, the target policy sticks at 20 or 21 and has estimated value −0.27726. The behavior samples hit and stick with equal probability. Both methods learned from 10,000 episodes across 100 runs. Weighted sampling had lower early mean squared error. · illustration · example = 5.4 · figure = 5.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f8ed39e169fa|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-75c8c8a76617|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
