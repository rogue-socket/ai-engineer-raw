---
type: kg-entity
kg_id: bellman-optimality-equation
entity_kind: artifact
aliases: ["Bellman optimality equation"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Bellman optimality equation

At optimal value, select the best action rather than averaging the current policy's choices.

## Outgoing

- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] · definition · condition = If v_* is known, the policy assigns probability only to actions that attain the Bellman maximum. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-aa93e47cf462|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** q_*(s,a) = Σ_{s′,r} p(s′,r∣s,a)[r+γ max_a′ q_*(s′,a′)] · definition · equation = 3.20 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-4a31d219977b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** v*(s)=maxₐ Σₛ′,ᵣ p(s′,r∣s,a)[r+γv*(s′)]; q*(s,a)=Σₛ′,ᵣ p(s′,r∣s,a)[r+γ maxₐ′q*(s′,a′)] · definition · equations = 4.1–4.2 · scope = DP uses exact dynamics in tabular finite MDP backups; the Markov formulation is shared with sample-based RL. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d45e7bae08e9|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** v_*(s) = max_a E[Rₜ₊₁ + γv_*(Sₜ₊₁) ∣ Sₜ=s,Aₜ=a] · definition · equation = 3.18 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-74ffd58135f7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** v_*(s) = max_a Σ_{s′,r} p(s′,r∣s,a)[r+γv_*(s′)] · definition · equation = 3.19 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9ea8831f0fd4|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/hamilton-jacobi-bellman-equation|Hamilton–Jacobi–Bellman equation]] **compares** this entity · reported · history = Bellman popularized the discrete equation. Watkins popularized Q functions in RL; Shannon discussed earlier move evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-83a6b9d67151|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] **has constraint** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d00f3221f879|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d76e48809d8b|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-state-value|Optimal state value]] **has constraint** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-01cab2a92dac|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimality-backup-diagram|Optimality backup diagram]] **implements** this entity · illustration · diagram = v_* diagram maximizes at the root. q_* diagram first averages possible successor outcomes and maximizes over actions at each successor. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-6d2247453505|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-e2779f2c31f2|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gridworld-mdp|Sutton and Barto gridworld MDP]] **uses** this entity · illustration · transitions = From A to A′ with +10 and from B to B′ with +5 · result = Multiple arrows indicate ties among optimal actions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-c93148f9b819|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
