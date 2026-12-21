---
type: kg-entity
kg_id: rlbook-jacks-car-rental
entity_kind: artifact
aliases: ["Jack's car rental MDP"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Jack's car rental MDP

Example of policy iteration choosing overnight moves between two rental locations.

## Outgoing

- **has value** Two sites with Poisson rental means 3,4 and return means 3,2. Rental earns $10, overnight transfer costs $2; capacity 20 per site, maximum five transfers and γ=.9. Figure 4.2 depicts zero, then four iterations of policy changes and final value surface. · description · figure = 4.2 · scope = Negative movement values mean transfers from the second site to the first. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-5b92c7a0bf97|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-546321a3ae7d|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
