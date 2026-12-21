---
type: kg-entity
kg_id: rl-return
entity_kind: concept
aliases: ["Return"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Return

Cumulative future reward defined by the problem, often discounted.

## Outgoing

- **has value** G(t) = R(t+1) + γG(t+1) · definition · condition = Discounted recurrence, with terminal return zero when applying it to an episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-dc97ca93188e|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Gₜ = 1/(1−γ) · definition · equation = 3.10 · condition = Every subsequent reward is +1 and γ<1. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-dcf0733b5bf6|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Gₜ = Rₜ₊₁ + γGₜ₊₁ · definition · equation = 3.9 · condition = At terminal time T, G_T=0. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-ac59f1bdc2e1|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Gₜ = Σ_{k=0}^∞ γᵏ Rₜ₊ₖ₊₁ · definition · equation = 3.8 · condition = For bounded rewards and γ<1, the infinite series has a finite value. γ=0 considers only immediate reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-b0b59bc734d2|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Gₜ=Σₖ₌ₜ₊₁ᵀγᵏ⁻ᵗ⁻¹Rₖ · definition · equations = 3.7 and 3.11 · scope = Undiscounted finite episodes or convergent discounted continuing tasks. Time restarts each episode; episode index is often suppressed. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-ba98a4efc2ff|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-e1e0538ba6d9|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-monte-carlo|Gradient Monte Carlo prediction]] **uses** this entity · definition · target = An unbiased noisy sample of vπ, with updates taking small steps toward fitting the overall distribution rather than fully fitting one sample. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e400d4f29666|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-748d56df9522|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0ecfe5bf423b|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **uses** this entity · definition · scope = Complete sampled return, and the extra γᵗ in the discounted episodic pseudocode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-82fbee366f3d|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] **uses** this entity · definition · scope = After n observed rewards, bootstrap once. At or after episode termination the target is the full episodic return with no excess terms. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a618627e3370|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] **supports** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-4e594be82153|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-16d3c06fe3c4|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-notation|Sutton and Barto notation]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-front#^a-db3f68adc189|Sutton and Barto · Front matter and notation (PDF 1–22)]]
