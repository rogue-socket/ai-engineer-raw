---
type: kg-entity
kg_id: rl-mean-square-td-error
entity_kind: metric
aliases: ["Mean square TD error"]
tags: ["kg/metric", "topic/reinforcement-learning"]
---
# Mean square TD error

Expected squared sampled TD error; different from squaring the expected error in each state.

## Outgoing

- **has value** TDE(w)=Σₛμ(s)Eπ[δₜ²∣Sₜ=s]=E_b[ρₜδₜ²] when μ is b’s distribution · definition · difference = Take the square of the sampled TD error before expectation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-83fd4a162408|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-e9c3a2e0c25b|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-split|Sutton and Barto A-split counterexample]] **evaluates** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-9bb3ebf713c6|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-split|Sutton and Barto A-split counterexample]] **evaluates** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-085195715cc6|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
