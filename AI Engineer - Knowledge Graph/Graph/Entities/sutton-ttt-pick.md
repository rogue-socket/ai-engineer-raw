---
type: kg-entity
kg_id: sutton-ttt-pick
entity_kind: step
aliases: ["Select the next game move"]
tags: ["kg/step", "topic/rl-environments"]
---
# Select the next game move

Normally choose the available successor with the largest estimated win probability; sometimes choose an exploratory move.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-7ca1a7b10cae|Sutton and Barto · Introduction (PDF 23–44)]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-end|End game at a terminal outcome]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = The game reaches a terminal win or draw. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-a87df1960c39|Sutton and Barto · Introduction (PDF 23–44)]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = Greedy move supplies the next state prediction. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-77ff50cf7f0a|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-e30cc6bf6619|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-init|Seed tic-tac-toe state values]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-86d12438a21d|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = Continue playing before a terminal outcome. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-d9ff11082b12|Sutton and Barto · Introduction (PDF 23–44)]]
