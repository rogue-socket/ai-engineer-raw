---
type: kg-entity
kg_id: rl-mdp-transition-graph
entity_kind: artifact
aliases: ["MDP transition graph"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# MDP transition graph

An explicit alternating graph of state nodes and state–action nodes whose output arrows carry transition probabilities and expected rewards.

## Outgoing

- **has constraint** Outgoing probabilities from each state–action node sum to 1. · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-cbd7994c85e7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **supports** this entity · illustration · graph = A state points to each available action. For any state and action, outgoing arrows to possible next states carry probability and conditional expected reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-7f042f85cdf7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
