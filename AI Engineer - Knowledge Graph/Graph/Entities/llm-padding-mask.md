---
type: kg-entity
kg_id: llm-padding-mask
entity_kind: rule
aliases: ["Padding-aware attention mask"]
tags: ["kg/rule", "topic/reasoning-models"]
---
# Padding-aware attention mask

Mask padded positions while retaining causal attention over real tokens.

## Outgoing

- **has value** For single example 2+2? input IDs [17,10,17,30], use upper-triangular future-token mask. In a mixed-length batch, left-pad shorter row, track positions in attn_mask (True = padding in code), combine with causal mask so real tokens cannot attend to padding. Figure E.4 shows a six-position row with two padded positions and an ordinary causal mask for a full-length row. · description · figures = E.3–E.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-ec3375662fa4|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-causal-mask|Causal attention mask]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-0d2e408fb1db|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-b550cbc70ce8|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
