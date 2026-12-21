---
type: kg-source
kg_id: sen-swiggy-slm-search
document_key: "aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search"
raw_sha256: 5b17a2168361f042fa786ab25a4fcb07851cba2418c16e0aaf880e272d956ca9
summary_sha256: 91e18907bafa7f7216001fe5c7955a52e2409bbb2880e85e31380a1415a77849
source_kind: article
tags: ["kg/source", "source/article", "topic/search-recommendations", "topic/post-training", "topic/evaluation"]
source_url: "https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search"
published: "2026-11-24"
---
# How Swiggy Uses SLMs to Improve Search

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Raw note]] · [[AI Engineer - Structured/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Structured note]]

[Published source](https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/gaurav-sen|Gaurav Sen]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-slm-article|How Swiggy Uses SLMs to Improve Search]] · reported · revision = Updated 2026-11-27. Source synthesizes Swiggy engineering work. · [[#Evidence r02|r02]] ^a-81f9be064e5a
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy|Swiggy]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search|Swiggy food search]] · reported · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r16|r16]] [[#Evidence s01|s01]] ^a-1122a73f15c0
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search|Swiggy food search]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/lexical-food-search|Literal food-name search]] · reported · scope = Retained for exact dish terms. · [[#Evidence r04|r04]] ^a-c430c2ce2c4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search|Swiggy food search]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-search|Semantic search]] · reported · scope = Compositional dietary and intent queries with little token overlap. · [[#Evidence r03|r03]] [[#Evidence r05|r05]] ^a-907afa29c217
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search|Swiggy food search]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-serving-latency-budget|Swiggy food search latency budget]] · requirement · hardware = Existing CPU servers. · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence s01|s01]] ^a-2107ba358e52
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mpnet-base-v2|all-mpnet-base-v2]] · reported · [[#Evidence r06|r06]] ^a-38268d2ba102
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/minilm-l6-v2|all-MiniLM-L6-v2]] · reported · [[#Evidence r06|r06]] ^a-ca20038362c2
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-embedding-model|Swiggy fine-tuned food embedding model]] · reported · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r16|r16]] ^a-f3f9bb609c7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search|Swiggy food search]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-embedding-model|Swiggy fine-tuned food embedding model]] · reported · [[#Evidence r03|r03]] [[#Evidence r09|r09]] ^a-cd33acbf9fed
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-order-history-docs|Swiggy query-to-order documents]] · reported · [[#Evidence r07|r07]] ^a-ae07ae2363cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/tsdae|Transformer-based sequential denoising autoencoder]] · reported · supervision = Derived from order events with no hand labeling. · noise = Delete or swap words before reconstruction. · [[#Evidence r07|r07]] ^a-2b421eb4dc8b
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-relative-dish-similarity|Swiggy dish similarity gap example]] · reported · [[#Evidence r07|r07]] ^a-6af06378db48
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curated-query-pairs|Swiggy curated query–dish pairs]] · reported · attributes = Cuisine, ingredient and preparation style; LLM-enriched and human-verified. · [[#Evidence r08|r08]] ^a-3e8bc7f1c85a
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curated-query-pairs|Swiggy curated query–dish pairs]] · reported · [[#Evidence r08|r08]] ^a-8a95242ae594
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/contrastive-embedding-learning|Contrastive embedding training]] · reported · [[#Evidence r08|r08]] ^a-b51f80f77883
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curated-query-pairs|Swiggy curated query–dish pairs]] · reported · scope = Fresh misses are labeled and returned to training. · [[#Evidence r08|r08]] ^a-796782866960
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-post-gym-comparison|Swiggy post-gym query comparison]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search|Swiggy food search]] · illustration · before = Generic meals. · after = Weight-loss smoothie, fig shake and whey protein. · [[#Evidence r09|r09]] ^a-2ea155ccea56
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-embedding-model|Swiggy fine-tuned food embedding model]] · reported · [[#Evidence r10|r10]] [[#Evidence r12|r12]] ^a-0ca1576bbb65
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **benchmarked against** [[AI Engineer - Knowledge Graph/Graph/Entities/bm25|BM25]] · reported · [[#Evidence r12|r12]] ^a-421774bb2d1a
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/precision-at-one|Precision at one]] · definition · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-8b9291773fe2
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/precision-at-five|Precision at five]] · definition · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-6a2374116637
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/mean-average-precision|Mean average precision]] · definition · [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] ^a-003afc36d022
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-sparse-food-slice|Swiggy sparse-history evaluation slice]] · reported · [[#Evidence r14|r14]] ^a-3357ab89db44
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] · reported · criterion = Combining stages gives stronger MAP. Stage 2 alone can place more relevant results first. · [[#Evidence r13|r13]] ^a-a251c8b2a8db
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-c35f5faabd59
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-b2c54455e0e9
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-460460a7aeaa
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-8ee6e6ed08da
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-f76c13d5fa01
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-d423557efa8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[#Evidence r08|r08]] ^a-aa3c665efeef
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · condition = Live misses are selected for additional human-verified pairs. · [[#Evidence r08|r08]] ^a-2d32c3ee2120
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-serving-latency-budget|Swiggy food search latency budget]] **has value** 100 milliseconds · reported · metric = per-query serving budget · execution = CPU · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-d6809a4ce642
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-order-history-docs|Swiggy query-to-order documents]] **has value** 996000 events · reported · metric = training document source events · [[#Evidence r07|r07]] ^a-c02ed0dbdb2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curated-query-pairs|Swiggy curated query–dish pairs]] **has value** 300000 pairs · reported · metric = training pairs · comparison = at least · [[#Evidence r08|r08]] ^a-031f488ab1b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-relative-dish-similarity|Swiggy dish similarity gap example]] **has value** 0.11 similarity units · reported · metric = dosa–idli vs dosa–burger gap · stage = before domain adaptation · [[#Evidence r07|r07]] ^a-1f3790fe5d55
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-relative-dish-similarity|Swiggy dish similarity gap example]] **has value** 0.3 similarity units · reported · metric = dosa–idli vs dosa–burger gap · stage = after domain adaptation · [[#Evidence r07|r07]] ^a-612849bda40d
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 5000 queries · reported · metric = human-labeled query test size · comparison = at least · [[#Evidence r10|r10]] ^a-a4e6832c1cbd
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 20 cuisines · reported · metric = cuisine coverage · [[#Evidence r10|r10]] ^a-d14c041b99a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 10 dietary preferences · reported · metric = diet coverage · comparison = at least · [[#Evidence r10|r10]] ^a-908e039d14e9
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 370000 catalog items · reported · metric = serviceable catalog size · [[#Evidence r12|r12]] ^a-40ea8bfa523e
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.95 fraction · reported · metric = mean average precision · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = both training stages · [[#Evidence r12|r12]] ^a-042c39abe35e
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.93 fraction · reported · metric = precision at one · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = both training stages · [[#Evidence r12|r12]] ^a-4c2f565271ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.89 fraction · reported · metric = precision at five · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = both training stages · [[#Evidence r12|r12]] ^a-7001c6601101
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.82 fraction · reported · metric = mean average precision · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = pretrained model · [[#Evidence r12|r12]] ^a-5553465dcda0
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.78 fraction · reported · metric = precision at one · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = pretrained model · [[#Evidence r12|r12]] ^a-bf62c7a88149
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.75 fraction · reported · metric = precision at five · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = pretrained model · [[#Evidence r12|r12]] ^a-32ba917c64fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.61 fraction · reported · metric = mean average precision · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = BM25 · [[#Evidence r12|r12]] ^a-118c5c0bb395
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.39 fraction · reported · metric = precision at one · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = BM25 · [[#Evidence r12|r12]] ^a-d3c8ff9cbfaf
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.5 fraction · reported · metric = precision at five · scope = Offline food retrieval over the serviceable catalog; dishes judged manually. · cohort = BM25 · [[#Evidence r12|r12]] ^a-7d25c09f1384
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.98 fraction · reported · metric = precision at one · cohort = stage 2 only · caveat = MAP lower than both-stage model. · [[#Evidence r13|r13]] ^a-c0b3be639137
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search-offline-test|Swiggy food search offline comparison]] **has value** 0.95 fraction · reported · metric = mean average precision · cohort = both training stages · slice = sparse dish history · [[#Evidence r14|r14]] ^a-33444f58dccd
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy|Swiggy]] **has value** 260000 restaurants · reported · metric = market coverage · comparison = more than · [[#Evidence r03|r03]] ^a-57e769585623
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy|Swiggy]] **has value** 750 cities · reported · metric = market coverage · comparison = at least · [[#Evidence r03|r03]] ^a-8843a4d38976
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy|Swiggy]] **has value** 20000000 monthly customers · reported · metric = platform use · approximate = True · [[#Evidence r03|r03]] ^a-e138ddb19545

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-81f9be064e5a|a-81f9be064e5a]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-1122a73f15c0|a-1122a73f15c0]] [[#^a-907afa29c217|a-907afa29c217]] [[#^a-2107ba358e52|a-2107ba358e52]] [[#^a-cd33acbf9fed|a-cd33acbf9fed]] [[#^a-d6809a4ce642|a-d6809a4ce642]] [[#^a-57e769585623|a-57e769585623]] [[#^a-8843a4d38976|a-8843a4d38976]] [[#^a-e138ddb19545|a-e138ddb19545]]
- r04 · Raw 11–11 · 1. Why Text Search Falls Short, and Why Not an LLM · [[#Evidence r04|evidence]] for [[#^a-1122a73f15c0|a-1122a73f15c0]] [[#^a-c430c2ce2c4b|a-c430c2ce2c4b]]
- r05 · Raw 13–13 · 1. Why Text Search Falls Short, and Why Not an LLM · [[#Evidence r05|evidence]] for [[#^a-907afa29c217|a-907afa29c217]]
- r06 · Raw 15–15 · 1. Why Text Search Falls Short, and Why Not an LLM · [[#Evidence r06|evidence]] for [[#^a-2107ba358e52|a-2107ba358e52]] [[#^a-38268d2ba102|a-38268d2ba102]] [[#^a-ca20038362c2|a-ca20038362c2]] [[#^a-d6809a4ce642|a-d6809a4ce642]]
- r07 · Raw 20–20 · 2. The Two-Stage Fine-Tuning Pipeline · [[#Evidence r07|evidence]] for [[#^a-f3f9bb609c7b|a-f3f9bb609c7b]] [[#^a-ae07ae2363cb|a-ae07ae2363cb]] [[#^a-2b421eb4dc8b|a-2b421eb4dc8b]] [[#^a-6af06378db48|a-6af06378db48]] [[#^a-c35f5faabd59|a-c35f5faabd59]] [[#^a-b2c54455e0e9|a-b2c54455e0e9]] [[#^a-460460a7aeaa|a-460460a7aeaa]] [[#^a-8ee6e6ed08da|a-8ee6e6ed08da]] [[#^a-f76c13d5fa01|a-f76c13d5fa01]] [[#^a-d423557efa8d|a-d423557efa8d]] [[#^a-c02ed0dbdb2d|a-c02ed0dbdb2d]] [[#^a-1f3790fe5d55|a-1f3790fe5d55]] [[#^a-612849bda40d|a-612849bda40d]]
- r08 · Raw 22–22 · 2. The Two-Stage Fine-Tuning Pipeline · [[#Evidence r08|evidence]] for [[#^a-f3f9bb609c7b|a-f3f9bb609c7b]] [[#^a-3e8bc7f1c85a|a-3e8bc7f1c85a]] [[#^a-8a95242ae594|a-8a95242ae594]] [[#^a-b51f80f77883|a-b51f80f77883]] [[#^a-796782866960|a-796782866960]] [[#^a-c35f5faabd59|a-c35f5faabd59]] [[#^a-b2c54455e0e9|a-b2c54455e0e9]] [[#^a-460460a7aeaa|a-460460a7aeaa]] [[#^a-8ee6e6ed08da|a-8ee6e6ed08da]] [[#^a-f76c13d5fa01|a-f76c13d5fa01]] [[#^a-d423557efa8d|a-d423557efa8d]] [[#^a-aa3c665efeef|a-aa3c665efeef]] [[#^a-2d32c3ee2120|a-2d32c3ee2120]] [[#^a-031f488ab1b0|a-031f488ab1b0]]
- r09 · Raw 24–24 · 2. The Two-Stage Fine-Tuning Pipeline · [[#Evidence r09|evidence]] for [[#^a-cd33acbf9fed|a-cd33acbf9fed]] [[#^a-2ea155ccea56|a-2ea155ccea56]]
- r10 · Raw 29–29 · 3. Evaluation Methodology & Results · [[#Evidence r10|evidence]] for [[#^a-0ca1576bbb65|a-0ca1576bbb65]] [[#^a-a4e6832c1cbd|a-a4e6832c1cbd]] [[#^a-d14c041b99a7|a-d14c041b99a7]] [[#^a-908e039d14e9|a-908e039d14e9]]
- r11 · Raw 31–31 · 3. Evaluation Methodology & Results · [[#Evidence r11|evidence]] for [[#^a-8b9291773fe2|a-8b9291773fe2]] [[#^a-6a2374116637|a-6a2374116637]] [[#^a-003afc36d022|a-003afc36d022]]
- r12 · Raw 33–33 · 3. Evaluation Methodology & Results · [[#Evidence r12|evidence]] for [[#^a-0ca1576bbb65|a-0ca1576bbb65]] [[#^a-421774bb2d1a|a-421774bb2d1a]] [[#^a-8b9291773fe2|a-8b9291773fe2]] [[#^a-6a2374116637|a-6a2374116637]] [[#^a-003afc36d022|a-003afc36d022]] [[#^a-40ea8bfa523e|a-40ea8bfa523e]] [[#^a-042c39abe35e|a-042c39abe35e]] [[#^a-4c2f565271ad|a-4c2f565271ad]] [[#^a-7001c6601101|a-7001c6601101]] [[#^a-5553465dcda0|a-5553465dcda0]] [[#^a-bf62c7a88149|a-bf62c7a88149]] [[#^a-32ba917c64fe|a-32ba917c64fe]] [[#^a-118c5c0bb395|a-118c5c0bb395]] [[#^a-d3c8ff9cbfaf|a-d3c8ff9cbfaf]] [[#^a-7d25c09f1384|a-7d25c09f1384]]
- r13 · Raw 35–35 · 3. Evaluation Methodology & Results · [[#Evidence r13|evidence]] for [[#^a-003afc36d022|a-003afc36d022]] [[#^a-a251c8b2a8db|a-a251c8b2a8db]] [[#^a-c0b3be639137|a-c0b3be639137]]
- r14 · Raw 37–37 · 3. Evaluation Methodology & Results · [[#Evidence r14|evidence]] for [[#^a-003afc36d022|a-003afc36d022]] [[#^a-3357ab89db44|a-3357ab89db44]] [[#^a-33444f58dccd|a-33444f58dccd]]
- r15 · Raw 40–40 · 3. Evaluation Methodology & Results · metadata · Vault classification and direct source link.
- r16 · Raw 42–42 · 3. Evaluation Methodology & Results · [[#Evidence r16|evidence]] for [[#^a-1122a73f15c0|a-1122a73f15c0]] [[#^a-f3f9bb609c7b|a-f3f9bb609c7b]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-1122a73f15c0|a-1122a73f15c0]] [[#^a-2107ba358e52|a-2107ba358e52]]
- s02 · Structured 17–17 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 23–23 · Knowledge graph · navigation · Section labels and topic links.
- s06 · Structured 24–24 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **How Swiggy Uses SLMs to Improve Search — AI Engineering Case Study #2** (`[https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search](https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search)`), written by **Gaurav Sen**, published on **2026-11-24** (updated 2026-11-27) on **aiengg.dev**, focusing on small language models, embedding-based search, two-stage fine-tuning pipelines, and rigorous offline evaluation methodology—synthesized from Swiggy's own published engineering work (cited in full at the end of the article).

### Evidence r03

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · High-Level Overview · lines 7–7

> Swiggy—serving food from over 2.6 lakh restaurants across 750+ Indian cities to ~20 million monthly customers—needed search that understands *meaning*, not just matching words, because many real queries mix a dish, a diet, and intent in ways plain text search can't resolve (e.g., "Karnataka famous sweets" shares no words with its correct answers, Mysore Pak and Chandrahara). The constraint: each query had only **100 milliseconds** to resolve, on Swiggy's existing **CPU servers**, ruling out an LLM. The article walks through how Swiggy instead fine-tuned a **small language model (SLM)** in two stages to turn queries and dishes into embeddings, and how they measured the resulting gain in search relevance.

### Evidence r04

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 1. Why Text Search Falls Short, and Why Not an LLM · lines 11–11

> - **Where plain string matching still works:** Swiggy kept classic string matching for literal dish names (e.g., "Biryani"), since that case is already well-served (*"1. What a text search can't find"*).

### Evidence r05

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 1. Why Text Search Falls Short, and Why Not an LLM · lines 13–13

> - **Where it breaks:** Queries that mix a dish, diet, and mood/context (e.g., "I want to have a local delicacy," "Zero calorie ice cream," "healthy snacks for binge watch") require matching on *meaning*, since the correct dishes often share zero vocabulary with the query itself (*"1. What a text search can't find"*).

### Evidence r06

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 1. Why Text Search Falls Short, and Why Not an LLM · lines 15–15

> - **Why not an LLM for this step:** An LLM could answer these queries, but fine-tuning one is expensive and inference is too slow to fit the 100ms-on-CPU budget—so Swiggy started from the smallest open embedding models that already did well at semantic search (`all-mpnet-base-v2`, `all-MiniLM-L6-v2`) and fine-tuned those instead (*"2. Why a small model"*).

### Evidence r07

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 2. The Two-Stage Fine-Tuning Pipeline · lines 20–20

> - **Stage 1 — Learn domain vocabulary from unlabeled order history (TSDAE):** A pre-trained model knows very little about Indian food specifically—which dishes map to which kinds of search intent. Swiggy converted **996,000** past search-to-order events into short documents (e.g., *"Customer searching for 'punjabi curries' bought 'Paneer lababdar'... 'curry' category, 'Punjabi' preparation style"*) and trained the model via **TSDAE** (a denoising auto-encoder): words are deleted/swapped from each document, and the model must reconstruct the original sentence purely from its own embedding. No manual labeling was required for this stage. Result: dishes ordered for similar searches moved closer together in embedding space—e.g., the similarity gap between a dosa–idli pair and a dosa–burger pair grew from 0.11 to 0.30 (*"3. Stage 1: learn from past orders"*).

### Evidence r08

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 2. The Two-Stage Fine-Tuning Pipeline · lines 22–22

> - **Stage 2 — Curated query–dish pairs for hard, rare cases:** Past order history doesn't contain many of the harder query types (dish descriptions, diet terms, regional styles) because customers rarely type them. So the team hand-authored queries per food category, had an LLM fill in each dish's regional cuisine/main ingredient/preparation style, and had people verify every pair—yielding **300,000+** curated query–dish pairs. The model was then trained with a contrastive objective: pull each query's embedding close to its correct dish and away from the other dishes in the same training batch. This stage is kept running continuously: queries the live search serves badly are collected, their correct dishes curated, and fed back in as new training pairs (*"4. Stage 2: curated pairs of a query and a dish"*).

### Evidence r09

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 2. The Two-Stage Fine-Tuning Pipeline · lines 24–24

> - **Concrete before/after example:** For the query *"I just finished gym, show me some good options,"* the pre-trained model's top three results were generic ("Grilled Protein Meal," "Beans Carrot Poriyal," "Homestyle Dal and Rotis"); after both fine-tuning stages, the top three became specifically intent-matched ("Weight Loss smoothie," "Fig shake," "Ultimate Whey Protein") (*"4. Stage 2: curated pairs of a query and a dish"*).

### Evidence r10

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 3. Evaluation Methodology & Results · lines 29–29

> - **Rigorous offline test set:** Swiggy evaluated on 5,000+ queries spanning 20 cuisines and 10+ dietary preferences, with every returned dish for every query manually marked relevant or not (*"5. What Swiggy measured"*).

### Evidence r11

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 3. Evaluation Methodology & Results · lines 31–31

> - **Metrics used:** **P@1** (is the first result relevant?), **P@5** (how many of the top five are relevant?), and **MAP** (scores the full ranked list) (*"5. What Swiggy measured"*).

### Evidence r12

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 3. Evaluation Methodology & Results · lines 33–33

> - **Headline numbers (on 3.7 lakh serviceable items):** The fully fine-tuned model (both stages) scored **0.95 MAP / 0.93 P@1 / 0.89 P@5**, versus **0.82 / 0.78 / 0.75** for the pre-trained base model, versus just **0.61 / 0.39 / 0.50** for **BM25** (classic text search)—meaning plain text search put a relevant dish first only 39% of the time (*"5. What Swiggy measured"*).

### Evidence r13

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 3. Evaluation Methodology & Results · lines 35–35

> - **Why both stages matter, not just Stage 2:** Stage 2 alone actually scored a *higher* P@1 (0.98) but a *lower* overall MAP—without Stage 1's domain grounding, dishes with different names but the same real-world use never moved close together, hurting the rest of the ranked list even when the single top pick looked good. This is a concrete illustration of why breadth-building (Stage 1) and precision-sharpening (Stage 2) are both necessary, not substitutes for each other (*"5. What Swiggy measured"*).

### Evidence r14

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 3. Evaluation Methodology & Results · lines 37–37

> - **Robustness on sparse/long-tail data:** On the roughly one-sixth of dishes with sparse search history, the fine-tuned model still scored 0.95 MAP, while the pre-trained baseline's scores were inconsistent there—evidence the two-stage approach generalizes rather than just memorizing head queries (*"5. What Swiggy measured"*).

### Evidence r16

[[AI Engineer - Raw/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · 3. Evaluation Methodology & Results · lines 42–42

> This article directly covers Swiggy's two-stage small-language-model fine-tuning pipeline for food search (unlabeled-order TSDAE pretraining, then curated contrastive query–dish pairs), the 100ms/CPU latency constraint that ruled out LLMs, and the P@1/P@5/MAP evaluation results proving the approach's gains over both the pre-trained base model and classic BM25 text search.

### Evidence s01

[[AI Engineer - Structured/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|Source note]] · Overview · lines 13–13

> Swiggy—serving food from over 2.6 lakh restaurants across 750+ Indian cities to ~20 million monthly customers—needed search that understands *meaning*, not just matching words, because many real queries mix a dish, a diet, and intent in ways plain text search can't resolve (e.g., "Karnataka famous sweets" shares no words with its correct answers, Mysore Pak and Chandrahara). The constraint: each query had only **100 milliseconds** to resolve, on Swiggy's existing **CPU servers**, ruling out an LLM. The article walks through how Swiggy instead fine-tuned a **small language model (SLM)** in two stages to turn queries and dishes into embeddings, and how they measured the resulting gain in search relevance.

<!-- kg-data
{
  "id": "sen-swiggy-slm-search",
  "raw": "How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg.md",
  "title": "How Swiggy Uses SLMs to Improve Search",
  "source_kind": "article",
  "url": "https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search",
  "published": "2026-11-24",
  "entities": {
    "gaurav-sen": [
      "Gaurav Sen",
      "person",
      "Author of the Swiggy search case study."
    ],
    "swiggy": [
      "Swiggy",
      "organization",
      "Indian food ordering and delivery platform supplying the underlying engineering case."
    ],
    "swiggy-slm-article": [
      "How Swiggy Uses SLMs to Improve Search",
      "artifact",
      "Case study of Swiggy food search, two-stage training, and offline relevance."
    ],
    "swiggy-food-search": [
      "Swiggy food search",
      "implementation",
      "Hybrid search preserves literal matching and uses fine-tuned embedding models for semantic requests."
    ],
    "lexical-food-search": [
      "Literal food-name search",
      "method",
      "Match spelling or words when the query is a recognizable exact dish or term."
    ],
    "swiggy-food-dual-training": [
      "Swiggy two-stage food embedding training",
      "process",
      "Adapt a small embedding model to food vocabulary, then sharpen correspondence on rare curated requests."
    ],
    "swiggy-denoise-order-history": [
      "Adapt model from order history",
      "step",
      "Make documents from query-to-order events and train reconstruction from noisy text."
    ],
    "swiggy-curate-difficult-pairs": [
      "Curate difficult query–dish pairs",
      "step",
      "Author category-based queries, enrich dish properties, and have people verify pairs."
    ],
    "swiggy-contrastive-tune": [
      "Fine-tune against positive dishes and negatives",
      "step",
      "Bring query and correct dish embeddings together and separate in-batch negatives."
    ],
    "swiggy-collect-live-misses": [
      "Collect misses from live food search",
      "step",
      "Record poorly served production queries for new labeled training pairs."
    ],
    "swiggy-order-history-docs": [
      "Swiggy query-to-order documents",
      "dataset",
      "Synthetically composed documents built from historical searches that resulted in orders."
    ],
    "swiggy-curated-query-pairs": [
      "Swiggy curated query–dish pairs",
      "dataset",
      "Human-verified matches for food requests rarely represented in purchase history."
    ],
    "tsdae": [
      "Transformer-based sequential denoising autoencoder",
      "method",
      "Train a sentence embedding to support reconstruction of text from a corrupted input."
    ],
    "contrastive-embedding-learning": [
      "Contrastive embedding training",
      "method",
      "Learn to put an input and its match near each other while separating negatives."
    ],
    "swiggy-food-embedding-model": [
      "Swiggy fine-tuned food embedding model",
      "model",
      "Small semantic encoder trained in domain adaptation and supervised contrastive stages."
    ],
    "mpnet-base-v2": [
      "all-mpnet-base-v2",
      "model",
      "One pretrained compact embedding model Swiggy evaluated."
    ],
    "minilm-l6-v2": [
      "all-MiniLM-L6-v2",
      "model",
      "One pretrained compact embedding model Swiggy evaluated."
    ],
    "swiggy-serving-latency-budget": [
      "Swiggy food search latency budget",
      "rule",
      "Keep retrieval within the stated 100 ms CPU-service constraint."
    ],
    "bm25": [
      "BM25",
      "method",
      "Lexical ranking baseline for the reported food search experiment."
    ],
    "swiggy-food-search-offline-test": [
      "Swiggy food search offline comparison",
      "experiment",
      "Human-rated search test across cuisines and diets on serviceable items."
    ],
    "swiggy-sparse-food-slice": [
      "Swiggy sparse-history evaluation slice",
      "dataset",
      "Dishes with limited historical query evidence in the comparison catalog."
    ],
    "precision-at-one": [
      "Precision at one",
      "metric",
      "Fraction of top-ranked results relevant to the query."
    ],
    "precision-at-five": [
      "Precision at five",
      "metric",
      "Fraction of the five highest ranked items relevant."
    ],
    "mean-average-precision": [
      "Mean average precision",
      "metric",
      "Mean of per-query average precision over evaluation queries."
    ],
    "swiggy-relative-dish-similarity": [
      "Swiggy dish similarity gap example",
      "result",
      "Difference in embedding similarity for dosa–idli compared with dosa–burger before and after domain adaptation."
    ],
    "swiggy-post-gym-comparison": [
      "Swiggy post-gym query comparison",
      "result",
      "Example of result changes between the pretrained and fully adapted food embedding models."
    ]
  },
  "claims": [
    [
      "gaurav-sen",
      "author_of",
      "swiggy-slm-article",
      "reported",
      [
        "r02"
      ],
      {
        "revision": "Updated 2026-11-27. Source synthesizes Swiggy engineering work."
      }
    ],
    [
      "swiggy",
      "uses",
      "swiggy-food-search",
      "reported",
      [
        "r03",
        "r04",
        "r16",
        "s01"
      ]
    ],
    [
      "swiggy-food-search",
      "uses",
      "lexical-food-search",
      "reported",
      [
        "r04"
      ],
      {
        "scope": "Retained for exact dish terms."
      }
    ],
    [
      "swiggy-food-search",
      "uses",
      "semantic-search",
      "reported",
      [
        "r03",
        "r05"
      ],
      {
        "scope": "Compositional dietary and intent queries with little token overlap."
      }
    ],
    [
      "swiggy-food-search",
      "has_constraint",
      "swiggy-serving-latency-budget",
      "requirement",
      [
        "r03",
        "r06",
        "s01"
      ],
      {
        "hardware": "Existing CPU servers."
      }
    ],
    [
      "swiggy-food-dual-training",
      "uses",
      "mpnet-base-v2",
      "reported",
      [
        "r06"
      ]
    ],
    [
      "swiggy-food-dual-training",
      "uses",
      "minilm-l6-v2",
      "reported",
      [
        "r06"
      ]
    ],
    [
      "swiggy-food-dual-training",
      "produces",
      "swiggy-food-embedding-model",
      "reported",
      [
        "r07",
        "r08",
        "r16"
      ]
    ],
    [
      "swiggy-food-search",
      "uses",
      "swiggy-food-embedding-model",
      "reported",
      [
        "r03",
        "r09"
      ]
    ],
    [
      "swiggy-denoise-order-history",
      "consumes",
      "swiggy-order-history-docs",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "swiggy-denoise-order-history",
      "applies",
      "tsdae",
      "reported",
      [
        "r07"
      ],
      {
        "supervision": "Derived from order events with no hand labeling.",
        "noise": "Delete or swap words before reconstruction."
      }
    ],
    [
      "swiggy-denoise-order-history",
      "has_outcome",
      "swiggy-relative-dish-similarity",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "swiggy-curate-difficult-pairs",
      "produces",
      "swiggy-curated-query-pairs",
      "reported",
      [
        "r08"
      ],
      {
        "attributes": "Cuisine, ingredient and preparation style; LLM-enriched and human-verified."
      }
    ],
    [
      "swiggy-contrastive-tune",
      "consumes",
      "swiggy-curated-query-pairs",
      "reported",
      [
        "r08"
      ]
    ],
    [
      "swiggy-contrastive-tune",
      "applies",
      "contrastive-embedding-learning",
      "reported",
      [
        "r08"
      ]
    ],
    [
      "swiggy-collect-live-misses",
      "produces",
      "swiggy-curated-query-pairs",
      "reported",
      [
        "r08"
      ],
      {
        "scope": "Fresh misses are labeled and returned to training."
      }
    ],
    [
      "swiggy-post-gym-comparison",
      "observed_in",
      "swiggy-food-search",
      "illustration",
      [
        "r09"
      ],
      {
        "before": "Generic meals.",
        "after": "Weight-loss smoothie, fig shake and whey protein."
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "evaluates",
      "swiggy-food-embedding-model",
      "reported",
      [
        "r10",
        "r12"
      ]
    ],
    [
      "swiggy-food-search-offline-test",
      "benchmarked_against",
      "bm25",
      "reported",
      [
        "r12"
      ]
    ],
    [
      "swiggy-food-search-offline-test",
      "has_metric",
      "precision-at-one",
      "definition",
      [
        "r11",
        "r12"
      ]
    ],
    [
      "swiggy-food-search-offline-test",
      "has_metric",
      "precision-at-five",
      "definition",
      [
        "r11",
        "r12"
      ]
    ],
    [
      "swiggy-food-search-offline-test",
      "has_metric",
      "mean-average-precision",
      "definition",
      [
        "r11",
        "r12",
        "r13",
        "r14"
      ]
    ],
    [
      "swiggy-food-search-offline-test",
      "uses",
      "swiggy-sparse-food-slice",
      "reported",
      [
        "r14"
      ]
    ],
    [
      "swiggy-contrastive-tune",
      "depends_on",
      "swiggy-denoise-order-history",
      "reported",
      [
        "r13"
      ],
      {
        "criterion": "Combining stages gives stronger MAP. Stage 2 alone can place more relevant results first."
      }
    ],
    [
      "swiggy-food-dual-training",
      "has_step",
      "swiggy-denoise-order-history",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "swiggy-food-dual-training",
      "has_step",
      "swiggy-curate-difficult-pairs",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "swiggy-food-dual-training",
      "has_step",
      "swiggy-contrastive-tune",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "swiggy-food-dual-training",
      "has_step",
      "swiggy-collect-live-misses",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "swiggy-denoise-order-history",
      "precedes",
      "swiggy-contrastive-tune",
      "description",
      [
        "r07",
        "r08"
      ],
      {
        "workflow": "swiggy-food-dual-training"
      }
    ],
    [
      "swiggy-curate-difficult-pairs",
      "precedes",
      "swiggy-contrastive-tune",
      "description",
      [
        "r07",
        "r08"
      ],
      {
        "workflow": "swiggy-food-dual-training"
      }
    ],
    [
      "swiggy-contrastive-tune",
      "precedes",
      "swiggy-collect-live-misses",
      "description",
      [
        "r08"
      ],
      {
        "workflow": "swiggy-food-dual-training"
      }
    ],
    [
      "swiggy-collect-live-misses",
      "repeats",
      "swiggy-curate-difficult-pairs",
      "description",
      [
        "r08"
      ],
      {
        "workflow": "swiggy-food-dual-training",
        "condition": "Live misses are selected for additional human-verified pairs."
      }
    ],
    [
      "swiggy-serving-latency-budget",
      "has_value",
      {
        "value": 100,
        "unit": "milliseconds",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "r06"
      ],
      {
        "metric": "per-query serving budget",
        "execution": "CPU"
      }
    ],
    [
      "swiggy-order-history-docs",
      "has_value",
      {
        "value": 996000,
        "unit": "events",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "training document source events"
      }
    ],
    [
      "swiggy-curated-query-pairs",
      "has_value",
      {
        "value": 300000,
        "unit": "pairs",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "training pairs",
        "comparison": "at least"
      }
    ],
    [
      "swiggy-relative-dish-similarity",
      "has_value",
      {
        "value": 0.11,
        "unit": "similarity units",
        "datatype": "decimal"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "dosa–idli vs dosa–burger gap",
        "stage": "before domain adaptation"
      }
    ],
    [
      "swiggy-relative-dish-similarity",
      "has_value",
      {
        "value": 0.3,
        "unit": "similarity units",
        "datatype": "decimal"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "dosa–idli vs dosa–burger gap",
        "stage": "after domain adaptation"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 5000,
        "unit": "queries",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "human-labeled query test size",
        "comparison": "at least"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 20,
        "unit": "cuisines",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "cuisine coverage"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 10,
        "unit": "dietary preferences",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "diet coverage",
        "comparison": "at least"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 370000,
        "unit": "catalog items",
        "datatype": "integer"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "serviceable catalog size"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.95,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "mean average precision",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "both training stages"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.93,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "precision at one",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "both training stages"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.89,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "precision at five",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "both training stages"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.82,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "mean average precision",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "pretrained model"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.78,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "precision at one",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "pretrained model"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.75,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "precision at five",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "pretrained model"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.61,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "mean average precision",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "BM25"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.39,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "precision at one",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "BM25"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.5,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "precision at five",
        "scope": "Offline food retrieval over the serviceable catalog; dishes judged manually.",
        "cohort": "BM25"
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.98,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "precision at one",
        "cohort": "stage 2 only",
        "caveat": "MAP lower than both-stage model."
      }
    ],
    [
      "swiggy-food-search-offline-test",
      "has_value",
      {
        "value": 0.95,
        "unit": "fraction",
        "datatype": "decimal"
      },
      "reported",
      [
        "r14"
      ],
      {
        "metric": "mean average precision",
        "cohort": "both training stages",
        "slice": "sparse dish history"
      }
    ],
    [
      "swiggy",
      "has_value",
      {
        "value": 260000,
        "unit": "restaurants",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "metric": "market coverage",
        "comparison": "more than"
      }
    ],
    [
      "swiggy",
      "has_value",
      {
        "value": 750,
        "unit": "cities",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "metric": "market coverage",
        "comparison": "at least"
      }
    ],
    [
      "swiggy",
      "has_value",
      {
        "value": 20000000,
        "unit": "monthly customers",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "metric": "platform use",
        "approximate": true
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r15": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s02": [
      "navigation",
      "Section labels and topic links."
    ],
    "s03": [
      "navigation",
      "Section labels and topic links."
    ],
    "s04": [
      "navigation",
      "Section labels and topic links."
    ],
    "s05": [
      "navigation",
      "Section labels and topic links."
    ],
    "s06": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "5b17a2168361f042fa786ab25a4fcb07851cba2418c16e0aaf880e272d956ca9",
  "summary_sha256": "91e18907bafa7f7216001fe5c7955a52e2409bbb2880e85e31380a1415a77849"
}
-->
