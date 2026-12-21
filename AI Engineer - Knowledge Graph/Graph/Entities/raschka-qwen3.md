---
type: kg-entity
kg_id: raschka-qwen3
entity_kind: implementation
aliases: ["Raschka’s PyTorch Qwen3 implementation"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# Raschka’s PyTorch Qwen3 implementation

Local PyTorch implementation of Qwen3, designed for readable, modifiable reasoning experiments.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-config|QWEN_CONFIG_06_B]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-971ebfb7752e|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-causal-mask|Causal attention mask]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-c89e8944e5e4|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-output-head|Qwen3 output projection]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-8ca9e7a4f52f|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-token-embedding|Qwen3 token embedding]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-c026be727786|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-transformer-block|Qwen3 TransformerBlock]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-dc5cabe4bc10|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-kv-cache|Qwen3 KVCache]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-938ed1a3e473|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rms-normalization|Root mean square normalization (RMSNorm)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-7695134ff87b|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has value** Download the base model weights, instantiate Qwen3Model with QWEN_CONFIG_06_B, load qwen3-0.6B-base.pth using load_state_dict, transfer to the selected device, and inspect the architecture. The model has 151,936-token embedding vocabulary, 1,024 hidden width, 28 transformer blocks with grouped-query attention and feedforward layers, normalization, and an output projection. · description · figure = 2.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-4ccb222be9ce|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has value** Initialize token embeddings, repeated block modules, final RMSNorm and bias-free vocab projection. Register nonpersistent RoPE cos/sin lookup buffers. Without cache, create upper-triangular causal mask; with cache track start/end offsets and slice T×(K+T) mask, broadcast over batch and heads, pass each layer cache and store updates. Reset current_pos to zero for new generation. · description · listing = C.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-e50534229877|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **has value** Instantiate the architecture using supplied config and weights, use base tokenizer and cached streaming helper, then reproduce the earlier text generation example at about 28 tokens/second (1.46 s) on CPU. · reported · scope = Appendix C.9 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-3621220a8410|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-93834bdcbe2f|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-device-selection|get_device]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-985e02da9edb|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-hf-weight-loading|Hugging Face checkpoint loading for Qwen3]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-3a240e4bcbee|Raschka · Using larger LLMs (PDF 383–389)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-inference-speed-experiment|Qwen3 0.6B generation speed comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-8b11a50b1882|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch02|Generating text with a pretrained LLM]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-6f5437132ef8|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-6|Listing C.6 — Main Qwen3Model code]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-d1aecd10e0df|Raschka · Qwen3 LLM source code (PDF 361–382)]]
