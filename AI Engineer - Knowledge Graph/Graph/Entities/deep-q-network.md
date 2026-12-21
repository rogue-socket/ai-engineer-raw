---
type: kg-entity
kg_id: deep-q-network
entity_kind: method
aliases: ["Deep Q-network"]
tags: ["kg/method", "topic/rl-case-studies"]
---
# Deep Q-network

Fits a convolutional action-value function using Q-learning and stabilized targets.

## Outgoing

- **has constraint** Clip the TD update error to [−1,1]. · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-fa29f79700fb|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** wₜ₊₁=wₜ+α[Rₜ₊₁+γ maxₐq̂(Sₜ₊₁,a,wₜ)−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ) · definition · equation = 16.3 · scope = Base semi-gradient Q-learning update before replay and target freezing. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-1d606b770c72|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-atari-learning-environment|Atari Arcade Learning Environment]] · reported · scope = Separate training per title with common architecture and preprocessing, average score over 30 sessions ending by five minutes; comparison to human tester, random actions and prior algorithm. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-dc41a8d0ba0e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-4dbddc34c5a8|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dqn-frame-stack|DQN luminance frame stack]] · reported · input = Original frames 210×160 pixels, 128 colors, 60 Hz. Four 84×84 luminance images give 84×84×4 input, improving state information without ensuring observability. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-b6c75a8e8bb5|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-experience-replay|Experience replay]] · reported · transition = (state, action, reward, successor state) · sampling = Uniform mini-batches of stored transitions break the immediate sequence of training updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d6e94ad0041e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-frozen-target-network|Frozen Q-learning target network]] · reported · cadence = Copy the online weights after every C updates and use the copy for targets while the online weights continue learning. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-a6c839908243|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · reported · settings = Reward is sign of score change; actions selected ε-greedily with decaying ε. Emulator response updates the four-frame stack, and backpropagation adjusts the estimate for the selected action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d0420acf04fc|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-atari-ablation|DQN Atari ablation studies]] **evaluates** this entity · observation · scope = Fifty million frames per game in main evaluation. On five games, replay and target networks each helped, with greater gains together. Deep convolutional features improved all five in the reported comparison. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-711d14fc7218|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
