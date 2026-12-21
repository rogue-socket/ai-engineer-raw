---
type: kg-entity
kg_id: rms-normalization
entity_kind: method
aliases: ["Root mean square normalization (RMSNorm)"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Root mean square normalization (RMSNorm)

Scale activations by their root mean square with learned weights.

## Outgoing

- **has value** RMSNorm(x)=w⊙x/√(mean(x²)+ε) [+bias if enabled] · description · listing = C.1 · figure = C.2 · effect = Scale without mean centering; example mean .77 and variance .41, compared with zero mean and unit variance for standard LayerNorm. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-366c86645b4d|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/qk-normalization|Query-key normalization]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-056870d377b9|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-transformer-block|Qwen3 TransformerBlock]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-33485db29336|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-transformer-block|Qwen3 TransformerBlock]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-4052bfaf6b5b|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-7695134ff87b|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-1|Listing C.1 — RMSNorm]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-2d90ac333244|Raschka · Qwen3 LLM source code (PDF 361–382)]]
