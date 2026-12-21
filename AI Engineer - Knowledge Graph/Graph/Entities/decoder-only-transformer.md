---
type: kg-entity
kg_id: decoder-only-transformer
entity_kind: model
aliases: ["Decoder-only transformer"]
tags: ["kg/model", "topic/reasoning-models"]
---
# Decoder-only transformer

Autoregressive transformer architecture composed of token embeddings, causal self-attention, feedforward blocks and output projection.

## Outgoing

- **has value** Figure C.1 compares GPT-2 and Qwen3: both use repeated causal transformer blocks and token embeddings, with modern Qwen3 using RMSNorm, gated feedforward, rotary position embeddings, GQA and query/key normalization. · description · figure = C.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-cb59a3a8d240|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] **instance of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-c56d1e5c1b5b|Raschka · Qwen3 LLM source code (PDF 361–382)]]
