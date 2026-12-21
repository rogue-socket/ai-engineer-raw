---
type: kg-entity
kg_id: rl-afterstate
entity_kind: concept
aliases: ["Afterstate"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Afterstate

Intermediate successor after the agent's deterministic action effect and before further environment dynamics.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-79753a0790e6|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Two distinct board-and-move pairs that reach the same position after the move share its afterstate value. The tic-tac-toe diagram depicts immediate transfer between those pairs. In queues, afterstates can represent the known effect of assigning or rejecting a customer. · illustration · example = Games and queuing · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-3ebb465c7c63|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-1a773e1bcd65|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · illustration · mechanism = Share a value between different state–action pairs with the same immediate effect, before unknown environmental dynamics. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-6596e2bf8067|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-8820426d90b6|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **uses** this entity · illustration · figure = 1.1 · legend = Solid edges are chosen moves, dashed alternatives, and asterisks the current greedy move. The unmarked e move is exploratory, so its predecessor is not backed up by the described update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-37263cdc714b|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** this entity · reported · mechanism = Score candidate afterstates following the current dice choice; terminal wins supply the reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-df976eb01ad9|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3226549e3e08|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
