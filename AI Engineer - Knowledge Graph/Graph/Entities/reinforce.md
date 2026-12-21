---
type: kg-entity
kg_id: reinforce
entity_kind: method
aliases: ["REINFORCE"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# REINFORCE

Monte Carlo policy-gradient method weighting a sampled action log-probability gradient by its return.

## Outgoing

- **has constraint** Standard diminishing-step conditions support convergence to a local optimum; Monte Carlo updates can have high variance. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-8a9f24b328fe|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** Williams 1987 and 1992 · reported · scope = Attribution and convergence work by Phansalkar and Thathachar (1995) for modified algorithms. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-6a7727658ec5|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** θₜ₊₁=θₜ+αGₜ∇ ln π(Aₜ∣Sₜ,θₜ) · definition · equation = 13.8 · discounted episodic pseudocode = Multiply the return-weighted term again by γᵗ. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-e2cbb3ac4680|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-short-corridor|Short-corridor switched-actions task]] · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-174ab2cb74a8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · definition · signal = Multiply the log-probability gradient of a sampled action by the return. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-848ec448b2d5|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-9fafbaedf2a8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-log-probability-gradient|Action log-probability gradient]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-06ebff7dca37|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · scope = Complete sampled return, and the extra γᵗ in the discounted episodic pseudocode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-82fbee366f3d|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **benchmarked against** this entity · observation · setting = Short-corridor experiment; adding a baseline sped learning in the reported setting. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-a69f32a24f80|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-abd9f39d0631|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-short-corridor-reinforce-comparison|REINFORCE short-corridor comparison]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-9aa47f26c41b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shared-reward-team-learning|Shared-reward team learning]] **uses** this entity · reported · scope = The cited work shows a special case of an associative automaton rule can be REINFORCE. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-daa782f4d9cc|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/williams-reinforce-1992|Williams 1992 statistical gradient-following algorithms]] **contains** this entity · reported · publication = Machine Learning 8(3–4), pages 229–256 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-3f145c21f47b|Sutton and Barto · References (PDF 503–540)]]
