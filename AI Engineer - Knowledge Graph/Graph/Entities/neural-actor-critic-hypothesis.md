---
type: kg-entity
kg_id: neural-actor-critic-hypothesis
entity_kind: concept
aliases: ["Neural actor–critic hypothesis"]
tags: ["kg/concept", "topic/rl-policy-optimization", "topic/reinforcement-neuroscience"]
---
# Neural actor–critic hypothesis

Tentative mapping of policy and value learning onto different brain circuits and a common neuromodulatory signal.

## Outgoing

- **has constraint** Different subdivisions of dorsal striatum have different roles in habitual and goal-directed behavior. · reported · scope = Outcome-devaluation experiments challenge a unitary dorsal actor. The textbook discusses unresolved anatomical and computational questions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-913a0fc6e209|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **has value** Houk, Adams and Barto 1995; O’Doherty et al. 2004; Takahashi, Schoenbaum and Niv 2008; Joel, Niv and Ruppin 2002 · reported · scope = Distinct anatomical hypotheses, human imaging interpretation and critical evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-5c9acc11c00c|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] · hypothesis · figure = 15.5 · schematic = The ANN's δ output is represented by a dopamine pathway; dorsal and ventral striatum are proposed for the actor and the value-learning part of the critic. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-3ae7a334859c|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] · hypothesis · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-cad4f2195cac|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dorsal-striatum|Dorsal striatum]] · hypothesis · role = Candidate circuit for the policy actor · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-4a150dd9b3ff|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/neural-actor-contingent-trace|Contingent actor eligibility trace]] · hypothesis · scope = The actor changes action probabilities and the critic changes value predictions. They share a TD error in the computational model, with different traces. Similarity to actual circuit function is a hypothesis. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-d0734e03a8f8|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-corticostriatal-spine-input|Corticostriatal spine input]] · hypothesis · signal flow = Cortical representations feed actor and critic. Ventral striatal value and reward input contribute to a TD-like dopamine signal from VTA/SNpc, modulating both actor and critic. The exact computation and a single scalar reward signal are unresolved. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-6c1c10ee63e0|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] · hypothesis · scope = The actor and critic share δ; policy and value traces use different local signals. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-e071cb7e25f4|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ventral-striatum|Ventral striatum]] · hypothesis · role = Candidate circuit for value learning in the critic · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-f5c90647b11d|Sutton and Barto · Neuroscience (PDF 399–442)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/reward-modulated-stdp|Reward-modulated spike-timing-dependent plasticity]] **supports** this entity · hypothesis · scope = Experimental plasticity results motivate analogous three-factor learning rules. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-0f22d9f3bec2|Sutton and Barto · Neuroscience (PDF 399–442)]]
