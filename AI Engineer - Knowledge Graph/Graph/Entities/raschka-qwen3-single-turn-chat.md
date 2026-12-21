---
type: kg-entity
kg_id: raschka-qwen3-single-turn-chat
entity_kind: implementation
aliases: ["Qwen3 single-turn Chainlit app"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# Qwen3 single-turn Chainlit app

Serve Qwen3 streaming inference independently for each user message.

## Outgoing

- **has value** Initialize session history in on_chat_start, then on_message use only message.content as model input. Tokenize, stream decoded generated tokens into Chainlit message, submit; browser transcript can show previous turns but generation sees only current prompt. Default reasoning model, maximum 38912 new tokens and optional local checkpoint. Launch local server typically localhost:8000. · description · listing = G.2 · figure = G.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-dcafacd5cfdf|Raschka · Building a chat interface (PDF 422–433)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/chainlit|Chainlit]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-7d21fdddc2c3|Raschka · Building a chat interface (PDF 422–433)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-chainlit-checkpoint-loader|load_app_model_and_tokenizer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-53ee983a2b2a|Raschka · Building a chat interface (PDF 422–433)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-2|Listing G.2 — Chainlit script for single-turn queries]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-e6b1e5bdc527|Raschka · Building a chat interface (PDF 422–433)]]
