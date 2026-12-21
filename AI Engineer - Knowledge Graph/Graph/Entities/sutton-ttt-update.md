---
type: kg-entity
kg_id: sutton-ttt-update
entity_kind: step
aliases: ["Update value toward successor"]
tags: ["kg/step", "topic/rl-environments"]
---
# Update value toward successor

After a greedy move, update the earlier state's estimate toward the later state's estimate.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-7dae9953471b|Sutton and Barto · Introduction (PDF 23–44)]]
- **has value** V(S) ← V(S) + α[V(S′) − V(S)] · illustration · conditions = One update over successive visited positions after greedy, non-exploratory moves in the example. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-80a7e2e2187c|Sutton and Barto · Introduction (PDF 23–44)]]
- **has value** V(Sₜ) ← V(Sₜ)+α[V(Sₜ₊₁)−V(Sₜ)] · definition · scope = Applies on the game's nonexploratory moves; the TD update shifts the preceding value toward the later estimate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-71729a3207eb|Sutton and Barto · Introduction (PDF 23–44)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = Continue playing before a terminal outcome. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-d9ff11082b12|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-09598b006250|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = Greedy move supplies the next state prediction. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-77ff50cf7f0a|Sutton and Barto · Introduction (PDF 23–44)]]
