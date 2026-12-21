---
type: kg-entity
kg_id: conditioning-timing-simulation
entity_kind: experiment
aliases: ["Conditioning timing simulation"]
tags: ["kg/experiment", "topic/learning-psychology"]
---
# Conditioning timing simulation

Compares TD predictions across complete serial compound, presence and microstimulus representations.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-microstimuli|Microstimulus representation]] · observation · result = Approximates the time course through a weighted combination of overlapping features. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-f4ecd83b00a0|Sutton and Barto · Psychology (PDF 361–398)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-presence-representation|Presence stimulus representation]] · observation · result = Converges to near-constant prediction over the cue interval. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-96177297a18e|Sutton and Barto · Psychology (PDF 361–398)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-serial-compound|Complete serial compound representation]] · description · figure = 14.1 · scope = Complete serial compound does not generalize to adjacent times; presence generalizes across the cue interval, and overlapping microstimuli are intermediate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-4c6111e7c724|Sutton and Barto · Psychology (PDF 361–398)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-serial-compound|Complete serial compound representation]] · observation · result = Predicts increasing reward toward the expected outcome, reaching the simulated outcome magnitude at the outcome time. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-3dca8725e41b|Sutton and Barto · Psychology (PDF 361–398)]]
- **has value** 25 time steps from cue onset to outcome · illustration · settings = α=0.05, λ=0.95, γ=0.97. Time courses shown after 25, 50 and 200 trials. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-6dd9643331b4|Sutton and Barto · Psychology (PDF 361–398)]]
