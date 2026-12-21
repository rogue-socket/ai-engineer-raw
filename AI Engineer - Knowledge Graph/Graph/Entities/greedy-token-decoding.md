---
type: kg-entity
kg_id: greedy-token-decoding
entity_kind: method
aliases: ["Greedy token decoding"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Greedy token decoding

Choose the candidate token with maximum logit at each generation step.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-logits|LLM logits]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-388e70b9e52d|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has value** For logits at the last position, argmax returns the vocabulary index of the maximum, whereas max returns the value. Keep the reduced dimension with keepdim=True for concatenation. Use inference_mode to avoid gradient tracking; bfloat16 reduces data size. Hardware may produce slightly different floating-point results. · description · figure = 2.12 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-26735bbc6074|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-text-basic-stream|generate_text_basic_stream]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-43f76c511fd3|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
