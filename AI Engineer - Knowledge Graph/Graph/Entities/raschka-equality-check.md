---
type: kg-entity
kg_id: raschka-equality-check
entity_kind: implementation
aliases: ["equality_check"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# equality_check

Use string equality and SymPy simplification to compare mathematical expressions.

## Outgoing

- **has value** Return true for exact strings; otherwise parse both and test simplify(reference−prediction)==0 with exception handling. Equivalent fractions and decimals match, but a tuple needs component-level treatment. · description · listing = 3.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-9471576185e2|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **has value** String comparison fails for expressions such as 14/3 versus (14)/(3) and 28/6; symbolic normalization and simplification check mathematical equivalence. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-d699d7539670|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sympy-parser|sympy_parser]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-26e4ea4ec046|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-verify|Verify mathematical equivalence]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-0d261711a869|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grade-answer|grade_answer]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-ef389e6378aa|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-8|Listing 3.8 — Equality check function using SymPy]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-f02c376b884a|Raschka · Evaluating reasoning models (PDF 82–118)]]
