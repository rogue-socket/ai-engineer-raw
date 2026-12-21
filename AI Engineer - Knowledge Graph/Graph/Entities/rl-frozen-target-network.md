---
type: kg-entity
kg_id: rl-frozen-target-network
entity_kind: implementation
aliases: ["Frozen Q-learning target network"]
tags: ["kg/implementation", "topic/reinforcement-learning"]
---
# Frozen Q-learning target network

Copies action-value model weights and holds the copy fixed for a block of training updates.

## Outgoing

- **has value** wₜ₊₁=wₜ+α[Rₜ₊₁+γ maxₐq̃(Sₜ₊₁,a)−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ) · definition · scope = q̃ uses a fixed copy within a block of C updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-055339320237|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** this entity · reported · cadence = Copy the online weights after every C updates and use the copy for targets while the online weights continue learning. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-a6c839908243|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
