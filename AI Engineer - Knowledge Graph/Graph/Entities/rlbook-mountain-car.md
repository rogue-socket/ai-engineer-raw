---
type: kg-entity
kg_id: rlbook-mountain-car
entity_kind: experiment
aliases: ["Mountain Car example"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Mountain Car example

Control an underpowered car by exploiting dynamics, comparing parameter and horizon choices with tile-coded values.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-sarsa|Episodic semi-gradient n-step Sarsa]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-b3d280c844bc|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-3f3e44f207b4|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** Eight-step Sarsa at α=.3/8 learns faster early than one-step at α=.5/8, with 100 runs (Figure 10.3). Averaging the first 50 episodes, n=4 attains the best tested early performance. Standard errors range from roughly .5 at n=1 to 4 at n=16 (Figure 10.4). · illustration · figures = 10.3–10.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-97e51795dd80|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** Steps per episode are averaged over 100 runs. Figure 10.2 compares α values .1/8, .2/8 and .5/8. The example records the tile index implementation and notes that the cost-to-go snapshot came from Sarsa(λ). · illustration · figure = 10.2 and example notes · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-e1ce8fe80bb6|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** The car must move away from the goal to build momentum. Actions are −1,0,+1, with reward −1 per step. Figure 10.1 plots −maxₐq̂ at step 428 and episodes 12,104,1000,9000 to show the learned cost-to-go surface. · illustration · example = 10.1 · figure = 10.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-db8564a2d727|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** q̂(s,a,w)=wᵀx(s,a)=Σᵢwᵢxᵢ(s,a) · definition · equation = 10.3 · features = Eight offset tilings in position and velocity with action indexed separately. Q=0 and ε=0 give exploration through optimism. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-d2fea1a4dd1d|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** xₜ₊₁=clip(xₜ+ẋₜ₊₁,−1.2,.5); ẋₜ₊₁=clip(ẋₜ+.001Aₜ−.0025 cos(3xₜ),−.07,.07) · definition · dynamics = Left boundary resets velocity, right boundary terminates. Start position is uniform on [−.6,−.4] with zero velocity. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-39c7ae07707c|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-6f2dd430a3b3|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-0495829d65ab|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-sarsa|Episodic semi-gradient n-step Sarsa]] **runs in** this entity · observation · settings = Tile coding with eight tilings; n=8 learned faster and reached better asymptotic performance than n=1 in the reported comparison. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-0095a4e5c1c9|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-18aba4d33f71|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8152d13f3461|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-sarsa-lambda|True online Sarsa(λ)]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c351cc309b3a|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
