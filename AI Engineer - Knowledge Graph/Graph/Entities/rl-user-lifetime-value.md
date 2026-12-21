---
type: kg-entity
kg_id: rl-user-lifetime-value
entity_kind: metric
aliases: ["User lifetime value"]
tags: ["kg/metric", "topic/reinforcement-learning"]
---
# User lifetime value

Long-run aggregate response per user, capturing repeated visits and offers.

## Outgoing

- **has value** LTV = number of clicks / number of visitors · definition · scope = The case study's definition. Figure 16.8 illustrates six clicks from four visitors (1.5). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d7f0d6909bbe|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **has metric** this entity · description · result = LTV optimization performed best on the LTV metric in off-policy evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-bf95f6f9c261|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **uses** this entity · description · distinction = Reward per visitor reflects repeat engagement; a per-visit metric can favor a different policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d036755bdc9b|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
