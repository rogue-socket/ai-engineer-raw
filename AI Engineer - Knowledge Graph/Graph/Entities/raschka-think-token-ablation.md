---
type: kg-entity
kg_id: raschka-think-token-ablation
entity_kind: experiment
aliases: ["Distillation delimiter ablation"]
tags: ["kg/experiment", "topic/post-training", "topic/evaluation"]
---
# Distillation delimiter ablation

Compare teacher distillation with and without <think> delimiter tags.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-think-tokens|Reasoning delimiter tokens]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-2420aa43c503|Raschka · Exercise solutions (PDF 339–360)]]
- **has value** Train with omitted --use_think_tokens and evaluate with base tokenizer, max generation 4096. Printed Table B.6 without-tag and with-tag accuracy pairs: DeepSeek-R1 epochs 1–3 (31.8,30.6), (31.8,32.4), (30.2,33.6); Qwen3 epochs 1–3 (44.8,45), (39.4,43.8), (39.8,44.2). Note the loss columns in B.6 appear inconsistent with the stated ordering and Table 8.1; the original numbers are retained exactly in the source evidence. Tags mostly improved correctness in these runs. · reported · solution = 8.2 · table = B.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-325f133cce9e|Raschka · Exercise solutions (PDF 339–360)]]
