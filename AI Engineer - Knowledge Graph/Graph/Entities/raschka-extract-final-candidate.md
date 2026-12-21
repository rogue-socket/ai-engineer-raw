---
type: kg-entity
kg_id: raschka-extract-final-candidate
entity_kind: implementation
aliases: ["extract_final_candidate"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# extract_final_candidate

Extract the boxed content or select the last number or whole answer as a fallback.

## Outgoing

- **has value** Strip whitespace and math delimiters from a found box. Otherwise use a regex for signed integers, decimals, fractions and scientific notation. Default number_then_full returns the last number or entire text; number_only returns the last number or empty string; none returns only a box or empty string. Tests cover boxed and unboxed fraction responses. Deterministic extraction is cheaper and reproducible. · description · listing = 3.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-85fc1ec74d83|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-get-last-boxed|get_last_boxed]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-6cdd015f544c|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-extract|Extract a final answer candidate]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-62990d5360da|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-heuristic-score|heuristic_score]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-16c47a52c40c|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-5|Listing 3.5 — Extracting the final answer candidate]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-d413d104f6ca|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reward-rlvr|reward_rlvr]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-6e81fd868c28|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-consistency-vote|self_consistency_vote]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-ada185e48ad4|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
