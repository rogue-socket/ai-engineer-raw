---
type: kg-entity
kg_id: raschka-generate-text-stream-concat
entity_kind: implementation
aliases: ["generate_text_stream_concat"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# generate_text_stream_concat

Generate tokens with the streaming decoder and concatenate them into a complete string.

## Outgoing

- **has value** Encode prompt, create batched tensor, stream with the cached greedy generator and EOS/max token settings, optionally display decoded tokens, accumulate IDs and return the full decoded response. The example uses a+b=3 and ab=13/6, hence a²+b²=9−2(13/6)=14/3. The base checkpoint can produce chain-of-thought-like answers, plausibly from its pretraining data. · description · listings = 3.2–3.3 · figure = 3.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-fd4bf60da36c|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-text-basic-stream-cache|generate_text_basic_stream_cache]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-cba842673264|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-generate|Generate a candidate answer]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-7f54eb82572e|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-text-flex|generate_text_stream_concat_flex]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-edf14eae44e5|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-3|Listing 3.3 — A wrapper for streamed text generation]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-3d1d186703f7|Raschka · Evaluating reasoning models (PDF 82–118)]]
