---
type: kg-entity
kg_id: raschka-self-refinement-loop
entity_kind: implementation
aliases: ["self_refinement_loop"]
tags: ["kg/implementation", "topic/reasoning-models", "topic/inference-time-scaling"]
---
# self_refinement_loop

Generate an answer, critique it, revise it iteratively, and retain revisions meeting an optional score rule.

## Outgoing

- **has value** Initialize answer and score, run a fixed number of critique and revision rounds, limit critique/response lengths separately, record full and extracted drafts, critiques, scores and acceptance. Accept if revised_score≥current_score; None scoring assigns both 0 and accepts each latest response. Bind model/tokenizer/device with functools.partial for a two-argument average logprob scorer. Defaults include two rounds, response cap 2048, critique cap 256, T=.7 and p=.9. Example scores −.855→−.226 accept corrected answer 83; next −1.320 rejected. · description · listings = 5.12–5.13 · figure = 5.21 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-3863ed47ed2a|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-self-refinement|Self-refinement]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-05a25f37ad18|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-avg-logprob-answer|avg_logprob_answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-2a62fa923c98|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-heuristic-score|heuristic_score]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-ec5921803922|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-5-12|Listing 5.12 — Self-refinement with multiple iterations and scoring support]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-33afb9a21f82|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
