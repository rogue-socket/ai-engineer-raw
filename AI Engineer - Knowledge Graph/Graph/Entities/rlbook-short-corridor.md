---
type: kg-entity
kg_id: rlbook-short-corridor
entity_kind: environment
aliases: ["Short-corridor switched-actions task"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Short-corridor switched-actions task

A small gridworld with an aliased action interface and best stochastic policy for the chosen representation.

## Outgoing

- **has value** 0.59 · observation · meaning = Approximate optimal probability of a right action for shared state features. · state value = About −11.6 at start; ε=0.1 right- and left-greedy policies give less than −44 and −82 respectively. · dynamics = Three nonterminal states; left/right reversed in the middle, substep reward −1. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d36329d10a2b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** Developed with Eric Graves · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-cd32219ebd72|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-softmax-policy-parameterization|Softmax action-preference policy]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-00dbc6921485|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-174ab2cb74a8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
