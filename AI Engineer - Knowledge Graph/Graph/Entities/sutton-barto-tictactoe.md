---
type: kg-entity
kg_id: sutton-barto-tictactoe
entity_kind: process
aliases: ["Sutton and Barto tic-tac-toe value learning"]
tags: ["kg/process", "topic/rl-environments"]
---
# Sutton and Barto tic-tac-toe value learning

Learn a table of win probabilities from repeated games and propagate better predictions along in-game transitions.

## Outgoing

- **has constraint** Keep the step size nonzero to track gradual opponent changes. · description · scope = A nonvanishing step size allows tracking when the opponent slowly changes. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-2d2b3f55ec1e|Sutton and Barto · Introduction (PDF 23–44)]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · illustration · scope = Lookahead of the player's own legal moves is available. It does not require a model of the opponent. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-3007473f48fe|Sutton and Barto · Introduction (PDF 23–44)]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] · reported · condition = Fixed opponent and appropriately reduced step size · scope = Optimal against that opponent, with possible exploratory actions during learning · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-9a7eced31e31|Sutton and Barto · Introduction (PDF 23–44)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-end|End game at a terminal outcome]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-8f0af9754ad3|Sutton and Barto · Introduction (PDF 23–44)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-init|Seed tic-tac-toe state values]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-6011724178c3|Sutton and Barto · Introduction (PDF 23–44)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-e30cc6bf6619|Sutton and Barto · Introduction (PDF 23–44)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-09598b006250|Sutton and Barto · Introduction (PDF 23–44)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] · illustration · figure = 1.1 · legend = Solid edges are chosen moves, dashed alternatives, and asterisks the current greedy move. The unmarked e move is exploratory, so its predecessor is not backed up by the described update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-37263cdc714b|Sutton and Barto · Introduction (PDF 23–44)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-5792bfef289a|Sutton and Barto · Introduction (PDF 23–44)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-board|Tic-tac-toe board]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-67af0d56c46f|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] **addresses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-79753a0790e6|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] **observed in** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-1a773e1bcd65|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **uses** this entity · illustration · scope = A fixed opponent gives a simple setting for learning through interaction. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-362816208068|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-ttt-exercises|Tic-tac-toe learning exercises]] **addresses** this entity · description · prompts = Compare self-play against a learning opponent, test when board symmetry is valid, consider all-greedy play, distinguish learning from exploratory moves, and propose alternative solutions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-e171a85dbed7|Sutton and Barto · Introduction (PDF 23–44)]]
