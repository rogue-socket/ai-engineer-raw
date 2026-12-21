---
type: kg-entity
kg_id: raschka-math-grader-tests
entity_kind: experiment
aliases: ["Math grader test cases"]
tags: ["kg/experiment", "topic/verification"]
---
# Math grader test cases

Tests equivalent expressions, tuples, and counterexamples using the grader.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grade-answer|grade_answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-2ba24b3d6f4c|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **has value** Additional tests compare lists versus tuples, scientific notation, powers, and Unicode minus. The Unicode minus case fails until normalize_text replaces it with ASCII minus. A text-with-answer case needs extract_final_candidate before passing to grader; this correctly isolates the final numeric answer. · description · solution = 3.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-6d9e2c541170|Raschka · Exercise solutions (PDF 339–360)]]
- **has value** The test harness compares predicted booleans with expected results using normalized fractions, radicals, tuple/list cases, decimals and deliberately unequal values, formatting PASS/FAIL in a table. The printed demonstration passes. · reported · listing = 3.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-e18b4df9e3a4|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-11|Listing 3.11 — Test cases and demo function to test the grader]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-db5c87797324|Raschka · Evaluating reasoning models (PDF 82–118)]]
