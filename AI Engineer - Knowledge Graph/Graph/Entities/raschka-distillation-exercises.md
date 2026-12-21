---
type: kg-entity
kg_id: raschka-distillation-exercises
entity_kind: task
aliases: ["Reasoning distillation exercises"]
tags: ["kg/task", "topic/post-training"]
---
# Reasoning distillation exercises

Check train/validation length distributions and evaluate distillation without reasoning delimiters.

## Outgoing

- **has value** Compare filtered partition lengths: train mean 1180 tokens vs held-out validation 1106. Plot normalized length histograms with common bins (64-token increment), so the much smaller validation partition can be compared. · description · solution = 8.1 · figure = B.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-45703349995c|Raschka · Exercise solutions (PDF 339–360)]]
- **has value** Compare training and validation sequence lengths and repeat distillation with reasoning delimiter option disabled, comparing validation loss and math accuracy. · description · exercises = 8.1–8.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-7c53e07c1703|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
