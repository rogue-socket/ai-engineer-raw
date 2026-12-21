---
type: kg-entity
kg_id: bandit-action-value
entity_kind: metric
aliases: ["Bandit action value"]
tags: ["kg/metric", "topic/reinforcement-learning", "topic/bandits", "topic/value-estimation"]
---
# Bandit action value

Expected immediate reward conditioned on selecting a particular arm.

## Outgoing

- **has value** q*(a)=E[Rₜ∣Aₜ=a] · definition · meaning = The true action value is the conditional mean reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-9fb69da0919e|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **uses** this entity · observation · figure = 2.1 · scope = Ten true means independently sampled from N(0,1); each observed reward drawn from N(q*(Aₜ),1), in 2,000 independent problems with 1,000 steps each. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-14f629a287ee|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] **uses** this entity · definition · selection = Select any maximizing action, breaking ties arbitrarily. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-13953914e9af|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-048744e8f269|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] **has metric** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-7cadf4876d79|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] **uses** this entity · definition · condition = Each action has a stationary reward distribution in the initial formulation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-71e1397a863f|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
