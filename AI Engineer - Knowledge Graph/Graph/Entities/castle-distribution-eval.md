---
type: kg-entity
kg_id: castle-distribution-eval
entity_kind: experiment
aliases: ["CASTLE distribution evaluation"]
tags: ["kg/experiment", "topic/evaluation"]
---
# CASTLE distribution evaluation

Reported comparison of generated and real search queries by text statistics and typed attributes.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/inpars|InPars]] · reported · limitation = Single-document generation and a separate judge add another error source. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-ae9bee34f1d9|CASTLE: Training Natural Language Search Before the First Real Query]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/promptagator|Promptagator]] · reported · limitation = Few-shot diversity does not ensure matching production distribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-d1fc6a7ca07b|CASTLE: Training Natural Language Search Before the First Real Query]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-search-query|Synthetic search query]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-788f2c6eac1b|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-ababd484e46a|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-dcf263137019|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 0.08 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = CASTLE attribute types · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-616e4477e0ea|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 0.09 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = Human survey seeds' attribute types · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-13331e133893|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 0.99 words · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · condition = Unseeded baseline · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-a45da2401001|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 1.01 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = CASTLE overall field distribution relative to observed queries · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-6dfe4255b498|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 2.48 words · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · condition = CASTLE combined prompts · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-7d8f4e613833|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 2.49 words · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · condition = Real users, typically concise 4–8 words · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-e685ad866cce|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 26.2 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = Upper end of prior baselines · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-8b6e61923874|CASTLE: Training Natural Language Search Before the First Real Query]]
- **has value** 9.33 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = Lower end of prior baselines; Promptagator in reported comparison · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-f55d77834d13|CASTLE: Training Natural Language Search Before the First Real Query]]
