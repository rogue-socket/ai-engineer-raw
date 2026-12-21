---
type: kg-entity
kg_id: raschka-load-reasoning-tokenizer
entity_kind: implementation
aliases: ["load_reasoning_tokenizer"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# load_reasoning_tokenizer

Load the Qwen3 reasoning tokenizer with chat prompt formatting.

## Outgoing

- **has value** Download the reasoning tokenizer with chat wrapping and generation prompt enabled. Add user-start/end and assistant-start wrappers to prompts; encode teacher answer with chat_wrapped=False to avoid a second wrapper. Concatenate prompt IDs, answer IDs, and EOS; when evaluating choose reasoning tokenizer settings. · description · listing = 8.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-3bf08e7c9367|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-tokenizer|Qwen3Tokenizer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-6aca1b665f88|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-8-3|Listing 8.3 — Loading the Qwen3 reasoning tokenizer]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-e3b25513c3df|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
