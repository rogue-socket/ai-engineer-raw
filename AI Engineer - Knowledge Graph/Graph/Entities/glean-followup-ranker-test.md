---
type: kg-entity
kg_id: glean-followup-ranker-test
entity_kind: experiment
aliases: ["Glean follow-up ranker comparison"]
tags: ["kg/experiment", "topic/verification", "topic/search-recommendations"]
---
# Glean follow-up ranker comparison

Ranking generated suggestions under an explicit latency budget and output checks.

## Outgoing

- **benchmarked against** [[AI Engineer - Knowledge Graph/Graph/Entities/general-generative-llm|General-purpose generative LLM]] · reported · constraint = Near-identical prompt, programmatic checks for output language and format. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-d9d815774535|Stop Paying LLM Prices for Yes-or-No Answers]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-d2be31975cd6|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 0 invalid outputs · reported · metric = invalid output count · model = Jev · scope = Same guardrail test; total trial count unavailable in the vault passage. · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-d7821d49ef31|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 1.5 seconds · reported · metric = latency target · bound = lower · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-8b5b2f28dd11|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 10 suggestion sources · reported · metric = number of sources · bound = lower · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-4f5d7ac13580|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 15 suggestion sources · reported · metric = number of sources · bound = upper · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-b5958869ff56|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 2 seconds · reported · metric = latency target · bound = upper · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-7d78bde9069e|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 90 percent · reported · metric = requests meeting target · model = general LLM · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-fe72ae86c38e|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 90 percent · reported · metric = valid output · model = general LLM · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-715da794a3ce|Stop Paying LLM Prices for Yes-or-No Answers]]
- **has value** 99.2 percent · reported · metric = requests meeting target · model = Jev · [[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models#^a-46dff9a742a5|Stop Paying LLM Prices for Yes-or-No Answers]]
