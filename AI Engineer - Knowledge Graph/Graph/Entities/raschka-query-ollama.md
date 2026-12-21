---
type: kg-entity
kg_id: raschka-query-ollama
entity_kind: implementation
aliases: ["query_model"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# query_model

Send a user message to the local Ollama chat endpoint and accumulate streamed response content.

## Outgoing

- **has value** POST JSON to /api/chat with model, messages, seed=123, temperature=0, num_ctx=2048; use streamed lines, decode JSON chunks and concatenate message content, raise for bad response. The demonstration asks 1+2 and obtains 3. · description · listing = F.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-5cf45ac4b3c9|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ollama|Ollama]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-a09ece597a64|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-f-6|Listing F.6 — Querying a local Ollama model]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-f2e6badca1a7|Raschka · Common approaches to model evaluation (PDF 402–421)]]
