---
type: kg-entity
kg_id: raschka-rubric-prompt
entity_kind: implementation
aliases: ["rubric_prompt"]
tags: ["kg/implementation", "topic/evaluation", "topic/context-engineering"]
---
# rubric_prompt

Construct a rubric-based judge prompt including original question, reference and candidate response.

## Outgoing

- **has value** Rubric score 1–5 rates task adherence, correctness, completeness and clarity. Provide instruction, ground-truth reference and candidate, end with Evaluation:. In the constrained bird-premise example the judge returns 5 for the candidate's logically valid answer under the stated premise. Apply over a dataset for evaluation. · description · listing = F.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-448a44b5a27b|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge-evaluation|Rubric-based LLM-as-a-judge evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-bd2d2c24a14e|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-f-7|Listing F.7 — Setting up the prompt template including the grading rubric]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-ef0c96531f04|Raschka · Common approaches to model evaluation (PDF 402–421)]]
