---
type: kg-entity
kg_id: bellman-policy-equation
entity_kind: artifact
aliases: ["Bellman expectation equation"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Bellman expectation equation

Value of a state equals the expectation under the policy and dynamics of immediate reward plus discounted next-state value.

## Outgoing

- **has value** v_π(s) = Σ_a π(a∣s) Σ_{s′,r} p(s′,r∣s,a)[r+γv_π(s′)] · definition · equation = 3.14 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-13f35799726f|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** vπ(s) = Σ_a π(a given s) Σ_{s′,r} p(s′,r given s,a)[r + γvπ(s′)] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-a6173b144fd5|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-operator|Bellman operator for a policy]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-60d696d40fac|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-episodic-policy-gradient-proof|Episodic policy gradient proof]] **uses** this entity · description · mechanism = Differentiate v_π as a policy-weighted q_π sum, then apply the product rule and differentiate successor values through the transition model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-badf940fc24d|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-backup-diagram|Expected policy backup diagram]] **implements** this entity · illustration · graphic = Open circles denote state nodes, solid circles state–action pairs. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-6e12c54434ec|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-1b0bb603431d|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] **uses** this entity · definition · view = Simultaneous linear system when dynamics are known; iterative evaluation repeatedly applies expected one-step updates until a tolerance is met. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-3fced6361749|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **has constraint** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f01225740d82|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gridworld-mdp|Sutton and Barto gridworld MDP]] **uses** this entity · illustration · figure = 3.2 · scope = Four equiprobable cardinal moves, γ=.9. Boundary attempts stay in place for −1; A sends to A′ for +10 and B to B′ for +5. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-21aff96a51f4|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
