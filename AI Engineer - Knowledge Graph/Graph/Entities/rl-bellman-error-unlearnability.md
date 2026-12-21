---
type: kg-entity
kg_id: rl-bellman-error-unlearnability
entity_kind: concept
aliases: ["Bellman-error non-identifiability from observable features"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Bellman-error non-identifiability from observable features

Different hidden processes can give the same observable data but different Bellman errors for the chosen features.

## Outgoing

- **has value** Figure 11.4 shows how identical observable distributions can yield differing latent VE and BE objectives. RE determines the shared VE minimizer, but the BE minimizers can also differ. PBE and TDE are each computable from observable data. Minimizing BE requires additional information such as access to the underlying state. · description · figure = 11.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-e0698762723c|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** The two-state MRP has distinguishable states A and B. The three-state MRP has A and two aliased B states, producing the same observed features and rewards. Runs of k apparent Bs have probability 2⁻ᵏ. At w=0 the two-state model has BE=0 and the three-state model BE=2/3. Their minimizers differ. The three-state model’s minimizer approaches (−.5,0) as γ→1. · illustration · example = 11.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-a915a8b7c988|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] · illustration · counterexample = Two indistinguishable observation distributions paired with different Bellman-optimal approximation parameters. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-8760ee9d524e|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] **has constraint** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-0b3e4f2f6ead|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
