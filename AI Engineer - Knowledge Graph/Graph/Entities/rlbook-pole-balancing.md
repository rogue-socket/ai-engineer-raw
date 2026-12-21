---
type: kg-entity
kg_id: rlbook-pole-balancing
entity_kind: environment
aliases: ["Pole-balancing example"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Pole-balancing example

Apply forces to a cart to balance its hinged pole subject to angle and track constraints.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] · illustration · example = +1 per successful step until terminal failure versus a continuing −1 failure reward with reset. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d3a70e62afc2|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] · illustration · alternative = Negative unit reward at failure, zero otherwise, with discounted return · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-0d544ad27da7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · illustration · condition = Each balance attempt forms an episode and each nonfailure step can receive +1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-11668af2e6ba|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-615f79a99b15|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
