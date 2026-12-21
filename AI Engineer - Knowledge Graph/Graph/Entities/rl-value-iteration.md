---
type: kg-entity
kg_id: rl-value-iteration
entity_kind: method
aliases: ["Value iteration"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Value iteration

Use one-state Bellman optimality updates to combine policy evaluation and improvement.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-e2779f2c31f2|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** vₖ₊₁(s)=maxₐ Σₛ′,ᵣp(s′,r∣s,a)[r+γvₖ(s′)] · definition · equation = 4.10 · scope = One evaluation sweep interleaved with greedy improvement; arbitrary initialization and stable convergence under discounted finite MDP assumptions. Output the maximizing policy after a residual threshold. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-cbf92af7468b|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-modified-policy-iteration|Modified policy iteration]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-becaaafd47a3|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gambler-mdp|Gambler's problem]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-6b014b846835|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-with-options|Planning with options]] **uses** this entity · description · scope = All primitive actions allow convergence to the usual optimal value; restricting options instead optimizes within the restricted hierarchy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-5033d090be1c|Sutton and Barto · Frontiers (PDF 481–502)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gambler-mdp|Gambler's problem]] **uses** this entity · illustration · figure = 4.3 · scope = Coin outcome increases or decreases the stake, terminal capital 0 or 100 and reward one for reaching 100. For p heads=.4 the plotted stakes jump near 25,50,75 and ties allow other optimal policies. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d65823b5eff9|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
