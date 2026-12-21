---
type: kg-entity
kg_id: raschka-sympy-parser
entity_kind: implementation
aliases: ["sympy_parser"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# sympy_parser

Parse normalized candidate expressions with SymPy and handle invalid inputs.

## Outgoing

- **has value** Reject None or expression length >2000. Parse with standard transformations, implicit multiplication and evaluation, returning None on the listed invalid-expression exceptions. Parsing normalized \dfrac{14}{3} and 28/6 both yields rational 14/3. · description · listing = 3.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-77b50a6a7c2d|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-equality-check|equality_check]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-26e4ea4ec046|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-7|Listing 3.7 — Using the SymPy parser for a mathematical equality check]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-3f600da04fbd|Raschka · Evaluating reasoning models (PDF 82–118)]]
