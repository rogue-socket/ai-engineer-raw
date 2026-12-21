---
type: kg-entity
kg_id: rl-optimal-policy
entity_kind: concept
aliases: ["Optimal policy for a finite MDP"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Optimal policy for a finite MDP

A policy whose expected return is at least that of every competing policy for each state.

## Outgoing

- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-state-value|Optimal state value]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-a2a1cbdc82a9|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d76e48809d8b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-600b1c55bdac|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] **has outcome** this entity · definition · condition = If v_* is known, the policy assigns probability only to actions that attain the Bellman maximum. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-aa93e47cf462|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] **supports** this entity · description · scope = Knowing q* avoids successor search at selection. Exact solving requires suitable representation, dynamics and computation. Approximate planning, DP and sampled learning relax requirements. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-860a7c7f2e47|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has outcome** this entity · reported · condition = Fixed opponent and appropriately reduced step size · scope = Optimal against that opponent, with possible exploratory actions during learning · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-9a7eced31e31|Sutton and Barto · Introduction (PDF 23–44)]]
