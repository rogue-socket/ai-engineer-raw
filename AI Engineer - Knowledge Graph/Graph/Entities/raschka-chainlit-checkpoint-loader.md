---
type: kg-entity
kg_id: raschka-chainlit-checkpoint-loader
entity_kind: implementation
aliases: ["load_app_model_and_tokenizer"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# load_app_model_and_tokenizer

Load official Qwen3 or user-specified checkpoint with matching tokenizer.

## Outgoing

- **has value** Choose WHICH_MODEL and device; if CHECKPOINT_PATH is absent delegate to pretrained loader, else load matching tokenizer, initialize Qwen3Model with 0.6B config, load custom PyTorch state_dict and move device. Optional compilation; use base tokenizer for chapter 6 RL checkpoints and reasoning tokenizer for chapter 8 tagged distillation checkpoints. · description · listing = G.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-97db2b0bb24c|Raschka · Building a chat interface (PDF 422–433)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-single-turn-chat|Qwen3 single-turn Chainlit app]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg#^a-53ee983a2b2a|Raschka · Building a chat interface (PDF 422–433)]]
