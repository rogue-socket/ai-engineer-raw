---
type: kg-entity
kg_id: llm-token-logprob
entity_kind: concept
aliases: ["Token log probability"]
tags: ["kg/concept", "topic/reasoning-models"]
---
# Token log probability

Natural logarithm of the model probability of a token given context.

## Outgoing

- **has value** log pᵢ = zᵢ−log Σⱼ exp(zⱼ) · description · listing = 5.6 · meaning = Log is monotone and preserves score ordering. Log probabilities are ≤0; torch.log_softmax improves numerical stability. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-63cd2ee2225b|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
