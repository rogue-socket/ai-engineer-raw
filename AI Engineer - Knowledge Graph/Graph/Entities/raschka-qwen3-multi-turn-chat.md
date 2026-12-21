---
type: kg-entity
kg_id: raschka-qwen3-multi-turn-chat
entity_kind: implementation
aliases: ["Qwen3 multi-turn Chainlit app"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# Qwen3 multi-turn Chainlit app

Serialize prior dialogue into Qwen3 input and maintain history in the session.

## Outgoing

- **has value** Fetch session history, add user message, build formatted prompt, tokenize/truncate, stream generated reply, append reply and save history. Earlier conversation remains part of future conditioning. Intended for official reasoning variant; single-turn trained distillation and RL checkpoints may perform less reliably on multi-turn prompts. · description · figure = G.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-3b1df22775cc|Raschka · Building a chat interface (PDF 422–433)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/chainlit|Chainlit]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-cd72725aac91|Raschka · Building a chat interface (PDF 422–433)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-conversation-history|Conversation history]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-53e8128afef4|Raschka · Building a chat interface (PDF 422–433)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-build-prompt-from-history|build_prompt_from_history]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-20137ccd4dde|Raschka · Building a chat interface (PDF 422–433)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-trim-input-tensor|trim_input_tensor]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-1fffce5fabe6|Raschka · Building a chat interface (PDF 422–433)]]
