---
type: kg-entity
kg_id: raschka-generate-text-basic-stream
entity_kind: implementation
aliases: ["generate_text_basic_stream"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# generate_text_basic_stream

Streams next-token IDs greedily using an autoregressive loop.

## Outgoing

- **has value** In inference mode, call model.eval(), repeatedly obtain model(token_ids)[:,−1], select argmax along the vocabulary axis, stop when every next token equals a supplied EOS ID, yield the token, and append it along the sequence axis. The example caps generation at 100 new tokens and decodes each yielded ID. · description · listing = 2.2 · figure = 2.14 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-e334270f6b67|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-token-decoding|Greedy token decoding]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-43f76c511fd3|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-eos-token|End-of-sequence token]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-cdcb303f7d6d|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-2-2|Listing 2.2 — A basic text generation function]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-86c48b4af9ff|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
