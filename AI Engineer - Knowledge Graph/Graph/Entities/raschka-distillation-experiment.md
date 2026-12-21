---
type: kg-entity
kg_id: raschka-distillation-experiment
entity_kind: experiment
aliases: ["Qwen3 reasoning distillation teacher comparison"]
tags: ["kg/experiment", "topic/reasoning-models", "topic/post-training", "topic/evaluation"]
---
# Qwen3 reasoning distillation teacher comparison

Compare DeepSeek-R1 and Qwen3 235B-A22B synthetic training targets on Qwen3 0.6B.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1|DeepSeek-R1]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-28588963c8d4|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-235b-a22b|Qwen3 235B-A22B]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-e33f43042300|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distilled-qwen3|Raschka’s distilled Qwen3 0.6B]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-5f36fe2e9746|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has value** Full distill.py run uses max_seq_len=2048, validation_size=25, three epochs, lr 1e−5, think tokens and grad_clip=1.0, reported ~3 h 5 min and 15.02 GB on DGX Spark. Plot per-step train and validation CE; validation drops quickly then flattens. Evaluate checkpoint using reasoning tokenizer and max 4096 new tokens. · reported · listing = 8.15 · figure = 8.17 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-d5346f19fa48|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has value** Table 8.1 final validation loss, accuracy %. Baselines base 15.2% and reasoning 48.2%. DeepSeek-R1 teacher epoch 1 (.5436,30.6), 2 (.5349,32.4), 3 (.5343,33.6); Qwen3 235B-A22B teacher epoch 1 (.4043,45), 2 (.3963,43.8), 3 (.3948,44.2). Same-family teacher targets may better match tokenizer, prompt style and capacity. Lower teacher-imitation loss does not guarantee better held-out correctness. · reported · table = 8.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-3ecc7e26aa2a|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
