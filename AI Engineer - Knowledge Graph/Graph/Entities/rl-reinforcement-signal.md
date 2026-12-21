---
type: kg-entity
kg_id: rl-reinforcement-signal
entity_kind: concept
aliases: ["Reinforcement signal"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Reinforcement signal

The signed learning signal that scales a parameter change, which may combine reward with predictions.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/instrumental-conditioning|Instrumental conditioning]] · description · scope = In psychology reinforcement means a sustained strengthening of behavior after a stimulus or omission. The algorithmic term describes learning driven by feedback. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-95f7895ff37a|Sutton and Barto · Psychology (PDF 361–398)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · definition · scope = They coincide for some algorithms. TD errors also use current and successor estimates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-01d5767c5f03|Sutton and Barto · Psychology (PDF 361–398)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-activation-conditioning|Dopamine activation and conditioning studies]] **supports** this entity · reported · scope = Mouse studies reported conditioned preference or artificial reinforcing signals; studied fly populations reinforced avoidance. Reinforcing effects alone do not establish TD-error content. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-e34a87c96689|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-intracranial-reinforcement|Intracranial stimulation reinforcement studies]] **supports** this entity · reported · attribution = Olds and Milner 1954. Lever pressing self-stimulation showed an effect on learning and motivation; later work associated effective sites with dopamine pathways. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-acd8d5b0b687|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-rpe-hypothesis|Dopamine reward prediction error hypothesis]] **uses** this entity · hypothesis · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-a14de89ee78c|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/instrumental-conditioning|Instrumental conditioning]] **depends on** this entity · description · contingency = Consequences occur depending on the response. Rewarded behaviors tend to increase and punished behaviors tend to decrease. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-125b1faf086b|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-psychology|Sutton and Barto Chapter 14 on psychology]] **contains** this entity · definition · distinction = The reward signal defines the task. The reinforcement signal directs changes to policy, values, or model parameters and may be an error signal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-3b45c369e080|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] **implements** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-54041dcd31da|Sutton and Barto · Psychology (PDF 361–398)]]
