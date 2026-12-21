---
type: kg-entity
kg_id: rl-dqn-frame-stack
entity_kind: implementation
aliases: ["DQN luminance frame stack"]
tags: ["kg/implementation", "topic/reinforcement-learning", "topic/rl-case-studies"]
---
# DQN luminance frame stack

Reduces a stream of Atari video frames to a stack of four 84-by-84 luminance images.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** this entity · reported · input = Original frames 210×160 pixels, 128 colors, 60 Hz. Four 84×84 luminance images give 84×84×4 input, improving state information without ensuring observability. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-b6c75a8e8bb5|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
