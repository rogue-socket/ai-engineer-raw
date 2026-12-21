---
type: kg-entity
kg_id: dyna-q
entity_kind: process
aliases: ["Tabular Dyna-Q"]
tags: ["kg/process", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Tabular Dyna-Q

Alternate one real step, real experience learning, model update, and simulated updates.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-22c7dc7a6bb5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-fit-model|Update the transition model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-34601956eff5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-acb234e4e475|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-real-step|Take action and observe a real transition]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-7c08c0620759|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Act using the current policy, update from the real transition, train the model on it, and use the model for additional simulated updates. Search control chooses the simulated starting pairs. The feedback diagrams distinguish the real and simulated pathways feeding the same value function. · description · figure = 8.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-55660ab4bc9b|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Each real step chooses ε-greedily, takes the action, updates Q toward the real one-step Q target and stores reward and successor in the deterministic model. Repeat n times by uniformly sampling a previously seen state then a previously taken action there, retrieving the model transition and applying the same update. · description · listing = Tabular Dyna-Q · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-83be5966ff31|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-7b2c442a0496|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-shortcut-maze|Shortcut maze]] · observation · condition = The shorter path opens after 3000 steps, without disturbing the known path · outcome = Regular Dyna-Q never switched to the shortcut in the reported test · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-11d819aa7bde|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-random-sample-q-planning|Random-sample Q-planning]] · description · scope = Act, learn directly, update the model, and plan interleaved. The conceptual processes can operate concurrently. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-5e2d9d4161e3|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-model-error|Planning model error]] · description · conditions = An overly optimistic wrong model may be disproven during exploitation. A previously adequate model may never lead to a new shortcut. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-be161f18a129|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blocking-maze|Blocking maze]] **compares** this entity · observation · change = Original short path is blocked after 1000 time steps · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-79b55c9c4014|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dyna-maze|Sutton and Barto Dyna maze experiment]] **evaluates** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-d14bfa38a120|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sweeping-maze-test|Prioritized sweeping maze comparison]] **compares** this entity · observation · condition = Both systems make at most five updates per environmental interaction · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-02814896f401|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
