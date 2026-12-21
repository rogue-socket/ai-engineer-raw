---
type: kg-entity
kg_id: rl-neural-function-approximation
entity_kind: method
aliases: ["Neural value function approximation"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation", "topic/rl-function-approximation"]
---
# Neural value function approximation

Use neural networks with learned nonlinear feature representations and gradient-based training.

## Outgoing

- **has value** Backpropagation propagates derivatives from outputs to earlier layers. Depth can make optimization harder even as it increases representational capacity. The chapter discusses validation and overfitting, dropout’s random training masks and retention-probability inference scaling, unsupervised layerwise pretraining, and batch normalization of activations. · description · section = 9.7 neural-network training · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-41fae8fb9ffd|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** Residual connections add a block’s input to its learned output. The pictured convolutional character recognizer alternates convolution and subsampling, then uses fully connected layers. Feature maps have spatially shifted receptive fields with shared weights. Subsampling reduces spatial resolution and sensitivity to small translations. · description · figure = 9.15 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a3300515777c|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** The feedforward diagram has four inputs, two hidden layers, and two outputs. Units apply nonlinear activation to a weighted input sum. The text gives logistic, rectifier, and threshold examples, and distinguishes universal approximation with a sufficiently wide hidden layer from hierarchical representations learned with depth. · description · figure = 9.14 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3397ca39812d|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a3b44db3ec02|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · description · example = Backgammon has approximately 10²⁰ states · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-2f01fb61f5f0|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-a044d6d2dfa5|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** this entity · reported · figure = 16.1 · architecture = 198 inputs pass to sigmoid hidden units and a win-probability estimate. A finite terminal result supplies the training reward and TD differences adjust shared weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-8845a2f6b775|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** this entity · reported · implementation = Multilayer neural network and TD(λ). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3d07afa505ff|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
