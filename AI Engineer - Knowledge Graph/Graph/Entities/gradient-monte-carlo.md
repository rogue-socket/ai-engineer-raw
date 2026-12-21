---
type: kg-entity
kg_id: gradient-monte-carlo
entity_kind: method
aliases: ["Gradient Monte Carlo prediction"]
tags: ["kg/method", "topic/value-estimation"]
---
# Gradient Monte Carlo prediction

Use a sampled return as the target of a gradient update to prediction parameters.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-03e6cc3e399c|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** w ← w+α[Gₜ−v̂(Sₜ,w)]∇v̂(Sₜ,w) · definition · equation = 9.7 · listing = Gradient Monte Carlo · condition = Episode return is unbiased for the value and supports the SGD convergence argument. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e551be0a6b8d|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · target = An unbiased noisy sample of vπ, with updates taking small steps toward fitting the overall distribution rather than fully fitting one sample. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e400d4f29666|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-emphasis-chain|Interest and emphasis on a four-state chain]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-35812d1736f3|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
