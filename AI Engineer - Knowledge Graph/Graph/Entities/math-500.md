---
type: kg-entity
kg_id: math-500
entity_kind: benchmark
aliases: ["MATH-500"]
tags: ["kg/benchmark", "topic/reasoning-models"]
---
# MATH-500

Five hundred curated math problems with reference answers and solutions.

## Outgoing

- **has value** MATH-500 is a curated 500-problem test split from PRM800K and available through Hugging Face. The loader reads a local JSON copy if present or downloads the pinned companion repository copy, optionally saving it. Entries include problem, answer, solution, level, subject and identifiers; grade_answer uses the problem and answer. The example converts (0,3) to polar (3,π/2). · description · listing = 3.12 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-1d9175815f12|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/math-dataset|MATH]] **contains** this entity · description · scope = Later MATH-500 split reported in the book. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appa#^a-2fdb121d8434|Raschka · References and further reading (PDF 330–338)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-dataset|Load MATH-500 data]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-715fe30403cc|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-evaluate-math500-stream|evaluate_math500_stream]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-e5df4501f66d|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-inference-scaling-experiment|MATH-500 inference-time scaling comparison]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-ccb809b25ed5|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math500-baseline|Qwen3 0.6B MATH-500 baseline comparison]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-d2dff37ed7fe|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/step-by-step-verification-paper|Let's Verify Step by Step]] **proposes** this entity · reported · citation = https://arxiv.org/abs/2305.20050 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appa#^a-d437e2ee3884|Raschka · References and further reading (PDF 330–338)]]
