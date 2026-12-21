---
type: kg-entity
kg_id: raschka-load-model-and-tokenizer
entity_kind: implementation
aliases: ["load_model_and_tokenizer"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# load_model_and_tokenizer

Load the base or official reasoning Qwen3 variant with appropriate tokenizer options.

## Outgoing

- **has value** Select base or reasoning weights and tokenizer configuration. The official reasoning variant enables apply_chat_template, add_generation_prompt and add_thinking. Reject unknown variants, construct the checkpoint architecture, load pretrained weights and place on the selected device. · description · listing = 3.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-bb8b60364397|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-d352c4da450c|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-reasoning|Qwen3 0.6B official reasoning variant]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-d7cce9b50a3c|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-load-model|Load the model for evaluation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-b720ac28aefa|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-1|Listing 3.1 — Loading a pretrained model]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-de98a0db6659|Raschka · Evaluating reasoning models (PDF 82–118)]]
