---
type: kg-entity
kg_id: raschka-refinement-workflow
entity_kind: process
aliases: ["Iterative self-refinement workflow"]
tags: ["kg/process", "topic/reasoning-models", "topic/inference-time-scaling"]
---
# Iterative self-refinement workflow

Starting draft, critique, revision, comparison, and conditional acceptance.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-accept|Accept qualifying revision]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-6cfa54f0334a|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-critique|Critique current answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-4ad359e5ae41|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-initial|Generate initial draft]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-fb7bf9897d97|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-revise|Revise using critique]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-7501edef4be8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-score|Score and compare drafts]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-282dbb0bd7f2|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **has value** Generate an initial response to the original math prompt; ask a meticulous reviewer to identify logical, missing-step and arithmetic errors and propose a concise repair plan; prompt a revision with question, draft and critique, requesting a final boxed result. The example critique includes a false premise about an incomplete question yet supplies a useful equation correction, and the revision obtains 83. · description · listings = 5.9–5.11 · figure = 5.20 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-fd660123bc91|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
