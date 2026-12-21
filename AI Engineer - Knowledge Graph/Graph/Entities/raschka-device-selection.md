---
type: kg-entity
kg_id: raschka-device-selection
entity_kind: implementation
aliases: ["get_device"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# get_device

Selects an available PyTorch device and configures supported acceleration.

## Outgoing

- **has value** Check for CUDA/ROCm, Intel XPU or Apple MPS; CPU is the fallback. The listing enables TF32 matrix multiplication for supported CUDA devices when configured, and the chapter allows explicit CPU override for debugging. · description · listing = 2.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-c5a0ef7fe0a0|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-985e02da9edb|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-2-1|Listing 2.1 — Get the device automatically]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-43337bb7bb4e|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
