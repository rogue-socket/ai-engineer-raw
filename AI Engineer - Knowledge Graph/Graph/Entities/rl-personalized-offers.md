---
type: kg-entity
kg_id: rl-personalized-offers
entity_kind: system
aliases: ["RL personalization of web offers"]
tags: ["kg/system", "topic/reinforcement-learning", "topic/search-recommendations"]
---
# RL personalization of web offers

Treats a sequence of offers and customer returns as a long-term decision problem.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/contextual-bandit|Contextual bandit]] · reported · distinction = Greedy immediate click objective resembles contextual bandits. FQI targets repeated visits and longer-term effects. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-a759bea21452|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/click-through-rate|Click-through rate]] · description · result = Greedy optimization performed best on CTR in the reported evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-de45fb01c780|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-user-lifetime-value|User lifetime value]] · description · result = LTV optimization performed best on the LTV metric in off-policy evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-bf95f6f9c261|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fitted-q-iteration|Fitted Q-iteration]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d77a571909fc|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-user-lifetime-value|User lifetime value]] · description · distinction = Reward per visitor reflects repeat engagement; a per-visit metric can favor a different policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d036755bdc9b|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
