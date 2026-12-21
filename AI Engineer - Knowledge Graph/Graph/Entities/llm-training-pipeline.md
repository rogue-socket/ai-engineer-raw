---
type: kg-entity
kg_id: llm-training-pipeline
entity_kind: process
aliases: ["LLM training pipeline"]
tags: ["kg/process", "topic/post-training"]
---
# LLM training pipeline

Learn language from pretraining and refine behavior through instruction and preference tuning.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-cf368a75d5d5|Raschka · Understanding reasoning models (PDF 26–42)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pretraining|Pretraining]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-a1b31983b6db|Raschka · Understanding reasoning models (PDF 26–42)]]
- **has value** Initialize randomly, pretrain at next-token prediction scale, optionally continue on specialized mid-training data, and post-train for instruction adherence and preference alignment. Figure 1.4 illustrates an unfocused pretrained response becoming a concise requested summary and then a preference-aligned style. A chat interface adds system prompts and multi-turn context management. · description · figures = 1.3–1.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-29527cd84f8c|Raschka · Understanding reasoning models (PDF 26–42)]]
