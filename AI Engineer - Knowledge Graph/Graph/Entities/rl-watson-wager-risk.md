---
type: kg-entity
kg_id: rl-watson-wager-risk
entity_kind: rule
aliases: ["Watson wager downside control"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Watson wager downside control

Penalizes spread between possible afterstate values and prevents bets exceeding a downside limit.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **uses** this entity · reported · mechanism = Subtract a fraction of the variation in correct/incorrect afterstate estimates and reject bets putting the worse afterstate below a floor. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-1ca5a7580a45|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
