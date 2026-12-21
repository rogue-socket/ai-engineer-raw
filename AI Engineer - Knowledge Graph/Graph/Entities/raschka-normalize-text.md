---
type: kg-entity
kg_id: raschka-normalize-text
entity_kind: implementation
aliases: ["normalize_text"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# normalize_text

Canonicalize LaTeX and numeric text for mathematical equivalence checking.

## Outgoing

- **has value** Convert alternatives such as \dfrac, \tfrac, grouped parentheses, spacing commands, multiplication symbols, text wrappers, math delimiters, radicals, fractions, superscripts, exponents, mixed numbers, thousands separators, braces and case into calculator-style text. The examples map \dfrac{14}{3} to (14)/(3). · description · listing = 3.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-68a6782391c4|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-normalize|Normalize answer representations]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-ed80d4e11693|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grade-answer|grade_answer]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-53cba08f6a66|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-6|Listing 3.6 — Normalizing extracted answers]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-269f671bcd46|Raschka · Evaluating reasoning models (PDF 82–118)]]
