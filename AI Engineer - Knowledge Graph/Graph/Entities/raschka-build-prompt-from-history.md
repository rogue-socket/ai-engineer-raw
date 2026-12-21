---
type: kg-entity
kg_id: raschka-build-prompt-from-history
entity_kind: implementation
aliases: ["build_prompt_from_history"]
tags: ["kg/implementation", "topic/context-engineering"]
---
# build_prompt_from_history

Serialize role/content history into chat markers and append the assistant generation header.

## Outgoing

- **has value** Serialize each message as im_start, role, newline, content, im_end, newline; append optional assistant header. Example system instruction, math question and response, follow-up question now become one prompt. · description · listing = G.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-bb8b7d0b0ef3|Raschka · Building a chat interface (PDF 422–433)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-multi-turn-chat|Qwen3 multi-turn Chainlit app]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-20137ccd4dde|Raschka · Building a chat interface (PDF 422–433)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-3|Listing G.3 — Building a prompt from conversation history]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-8c14f8da6e98|Raschka · Building a chat interface (PDF 422–433)]]
