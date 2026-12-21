---
type: kg-entity
kg_id: llm-average-answer-logprob
entity_kind: metric
aliases: ["Mean conditional answer log probability"]
tags: ["kg/metric", "topic/reasoning-models"]
---
# Mean conditional answer log probability

Mean model log probability of answer tokens given prompt and preceding answer tokens.

## Outgoing

- **has value** score(q,a)=1/|a| Σᵢ log Pθ(aᵢ∣q,a₍<i₎) · description · listing = 5.8 · condition = Encode prompt and answer, concatenate IDs, start at len(prompt_ids)−1, gather answer IDs only and average over answer length. · interpretation = Length normalization improves comparability of responses; a high score can still prefer a confident mistake. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-b026dc5a75a7|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-answer-only-cross-entropy|Answer-only cross-entropy]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-d96fc2b1d1c5|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-best-of-n-selection|Best-of-N selection]] **has metric** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-1a9570ff2994|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-avg-logprob-answer|avg_logprob_answer]] **has metric** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-55d3f60bbfa8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-refinement-experiment|MATH-500 self-refinement comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-400f46c02442|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
