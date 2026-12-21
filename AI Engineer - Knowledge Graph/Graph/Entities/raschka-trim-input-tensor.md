---
type: kg-entity
kg_id: raschka-trim-input-tensor
entity_kind: implementation
aliases: ["trim_input_tensor"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# trim_input_tensor

Reserve output token capacity by discarding oldest input tokens when necessary.

## Outgoing

- **has value** keep_len=max(1,context_len−max_new_tokens); if input length>keep_len, keep the last keep_len tokens. · description · listing = G.4 · condition = max_new_tokens<context_len; simple truncation can cut old message boundaries. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-4dd05311411e|Raschka · Building a chat interface (PDF 422–433)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-multi-turn-chat|Qwen3 multi-turn Chainlit app]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-1fffce5fabe6|Raschka · Building a chat interface (PDF 422–433)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-4|Listing G.4 — Trimming the prompt to fit the context window]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-16c75404418e|Raschka · Building a chat interface (PDF 422–433)]]
