---
type: kg-entity
kg_id: raschka-batch-performance
entity_kind: experiment
aliases: ["Batched versus sequential runtime comparison"]
tags: ["kg/experiment", "topic/agent-harnesses"]
---
# Batched versus sequential runtime comparison

Compares runtime and RAM of evaluation, sampling, GRPO rollouts and distillation on the book’s hardware.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-9512bd971dc8|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
- **has value** Table E.1 reports RAM and H100 runtime and DGX Spark runtime (minutes) in that order: evaluate single (1.8 GB,90 min,174 min), batch64 (23.39 GB,16,108); self-consistency single (1.79 GB,252,340), batch3 (2.45 GB,129,243); GRPO single (43.35 GB,68,63), batch4 (44.91 GB,19,23); distill single (8.29 GB,10,32), batch4 (8.34 GB,9,28). The book observes throughput gains with greater RAM and smaller gains on distillation in this comparison. · reported · table = E.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-cbf392455830|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
