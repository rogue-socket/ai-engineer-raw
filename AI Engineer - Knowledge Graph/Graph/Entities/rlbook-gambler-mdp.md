---
type: kg-entity
kg_id: rlbook-gambler-mdp
entity_kind: artifact
aliases: ["Gambler's problem"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Gambler's problem

Finite capital-state example for value iteration where a target capital yields the final reward.

## Outgoing

- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · illustration · terminal capital = 0 or 100 · actions = Whole-dollar stakes from 0 to min(s, 100−s) · discounting = Undiscounted · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-dfaa699243f8|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] · illustration · figure = 4.3 · scope = Coin outcome increases or decreases the stake, terminal capital 0 or 100 and reward one for reaching 100. For p heads=.4 the plotted stakes jump near 25,50,75 and ties allow other optimal policies. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d65823b5eff9|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-6b014b846835|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
