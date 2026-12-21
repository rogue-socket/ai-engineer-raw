---
type: kg-entity
kg_id: generalized-policy-iteration
entity_kind: process
aliases: ["Generalized policy iteration"]
tags: ["kg/process", "topic/rl-planning"]
---
# Generalized policy iteration

Let policy evaluation and policy improvement interact, regardless of how finely they are interleaved.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-35aa8fdc0f48|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · description · scope = Evaluation moves V toward vπ and improvement moves π toward greedy(V). Updating one can invalidate the other, but their joint fixed point is optimal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-7c1841d23683|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement|Policy improvement]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-8957c73348a9|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-e1650fd1ca82|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **implements** this entity · description · cadence = Evaluate from each completed episode, then improve only on the states visited in the episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0aa14a4ccc71|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] **uses** this entity · description · common structure = Incremental updates to value functions support improvements to behavior both from modeled and from actual experience. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-e292abb65236|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d73cfa7ad6e6|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
