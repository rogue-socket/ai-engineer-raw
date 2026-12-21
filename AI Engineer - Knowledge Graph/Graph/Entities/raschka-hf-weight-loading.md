---
type: kg-entity
kg_id: raschka-hf-weight-loading
entity_kind: implementation
aliases: ["Hugging Face checkpoint loading for Qwen3"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# Hugging Face checkpoint loading for Qwen3

Download official safetensors, map names to the custom PyTorch Qwen3 model and load weights.

## Outgoing

- **has value** For official Qwen3 4B-Base, download snapshot to dedicated folder using download_from_huggingface_from_snapshots; support single or sharded safetensors. Create Qwen3Model(QWEN3_CONFIG_4B), map official tensor names via load_hf_weights_into_qwen, transfer to device and set eval. Copy tokenizer.json to tokenizer-base.json if needed, use unwrapped base tokenizer and the same cached text generation. Use the reasoning variant checkpoint and tokenizer with chat template, generation prompt and thinking enabled for reasoning. Same process applies to other supported dense sizes. · description · listings = D.1–D.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-2a707987f6eb|Raschka · Using larger LLMs (PDF 383–389)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-46e67de5ce21|Raschka · Using larger LLMs (PDF 383–389)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-3a240e4bcbee|Raschka · Using larger LLMs (PDF 383–389)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-d-2|Listing D.2 — Loading weights into Qwen3Model]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-c5db2b62a24e|Raschka · Using larger LLMs (PDF 383–389)]]
