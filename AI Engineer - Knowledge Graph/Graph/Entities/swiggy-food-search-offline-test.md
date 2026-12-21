---
type: kg-entity
kg_id: swiggy-food-search-offline-test
entity_kind: experiment
aliases: ["Swiggy food search offline comparison"]
tags: ["kg/experiment", "topic/verification"]
---
# Swiggy food search offline comparison

Human-rated search test across cuisines and diets on serviceable items.

## Outgoing

- **benchmarked against** [[AI Engineer - Knowledge Graph/Graph/Entities/bm25|BM25]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-421774bb2d1a|How Swiggy Uses SLMs to Improve Search]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-embedding-model|Swiggy fine-tuned food embedding model]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-0ca1576bbb65|How Swiggy Uses SLMs to Improve Search]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/mean-average-precision|Mean average precision]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-003afc36d022|How Swiggy Uses SLMs to Improve Search]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/precision-at-five|Precision at five]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-6a2374116637|How Swiggy Uses SLMs to Improve Search]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/precision-at-one|Precision at one]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-8b9291773fe2|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.39 fraction · reported · metric = precision at one · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = BM25 · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-d3c8ff9cbfaf|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.5 fraction · reported · metric = precision at five · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = BM25 · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-7d25c09f1384|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.61 fraction · reported · metric = mean average precision · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = BM25 · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-118c5c0bb395|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.75 fraction · reported · metric = precision at five · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = pretrained model · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-32ba917c64fe|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.78 fraction · reported · metric = precision at one · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = pretrained model · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-bf62c7a88149|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.82 fraction · reported · metric = mean average precision · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = pretrained model · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-5553465dcda0|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.89 fraction · reported · metric = precision at five · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = both training stages · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-7001c6601101|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.93 fraction · reported · metric = precision at one · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = both training stages · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-4c2f565271ad|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.95 fraction · reported · metric = mean average precision · cohort = both training stages · slice = sparse dish history · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-33444f58dccd|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.95 fraction · reported · metric = mean average precision · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = both training stages · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-042c39abe35e|How Swiggy Uses SLMs to Improve Search]]
- **has value** 0.98 fraction · reported · metric = precision at one · cohort = stage 2 only · caveat = MAP lower than both-stage model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-c0b3be639137|How Swiggy Uses SLMs to Improve Search]]
- **has value** 10 dietary preferences · reported · metric = diet coverage · comparison = at least · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-908e039d14e9|How Swiggy Uses SLMs to Improve Search]]
- **has value** 20 cuisines · reported · metric = cuisine coverage · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-d14c041b99a7|How Swiggy Uses SLMs to Improve Search]]
- **has value** 370000 catalog items · reported · metric = serviceable catalog size · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-40ea8bfa523e|How Swiggy Uses SLMs to Improve Search]]
- **has value** 5000 queries · reported · metric = human-labeled query test size · comparison = at least · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-a4e6832c1cbd|How Swiggy Uses SLMs to Improve Search]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-sparse-food-slice|Swiggy sparse-history evaluation slice]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-3357ab89db44|How Swiggy Uses SLMs to Improve Search]]
