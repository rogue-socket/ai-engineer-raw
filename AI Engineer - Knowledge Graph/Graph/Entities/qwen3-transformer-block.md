---
type: kg-entity
kg_id: qwen3-transformer-block
entity_kind: implementation
aliases: ["Qwen3 TransformerBlock"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# Qwen3 TransformerBlock

Pre-normalized residual attention and gated feedforward sublayers.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/grouped-query-attention|Grouped-query attention (GQA)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-9b24bf0b5497|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rms-normalization|Root mean square normalization (RMSNorm)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-33485db29336|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rotary-position-embeddings|Rotary position embeddings (RoPE)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-6c1ca7446403|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/swiglu-feedforward|SwiGLU feedforward module]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-3fb1be59475a|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has value** Pre-normalize input, apply causal GQA with RoPE/KV cache, add the residual; pre-normalize attention output, apply gated feedforward, add second residual. Return block output and updated cache. · description · listing = C.5 · figure = C.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-c932fb686af4|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rms-normalization|Root mean square normalization (RMSNorm)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-4052bfaf6b5b|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-dc5cabe4bc10|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-5|Listing C.5 — implements the transformer block shown in figure C.6.]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-67f632d63a70|Raschka · Qwen3 LLM source code (PDF 361–382)]]
