---
type: kg-entity
kg_id: raschka-evaluation-tiebreak-study
entity_kind: experiment
aliases: ["Self-consistency tiebreak and best-of-N comparison"]
tags: ["kg/experiment", "topic/reasoning-models", "topic/inference-time-scaling", "topic/evaluation"]
---
# Self-consistency tiebreak and best-of-N comparison

Compares first-occurrence, heuristic, and mean logprob selection on MATH-500.

## Outgoing

- **has value** Break ties among modal answers by scoring matching full solutions or take first modal answer. Best-of-N instead keeps the maximum scorer over all candidates. Table B.3 accuracy %, min: baseline sampling+CoT 33.4/129.2; self-consistency n=3 first occurrence 43.2/328.2; heuristic 43.4/326.5; avg logprob 44.8/327.7. Table B.4 best-of-3 heuristic 40.6/327.7; avg logprob 43.2/330.2. Full MATH-500 DGX Spark CUDA. · reported · tables = B.3–B.4 · solutions = 5.1–5.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-f9087c84ccb6|Raschka · Exercise solutions (PDF 339–360)]]
