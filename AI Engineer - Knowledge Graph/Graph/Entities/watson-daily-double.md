---
type: kg-entity
kg_id: watson-daily-double
entity_kind: system
aliases: ["Watson Daily Double wagering"]
tags: ["kg/system", "topic/rl-case-studies"]
---
# Watson Daily Double wagering

Chooses a legal Jeopardy! wager using modeled opponents and estimates of the probability of winning.

## Outgoing

- **has constraint** A Daily Double wager is selected before the clue, and correct and incorrect responses add or subtract the bet. · description · scope = The rules are as described in the book. Final Jeopardy uses sealed wagers and simultaneous responses. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-dcdf72149a65|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** q̂(s,bet)=p_DD v̂(S_W+bet,…)+(1−p_DD)v̂(S_W−bet,…) · definition · equation = 16.2 · scope = Confidence p_DD estimated from historical accuracy conditional on prior right and wrong answers in the category. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-676471330f01|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] · reported · metric = Estimated probability of winning the game for each legal bet. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-01c9075c56cb|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3226549e3e08|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-watson-wager-risk|Watson wager downside control]] · reported · mechanism = Subtract a fraction of the variation in correct/incorrect afterstate estimates and reject bets putting the worse afterstate below a floor. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-1ca5a7580a45|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/watson-opponent-model|Watson opponent simulation]] · reported · training models = Average contestant, champion based on top 100, grand champion based on top 10; nearly 300,000 archived clues. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-7e6c27e5b671|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
