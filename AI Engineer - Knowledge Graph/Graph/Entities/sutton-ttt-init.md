---
type: kg-entity
kg_id: sutton-ttt-init
entity_kind: step
aliases: ["Seed tic-tac-toe state values"]
tags: ["kg/step", "topic/rl-environments"]
---
# Seed tic-tac-toe state values

Set win states to one, loss or draw states to zero and initial intermediate estimates to one half.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-86d12438a21d|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-6011724178c3|Sutton and Barto · Introduction (PDF 23–44)]]
