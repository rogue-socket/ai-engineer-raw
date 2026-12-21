---
type: kg-entity
kg_id: raschka-self-refinement-experiment
entity_kind: experiment
aliases: ["MATH-500 self-refinement comparison"]
tags: ["kg/experiment", "topic/reasoning-models", "topic/inference-time-scaling", "topic/evaluation"]
---
# MATH-500 self-refinement comparison

Compare scorer conditions, model variants, and refinement rounds on MATH-500.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-average-answer-logprob|Mean conditional answer log probability]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-400f46c02442|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-heuristic-response-score|Heuristic response scoring]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-68e737076654|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-self-refinement|Self-refinement]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-95f60c5d0ae8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-0ef2a19d2271|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-reasoning|Qwen3 0.6B official reasoning variant]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-b22dab018c7e|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **has value** Table 5.1 accuracy %, runtime minutes, MATH-500 on DGX Spark CUDA. Base baseline (15.2,10.1); none 1 iteration (25,84.8), 2 (22,165.4); heuristic 1 (21.6,84.7), 2 (20.8,151.4); avg logprob 1 (21.4,85.3), 2 (22,165.3). Reasoning baseline (48.2,182.1); 1 iteration none (56.6,498.8), heuristic (57.8,498.6), logprob (48.4,499.7). Scorers can favor incorrect revisions; self-consistency outperformed self-refinement for this small model and task in these experiments. The chapter describes external-model critics as another approach, citing DeepSeekMath-V2. · reported · table = 5.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-22961f5b47a8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
