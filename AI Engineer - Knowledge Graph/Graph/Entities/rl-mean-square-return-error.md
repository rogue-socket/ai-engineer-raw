---
type: kg-entity
kg_id: rl-mean-square-return-error
entity_kind: metric
aliases: ["Mean squared return error"]
tags: ["kg/metric", "topic/reinforcement-learning"]
---
# Mean squared return error

Expected squared discrepancy between a fitted value and its sampled return.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] · description · condition = The on-policy return mean is the true state value. · result = The return error differs from value error by a return variance term independent of weights; they have the same minimizing parameters. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-e861a8b50eac|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** RE(w)=E[(Gₜ−v̂(Sₜ,w))²]=VE(w)+E[(Gₜ−vπ(Sₜ))²] · definition · equation = 11.24 · reason = The conditional cross term vanishes, yielding the same minimizer for RE and VE under the stated on-policy distribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-6719e303ddea|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** The rendered equation separates squared prediction error from the variance of the return conditioned on the underlying state. · description · equation = 11.24 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-62c23524ee57|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
