---
type: kg-entity
kg_id: raschka-evaluate-math500-stream
entity_kind: implementation
aliases: ["evaluate_math500_stream"]
tags: ["kg/implementation", "topic/evaluation"]
---
# evaluate_math500_stream

Evaluate a model sequentially across MATH-500 and write JSONL response records.

## Outgoing

- **has value** The mini demo asks 1/2+1/6 and extracts 1/3, which correctly fails against 2/3. The full pipeline formats each problem, streams answer text, extracts candidate, grades, logs progress and optional ETA, writes per-example JSONL for later inspection, and returns correct count, total and accuracy. · description · listings = 3.14–3.15 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-339e42d64be9|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] · description · variant = evaluate_math500_batched.py · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-ceb2725bbe83|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/math-500|MATH-500]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-e5df4501f66d|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grade-answer|grade_answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-5af8d83e0097|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-evaluate|Evaluate student checkpoints]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-d61b80519d0b|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-aggregate|Record and aggregate benchmark results]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-3ba54dd4fe83|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-15|Listing 3.15 — End-to-end model evaluation pipeline for MATH-500 dataset]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-63db22734866|Raschka · Evaluating reasoning models (PDF 82–118)]]
