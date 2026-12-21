---
type: kg-entity
kg_id: llm-eos-token
entity_kind: concept
aliases: ["End-of-sequence token"]
tags: ["kg/concept", "topic/reasoning-models"]
---
# End-of-sequence token

Special token signaling completion of text generation.

## Outgoing

- **has value** Qwen3 uses <|endoftext|>, ID 151643, exposed as tokenizer.eos_token_id. Passing it to the stream stops the example after the intended answer and prevents unrelated continuation. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-278ba39f3c69|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batch-early-stop|Early-stop batched generation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-5114b3849414|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-text-basic-stream|generate_text_basic_stream]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-cdcb303f7d6d|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
