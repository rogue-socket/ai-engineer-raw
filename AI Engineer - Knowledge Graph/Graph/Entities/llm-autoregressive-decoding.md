---
type: kg-entity
kg_id: llm-autoregressive-decoding
entity_kind: process
aliases: ["Autoregressive LLM decoding"]
tags: ["kg/process", "topic/reasoning-models"]
---
# Autoregressive LLM decoding

Generate tokens sequentially conditioned on the previously available sequence.

## Outgoing

- **has value** Repeatedly predict a new token conditioned on the input and previously generated tokens, append it and use the enlarged sequence for the next prediction. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-c7bf12f4887f|Raschka · Understanding reasoning models (PDF 26–42)]]
- **has value** Text generation runs the input sequence through the model for one next-token score vector at each input position. A sample of six tokens produces a 6×151,936 score matrix (with a batch dimension of 1 in PyTorch). Choose the last position because the model has already observed the earlier prompt tokens. Multi-turn chat feeds dialogue history into the same mechanism. · description · figures = 2.10–2.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-0a9668189103|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has value** The chapter’s diagram proceeds bottom-up from user text through input preparation, pretrained LLM, and output processing to final text. The base model has only been pretrained but already exhibits basic instruction-following ability. · description · figure = 2.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-635d470ae972|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-logits|LLM logits]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-b7470095749b|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-tokenizer|LLM tokenizer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-4d5eef81fa97|Raschka · Understanding reasoning models (PDF 26–42)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-kv-cache|Key-value cache]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-d0fa271a9341|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pytorch-model-compilation|PyTorch model compilation]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-22c2ef482c16|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
