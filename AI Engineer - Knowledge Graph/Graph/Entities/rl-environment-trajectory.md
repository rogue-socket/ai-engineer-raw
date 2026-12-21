---
type: kg-entity
kg_id: rl-environment-trajectory
entity_kind: artifact
aliases: ["Agent–environment trajectory"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/rl-environments"]
---
# Agent–environment trajectory

The ordered sequence of states, actions, and next rewards produced by an agent interacting with an environment.

## Outgoing

- **has value** S₀, A₀, R₁, S₁, A₁, R₂, S₂, A₂, R₃, … · definition · equation = 3.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-b470e205b0ac|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **produces** this entity · definition · alternation = The agent receives state and reward, selects an action and the environment responds with the following state and reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-5677dab57060|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
