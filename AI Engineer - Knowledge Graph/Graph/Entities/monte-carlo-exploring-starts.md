---
type: kg-entity
kg_id: monte-carlo-exploring-starts
entity_kind: process
aliases: ["Monte Carlo exploring starts control"]
tags: ["kg/process", "topic/value-estimation"]
---
# Monte Carlo exploring starts control

Generate episodes starting with positively probable state-action pairs and alternate action-value estimation with greedification.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-generate|Generate a complete episode]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-d446f428a1b8|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-greedy|Make the current policy greedy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-7e7281da2629|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-start|Sample a starting state and action]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-d9803593247f|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-update|Update first-visit action values]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-21e6306926ef|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** Initialize π, Q and return lists. Give every starting pair positive probability, generate the episode following π after its start, then in reverse time update each first-visited pair with an average return and make π greedy in Q for its state. · description · listing = Monte Carlo ES · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-3c95477382ac|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** Repeated complete policy evaluation alternates with greedy action-value improvement. A practical implementation interleaves one completed episode with updating visited pairs and re-greedifying the corresponding policy. · description · equation = 5.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-1ebcd0538e6b|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** πₖ₊₁(s) = argmaxₐ qπₖ(s,a); qπₖ(s,πₖ₊₁(s)) = maxₐ qπₖ(s,a) ≥ vπₖ(s) · definition · equation = 5.1 and policy improvement · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-227cad45656b|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-e1650fd1ca82|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · cadence = Evaluate from each completed episode, then improve only on the states visited in the episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0aa14a4ccc71|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · condition = Every state–action pair has a nonzero starting probability, which can be difficult to arrange in real environments. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-2777d71520a7|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-864ef678cc41|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
