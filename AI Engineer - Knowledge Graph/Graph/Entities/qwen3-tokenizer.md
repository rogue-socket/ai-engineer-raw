---
type: kg-entity
kg_id: qwen3-tokenizer
entity_kind: implementation
aliases: ["Qwen3Tokenizer"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# Qwen3Tokenizer

Tokenizer wrapper used with the Qwen3 base and reasoning checkpoints.

## Outgoing

- **has value** Load tokenizer JSON with library Tokenizer, preserve hard-coded known special tokens, and optionally format a chat prompt with user and assistant start/end markers. The implementation splits special marker strings and encodes them directly. With add_thinking=True, generation starts after assistant marker so model can generate reasoning; False inserts empty think tags to bypass visible reasoning. · description · listing = C.9 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-dd1870f7c310|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has value** download_qwen3_small(kind='base', tokenizer_only=True, out_dir='qwen3') fetches tokenizer-base.json (~6 MB). Initialize the tokenizer from its path, encode the prompt and decode the token IDs for a round trip, and decode single IDs to inspect subword segmentation. The example vocabulary contains 151,936 IDs and splits ‘Explain’ into subword pieces. · description · figures = 2.5–2.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-e010f80b2c3e|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-tokenizer|LLM tokenizer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-da32bfc039f8|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/byte-pair-encoding|Byte pair encoding]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-b5bf92cb37d6|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-load-reasoning-tokenizer|load_reasoning_tokenizer]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-6aca1b665f88|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-9|Listing C.9 — Tokenizer]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-c30569f225db|Raschka · Qwen3 LLM source code (PDF 361–382)]]
