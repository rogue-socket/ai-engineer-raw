---
type: kg-entity
kg_id: raschka-build-distill-examples
entity_kind: implementation
aliases: ["build_examples"]
tags: ["kg/implementation", "topic/post-training"]
---
# build_examples

Render and tokenize prompts and teacher answers, store full IDs and prompt lengths.

## Outgoing

- **has value** Render every problem, encode prompt, format and encode teacher answer without wrapper, append EOS. Store token_ids and prompt_len, catch malformed records and record skip count. Preprocess once and reuse across epochs, unlike fresh on-policy RL samples. Check decoded examples include prompt chat markers, thinking delimiters and final answer. · description · listing = 8.4 · figure = 8.9 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-06207442ab9d|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-format-distilled-answer|format_distilled_answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-520659e915f2|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-render-math-prompt|render_prompt]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-c06fe0b47cc4|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-tokenize|Build tokenized examples]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-97f43d91e3d7|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-8-4|Listing 8.4 — Building and inspecting tokenized distillation examples]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-2a09f0a3c4b8|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
