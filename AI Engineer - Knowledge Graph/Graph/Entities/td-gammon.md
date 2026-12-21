---
type: kg-entity
kg_id: td-gammon
entity_kind: system
aliases: ["TD-Gammon"]
tags: ["kg/system", "topic/rl-case-studies"]
---
# TD-Gammon

Tesauro's backgammon player combining temporal-difference learning with a learned neural-network value approximator.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-8c5baf1ce621|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** 160 hidden units · reported · versions = 3.0 and 3.1 in the body text · scope = For 3.0 the same page's Table 16.1 instead lists 80; the discrepancy is retained. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-2d432d861e53|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** h(j)=σ(Σᵢwᵢⱼxᵢ); δₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); zₜ=γλzₜ₋₁+∇v̂(Sₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · equation = 16.1 and adjacent network/trace rules · scope = Backpropagation gives gradients. γ=1 and intermediate reward is zero for most moves. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-f8f6c3793280|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/backgammon-environment|Backgammon as a decision task]] · reported · scope = Fifteen pieces per player, 24 board points. The dice and both players’ moves determine position transitions. Opposing routes, blocking and hitting affect choices. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-29b51382d576|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · reported · scope = 2.0 and 2.1 added selective two-ply search; 3.0 and 3.1 added selective three-ply search to move selection. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3bb63f7abbd5|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] · reported · mechanism = Score candidate afterstates following the current dice choice; terminal wins supply the reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-df976eb01ad9|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-a044d6d2dfa5|Sutton and Barto · Introduction (PDF 23–44)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] · reported · figure = 16.1 · architecture = 198 inputs pass to sigmoid hidden units and a win-probability estimate. A finite terminal result supplies the training reward and TD differences adjust shared weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-8845a2f6b775|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] · reported · implementation = Multilayer neural network and TD(λ). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3d07afa505ff|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-self-play|Self-play]] · reported · versions = 0.0 learned from game encodings and self-play; 1.0 added specialized features without substituting the learning procedure. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-54ee476e3cb7|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-board-encoder|TD-Gammon 198-input encoder]] · reported · features = Four units per side per point: first piece, at least two, at least three, and (n−3)/2 beyond three. Plus count on bar over two, count borne off over 15, and indicators of side to play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-78878d850a30|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-1d641d495327|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-tournament|TD-Gammon results table]] **evaluates** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-dfbee5e098ed|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/samuel-checkers|Samuel's checkers player]] **compares** this entity · reported · scope = Historical precursor using learned evaluation and lookahead search. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3ed18513eeb0|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
