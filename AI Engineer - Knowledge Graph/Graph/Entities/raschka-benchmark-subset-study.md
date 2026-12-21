---
type: kg-entity
kg_id: raschka-benchmark-subset-study
entity_kind: experiment
aliases: ["MATH-500 subset and prompt sensitivity"]
tags: ["kg/experiment", "topic/evaluation", "topic/context-engineering"]
---
# MATH-500 subset and prompt sensitivity

Compare results across dataset sample sizes, different data and prompt templates.

## Outgoing

- **has value** Table B.2 CUDA on n=10,50,100,500: base [30,34,27,15.3]%, reasoning [90,58,56,48.2]%. A different 50-problem dataset gives base 36%, reasoning 80%. Changing the template to ‘Problem:’ with ‘Solve the problem’ yields full-set 31.2% base and 50% reasoning in the reported run, demonstrating subset and prompt sensitivity. · reported · solutions = 3.3–3.4 · table = B.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-9efa5c8d2191|Raschka · Exercise solutions (PDF 339–360)]]
