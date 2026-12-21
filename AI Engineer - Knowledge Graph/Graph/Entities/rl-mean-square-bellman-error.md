---
type: kg-entity
kg_id: rl-mean-square-bellman-error
entity_kind: metric
aliases: ["Mean square Bellman error"]
tags: ["kg/metric", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Mean square Bellman error

Weighted squared difference from the expected Bellman update before projection.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-error-unlearnability|Bellman-error non-identifiability from observable features]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-0b3e4f2f6ead|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Bellman residual minimization · reported · history = Schweitzer and Seidmann proposed the objective for dynamic programming in 1985; Baird extended it with stochastic gradients. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-6d6a7a079f8d|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** δ̄_w(s)=Eπ[Rₜ₊₁+γv_w(Sₜ₊₁)−v_w(Sₜ)∣Sₜ=s]; BE(w)=‖δ̄_w‖²_μ · definition · equations = 11.17–11.19 · meaning = Squared expected TD errors, averaged across states. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-c1d2e1e11aa0|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-operator|Bellman operator for a policy]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-742c370fa63a|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-error-unlearnability|Bellman-error non-identifiability from observable features]] **warns about** this entity · illustration · counterexample = Two indistinguishable observation distributions paired with different Bellman-optimal approximation parameters. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-8760ee9d524e|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **optimizes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-a217e2d8eae7|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-presplit|Sutton and Barto A-presplit example]] **evaluates** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-ca7dab6c6071|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
