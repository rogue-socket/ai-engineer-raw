---
type: kg-entity
kg_id: raschka-generate-text-flex
entity_kind: implementation
aliases: ["generate_text_stream_concat_flex"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# generate_text_stream_concat_flex

A text-generation wrapper accepting a pluggable generation function and keyword options.

## Outgoing

- **has value** Reuse the base model loader on CPU, encode the question and pass the chosen generate_func plus decoding options through **generate_kwargs. Return the concatenated output. The unmodified greedy generation answers the sample equation incorrectly; solving (3x−9)/2=x+37 gives x=83. · description · listings = 4.1–4.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-5a704955c975|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-text-stream-concat|generate_text_stream_concat]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-edf14eae44e5|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-4-2|Listing 4.2 — Modified generate_text_stream_concat function]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-a4f374a423c2|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
