---
type: kg-source
kg_id: meta-intelligent-delivery
document_key: "engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads"
raw_sha256: e59c0c4b8a5734eb7b4d37695a8226e570c5a6627c0a33f457d0fb856d799148
summary_sha256: fa5a50d68715533386b4b0906cdb6144ac950706b8e65a8e32b1cf270ba5b7c0
source_kind: article
tags: ["kg/source", "source/article", "topic/model-serving", "topic/infrastructure", "topic/evaluation"]
source_url: "https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/"
published: "2026-11-11"
---
# Intelligent Delivery

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Raw note]] · [[AI Engineer - Structured/Intelligent Delivery — Zhaojun Zhang et al., Meta|Structured note]]

[Published source](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/meta|Meta]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-f5fbd13e0b74
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] · reported · [[#Evidence r03|r03]] [[#Evidence r19|r19]] [[#Evidence s01|s01]] ^a-882756d19e22
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-reported-ranking-gain|Meta cumulative ads ranking gain]] · reported · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-c07d9f28aa43
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-marginal-compute-utility|Marginal request compute value]] · description · scope = Estimate varies with surface, intent, candidate quality, and system state, within milliseconds. · [[#Evidence r04|r04]] [[#Evidence r08|r08]] ^a-23dcd00462b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-fleet-constraint|Meta ads fleet and latency constraint]] · description · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence r11|r11]] ^a-f003d93c7cae
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-local-global-allocation-conflict|Local versus global allocation conflict]] · description · [[#Evidence r05|r05]] [[#Evidence r12|r12]] ^a-17602111f0ff
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-marginal-value-drift|Drift in optimal ads allocation]] · description · [[#Evidence r06|r06]] ^a-71ecaf4afaea
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-resource-core-model|Meta Resource Core Model]] · reported · baseline = Hand-written segment rules struggle with nonlinear interactions and growing signals. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-0606ca21d655
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-resource-core-model|Meta Resource Core Model]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-marginal-compute-utility|Marginal request compute value]] · description · specializations = ['outcome', 'compute consumption', 'latency impact'] · [[#Evidence r08|r08]] ^a-65698c6ba072
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-core-model-offline-eval|Meta Resource Core Model offline benchmark]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-resource-core-model|Meta Resource Core Model]] · reported · [[#Evidence r08|r08]] ^a-f769cb99a893
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-region-routing|Meta region traffic routing]] · reported · frequency = Several-minute cycle; targets comparable marginal efficiency. · [[#Evidence r09|r09]] ^a-63641ae72af9
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-hardware-assignment|Meta workload-to-hardware assignment]] · reported · mapping = Retrieval is often memory-bound, ranking compute-bound, serving accelerator-throughput-bound. · [[#Evidence r10|r10]] ^a-79ccdd4bf75b
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-host-slo-allocation|Meta intra-host latency-aware allocation]] · reported · enforcement = Kernel scheduler through application thread pools. · [[#Evidence r11|r11]] ^a-2a5f39f95d3e
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-host-slo-allocation|Meta intra-host latency-aware allocation]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-fleet-constraint|Meta ads fleet and latency constraint]] · description · [[#Evidence r11|r11]] ^a-6b04bbe638e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-region-routing|Meta region traffic routing]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-host-slo-allocation|Meta intra-host latency-aware allocation]] · description · scope = Shifting traffic changes load observed by each host controller. · [[#Evidence r12|r12]] ^a-ac63b7606331
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-end-to-end-closed-loop-test|Meta end-to-end allocation test]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-local-global-allocation-conflict|Local versus global allocation conflict]] · reported · [[#Evidence r12|r12]] ^a-4e6e9727d3a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] · reported · history = Earlier search was slow, tried few knobs, and could not incorporate engineering priors. · [[#Evidence r03|r03]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r19|r19]] [[#Evidence s01|s01]] ^a-8f1e546399dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-monitor|Monitor delivery and gather prior evidence]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · reported · scope = Sources include mechanism code, design docs, and a decade of experiment records. · [[#Evidence r14|r14]] ^a-5e29d7c36c36
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-approval|Obtain engineer approval]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · requirement · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-f7b0bbdcd290
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-agent-adoption|Meta optimization automation share]] · reported · time effect = Most automated mechanism's iteration shortened from months to weeks. · [[#Evidence r15|r15]] [[#Evidence r19|r19]] ^a-a5ab06741251
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-unified-resource-model-proposal|Unified request understanding and serving]] · proposal · unknown = Joint optimization across stages under changing traffic and hard capacity. · [[#Evidence r16|r16]] ^a-5c54a3679991
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-generative-ads-model|Meta Generative Ads Model]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/gpu-ads-allocation-blocks|GPU-scale ads allocation]] · description · scope = Illustrates shift to large GPU-hosted models with different allocation levers. · [[#Evidence r17|r17]] ^a-6fdd6bfc98a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/zhaojun-zhang|Zhaojun Zhang]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-5c7acb6be184
- [[AI Engineer - Knowledge Graph/Graph/Entities/qinwei-zhu|Qinwei Zhu]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-5294d9dbc2b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/gang-li|Gang Li]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-4f6c95078cd6
- [[AI Engineer - Knowledge Graph/Graph/Entities/jianwei-xiao|Jianwei Xiao]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-c4f11b3d4713
- [[AI Engineer - Knowledge Graph/Graph/Entities/yanan-wang|Yanan Wang]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-ef1f801bd00e
- [[AI Engineer - Knowledge Graph/Graph/Entities/hongmei-li|Hongmei Li]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-5fe2702ec49c
- [[AI Engineer - Knowledge Graph/Graph/Entities/deepak-vijaywargi|Deepak Vijaywargi]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-714a4cda4b0f
- [[AI Engineer - Knowledge Graph/Graph/Entities/ke-pan|Ke Pan]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-4e7023bf12a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/li-yu|Li Yu]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] · reported · [[#Evidence r02|r02]] ^a-673d25496744
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-monitor|Monitor delivery and gather prior evidence]] · description · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-720f5c00389c
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-hypothesize|Select high-value allocation hypotheses]] · description · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-b1000fabb07c
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-test|Test candidate allocation mechanisms]] · description · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-fc497854a86e
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-approval|Obtain engineer approval]] · description · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-2b6ecd36faa6
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-deploy|Ship approved allocation change]] · description · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-3686d6de5092
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-monitor|Monitor delivery and gather prior evidence]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-hypothesize|Select high-value allocation hypotheses]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-0211fd08ee51
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-hypothesize|Select high-value allocation hypotheses]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-test|Test candidate allocation mechanisms]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-d07951b1343f
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-test|Test candidate allocation mechanisms]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-approval|Obtain engineer approval]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-6e2752423a49
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-approval|Obtain engineer approval]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-deploy|Ship approved allocation change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] · condition = An engineer explicitly approves the change. · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-2547814d7b0e
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-deploy|Ship approved allocation change]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-allocation-monitor|Monitor delivery and gather prior evidence]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] · condition = The monitored system continues operating after deployment. · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-1a0936b763d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-reported-ranking-gain|Meta cumulative ads ranking gain]] **has value** 10 percent improvement · reported · metric = ads ranking performance · scope = Cumulative Intelligent Delivery effect on top of other advancements since 2017, per Meta. · approximate = True · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-adc5ec952823
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-resource-core-model|Meta Resource Core Model]] **has value** 6000000000 parameters · reported · metric = sparse parameter count · [[#Evidence r08|r08]] ^a-c1641d1afc63
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-resource-core-model|Meta Resource Core Model]] **has value** 20000000 parameters · reported · metric = dense parameter count · [[#Evidence r08|r08]] ^a-7ccba65fd475
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-core-model-offline-eval|Meta Resource Core Model offline benchmark]] **has value** 20 percent improvement · reported · metric = identification of highest-impact ads requests · baseline = Previous production model; offline evaluation. · approximate = True · [[#Evidence r08|r08]] ^a-7f000bd51dc2
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-agent-adoption|Meta optimization automation share]] **has value** 20 percent · reported · metric = share of optimizations with agent contributions · approximate = True · scope = All Intelligent Delivery optimizations, first half of 2026. · [[#Evidence r15|r15]] ^a-4e367deeee8f
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-agent-adoption|Meta optimization automation share]] **has value** 80 percent · reported · metric = share of engineering effort with agent contributions · approximate = True · scope = Most automated mechanism only. · [[#Evidence r15|r15]] ^a-783e1b22abc4

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-f5fbd13e0b74|a-f5fbd13e0b74]] [[#^a-5c7acb6be184|a-5c7acb6be184]] [[#^a-5294d9dbc2b0|a-5294d9dbc2b0]] [[#^a-4f6c95078cd6|a-4f6c95078cd6]] [[#^a-c4f11b3d4713|a-c4f11b3d4713]] [[#^a-ef1f801bd00e|a-ef1f801bd00e]] [[#^a-5fe2702ec49c|a-5fe2702ec49c]] [[#^a-714a4cda4b0f|a-714a4cda4b0f]] [[#^a-4e7023bf12a1|a-4e7023bf12a1]] [[#^a-673d25496744|a-673d25496744]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-882756d19e22|a-882756d19e22]] [[#^a-c07d9f28aa43|a-c07d9f28aa43]] [[#^a-f003d93c7cae|a-f003d93c7cae]] [[#^a-8f1e546399dc|a-8f1e546399dc]] [[#^a-adc5ec952823|a-adc5ec952823]]
- r04 · Raw 11–11 · 1. Why This Is Hard: Three Properties of the Problem · [[#Evidence r04|evidence]] for [[#^a-23dcd00462b8|a-23dcd00462b8]]
- r05 · Raw 13–13 · 1. Why This Is Hard: Three Properties of the Problem · [[#Evidence r05|evidence]] for [[#^a-f003d93c7cae|a-f003d93c7cae]] [[#^a-17602111f0ff|a-17602111f0ff]]
- r06 · Raw 15–15 · 1. Why This Is Hard: Three Properties of the Problem · [[#Evidence r06|evidence]] for [[#^a-71ecaf4afaea|a-71ecaf4afaea]]
- r07 · Raw 20–20 · 2. Capability 1: A Shared ML Intelligence Layer for Compute · [[#Evidence r07|evidence]] for [[#^a-0606ca21d655|a-0606ca21d655]]
- r08 · Raw 22–22 · 2. Capability 1: A Shared ML Intelligence Layer for Compute · [[#Evidence r08|evidence]] for [[#^a-23dcd00462b8|a-23dcd00462b8]] [[#^a-0606ca21d655|a-0606ca21d655]] [[#^a-65698c6ba072|a-65698c6ba072]] [[#^a-f769cb99a893|a-f769cb99a893]] [[#^a-c1641d1afc63|a-c1641d1afc63]] [[#^a-7ccba65fd475|a-7ccba65fd475]] [[#^a-7f000bd51dc2|a-7f000bd51dc2]]
- r09 · Raw 27–27 · 3. Capability 2: A Hierarchy of Allocation Decision Engines · [[#Evidence r09|evidence]] for [[#^a-63641ae72af9|a-63641ae72af9]]
- r10 · Raw 29–29 · 3. Capability 2: A Hierarchy of Allocation Decision Engines · [[#Evidence r10|evidence]] for [[#^a-79ccdd4bf75b|a-79ccdd4bf75b]]
- r11 · Raw 31–31 · 3. Capability 2: A Hierarchy of Allocation Decision Engines · [[#Evidence r11|evidence]] for [[#^a-f003d93c7cae|a-f003d93c7cae]] [[#^a-2a5f39f95d3e|a-2a5f39f95d3e]] [[#^a-6b04bbe638e7|a-6b04bbe638e7]]
- r12 · Raw 33–33 · 3. Capability 2: A Hierarchy of Allocation Decision Engines · [[#Evidence r12|evidence]] for [[#^a-17602111f0ff|a-17602111f0ff]] [[#^a-ac63b7606331|a-ac63b7606331]] [[#^a-4e6e9727d3a2|a-4e6e9727d3a2]]
- r13 · Raw 38–38 · 4. Capability 3: Self-Optimizing Serving via Agentic AI · [[#Evidence r13|evidence]] for [[#^a-8f1e546399dc|a-8f1e546399dc]]
- r14 · Raw 40–40 · 4. Capability 3: Self-Optimizing Serving via Agentic AI · [[#Evidence r14|evidence]] for [[#^a-8f1e546399dc|a-8f1e546399dc]] [[#^a-5e29d7c36c36|a-5e29d7c36c36]] [[#^a-f7b0bbdcd290|a-f7b0bbdcd290]] [[#^a-720f5c00389c|a-720f5c00389c]] [[#^a-b1000fabb07c|a-b1000fabb07c]] [[#^a-fc497854a86e|a-fc497854a86e]] [[#^a-2b6ecd36faa6|a-2b6ecd36faa6]] [[#^a-3686d6de5092|a-3686d6de5092]] [[#^a-0211fd08ee51|a-0211fd08ee51]] [[#^a-d07951b1343f|a-d07951b1343f]] [[#^a-6e2752423a49|a-6e2752423a49]] [[#^a-2547814d7b0e|a-2547814d7b0e]] [[#^a-1a0936b763d4|a-1a0936b763d4]]
- r15 · Raw 42–42 · 4. Capability 3: Self-Optimizing Serving via Agentic AI · [[#Evidence r15|evidence]] for [[#^a-f7b0bbdcd290|a-f7b0bbdcd290]] [[#^a-a5ab06741251|a-a5ab06741251]] [[#^a-720f5c00389c|a-720f5c00389c]] [[#^a-b1000fabb07c|a-b1000fabb07c]] [[#^a-fc497854a86e|a-fc497854a86e]] [[#^a-2b6ecd36faa6|a-2b6ecd36faa6]] [[#^a-3686d6de5092|a-3686d6de5092]] [[#^a-0211fd08ee51|a-0211fd08ee51]] [[#^a-d07951b1343f|a-d07951b1343f]] [[#^a-6e2752423a49|a-6e2752423a49]] [[#^a-2547814d7b0e|a-2547814d7b0e]] [[#^a-1a0936b763d4|a-1a0936b763d4]] [[#^a-4e367deeee8f|a-4e367deeee8f]] [[#^a-783e1b22abc4|a-783e1b22abc4]]
- r16 · Raw 47–47 · 5. What's Next · [[#Evidence r16|evidence]] for [[#^a-5c54a3679991|a-5c54a3679991]]
- r17 · Raw 49–49 · 5. What's Next · [[#Evidence r17|evidence]] for [[#^a-6fdd6bfc98a7|a-6fdd6bfc98a7]]
- r18 · Raw 52–52 · 5. What's Next · metadata · Vault classification and direct source link.
- r19 · Raw 54–54 · 5. What's Next · [[#Evidence r19|evidence]] for [[#^a-882756d19e22|a-882756d19e22]] [[#^a-8f1e546399dc|a-8f1e546399dc]] [[#^a-a5ab06741251|a-a5ab06741251]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-882756d19e22|a-882756d19e22]] [[#^a-c07d9f28aa43|a-c07d9f28aa43]] [[#^a-8f1e546399dc|a-8f1e546399dc]] [[#^a-adc5ec952823|a-adc5ec952823]]
- s02 · Structured 17–17 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 21–21 · Topics covered · navigation · Section labels and topic links.
- s07 · Structured 25–25 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Intelligent Delivery: Making Every Unit of Compute Serve Better Ads** (`[https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)`), written by **Zhaojun Zhang, Qinwei Zhu, Gang Li, Jianwei Xiao, Yanan Wang, Hongmei Li, Deepak Vijaywargi, Ke Pan, and Li Yu**, published on **2026-11-11** on Engineering at Meta, focusing on harnesses/scaffolding, ML systems architecture, and agentic optimization loops for compute allocation at ads-ranking scale.

### Evidence r03

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · High-Level Overview · lines 7–7

> As Meta's ads ranking models grow toward LLM scale faster than serving hardware can keep up, **Intelligent Delivery** is their ML-driven system for deciding where each unit of compute should go to maximize system-wide ad quality under a fixed, heterogeneous serving fleet. It has delivered roughly a **10% cumulative improvement in ads ranking performance** on top of model and system advancements since 2017, through three capabilities: a shared ML layer that predicts the marginal value of compute per request, a hierarchy of allocation decision engines across regions/hardware/host, and—most relevant to agentic engineering—an **agentic optimization loop** that increasingly automates discovering and shipping new allocation mechanisms itself.

### Evidence r04

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 1. Why This Is Hard: Three Properties of the Problem · lines 11–11

> - **Marginal compute impact is heterogeneous and context-dependent:** The same extra unit of compute returns very differently depending on surface, user intent, candidate quality, and system state—requiring a per-request return estimate across a vast decision space, computed within milliseconds (*"The Goal and What Makes It Difficult"*).

### Evidence r05

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 1. Why This Is Hard: Three Properties of the Problem · lines 13–13

> - **Local optimality doesn't imply global optimality:** Ads delivery spans multi-stage ranking, hundreds of models, many hardware generations, and many data centers; resources can't be reliably shifted across these boundaries without adaptive controls that understand the stack's dependencies (*"The Goal and What Makes It Difficult"*).

### Evidence r06

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 1. Why This Is Hard: Three Properties of the Problem · lines 15–15

> - **The optimum keeps moving:** Every new model, hardware generation, or architecture change reshapes the optimization landscape and can invalidate previously optimal allocation decisions, so the system has to adapt continuously just to retain optimality (*"The Goal and What Makes It Difficult"*).

### Evidence r07

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 2. Capability 1: A Shared ML Intelligence Layer for Compute · lines 20–20

> - **From hand-written segment rules to a learned model:** Early approaches grouped requests into coarse segments (by surface, context, ad creative) with engineer-authored allocation policies per group—this didn't scale, since every new signal multiplied the rule count and independent segments couldn't capture nonlinear interactions among thousands of signals (*"1. Request Understanding"*).

### Evidence r08

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 2. Capability 1: A Shared ML Intelligence Layer for Compute · lines 22–22

> - **The Resource Core Model:** A deep learning model (6B sparse parameters, 20M dense parameters) that runs once before candidate retrieval, shared across the whole delivery funnel, using learned embeddings and deep feature interactions to capture request patterns manual segments couldn't. It's then fine-tuned into specialized models predicting outcome, compute consumption, and latency impact per request—together forming a shared ML intelligence layer, achieving ~20% improvement in identifying the highest-impact ad requests in offline benchmarks versus the prior production model (*"1. Request Understanding"*).

### Evidence r09

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 3. Capability 2: A Hierarchy of Allocation Decision Engines · lines 27–27

> - **Region-level routing:** Since traffic and capacity aren't colocated and each region has a different hardware mix and headroom, Meta built real-time infrastructure to dynamically shift traffic between regions on a cycle of minutes, driving every region toward the same marginal efficiency (*"2. Allocation Mechanisms"*).

### Evidence r10

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 3. Capability 2: A Hierarchy of Allocation Decision Engines · lines 29–29

> - **Hardware assignment:** Across CPUs (Intel, AMD, Arm) and accelerators (NVIDIA, AMD, Meta's own MTIA) spanning several generations each, capacity isn't interchangeable—retrieval is memory-bound, ranking is compute-bound, inference is accelerator-throughput-bound. Meta benchmarks measured efficiency per workload-SKU pair and solves an assignment problem routing scarce hardware to the workloads that extract the most useful work from it (*"2. Allocation Mechanisms"*).

### Evidence r11

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 3. Capability 2: A Hierarchy of Allocation Decision Engines · lines 31–31

> - **Intra-host allocation under a latency SLO:** For concurrent requests with differing latency budgets and impact, deep learning models predict expected outcome plus compute/latency cost in real time, solving a constrained optimization that maximizes impact within the host's latency budget—trimming resource-intensive, low-impact work first as load rises, enforced from the kernel-level scheduler up through application thread pools (*"2. Allocation Mechanisms"*).

### Evidence r12

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 3. Capability 2: A Hierarchy of Allocation Decision Engines · lines 33–33

> - **Tight coupling requires closed-loop validation:** Because these decisions ripple across the system (shifting regional traffic changes per-host load, which drives the intra-host feedback controller), changes are validated in an end-to-end, closed-loop hardware testing environment to confirm they optimize the global rather than a local optimum (*"2. Allocation Mechanisms"*).

### Evidence r13

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 4. Capability 3: Self-Optimizing Serving via Agentic AI · lines 38–38

> - **Why brute-force and constrained-optimization approaches failed to scale:** Manually exploring new configurations across millions of tunable dimensions for every new model/mechanism/hardware generation isn't feasible, and an earlier automated constrained-optimization approach proved inflexible, slow, could only cover a few key knobs, and couldn't incorporate engineers' prior intuition (*"3. Optimization Loop"*).

### Evidence r14

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 4. Capability 3: Self-Optimizing Serving via Agentic AI · lines 40–40

> - **Agents reading the whole system landscape, not blind search:** AI agents continuously monitor the system, reading mechanism source code, design documents, and a decade of experiment logs in a long context window to narrow down to a handful of changes worth testing—with engineers reviewing and approving every change before it ships (*"3. Optimization Loop"*).

### Evidence r15

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 4. Capability 3: Self-Optimizing Serving via Agentic AI · lines 42–42

> - **Measured automation share:** In the first half of 2026, agents contributed to ~20% of Intelligent Delivery optimizations overall; on the most automated mechanism, agents now contribute to ~80% of the engineering effort—from forming hypotheses through running experiments to converging on the final change—shortening the optimization loop from months to weeks while keeping humans in the approval loop and steadily capturing engineers' accumulated expertise (*"3. Optimization Loop"*).

### Evidence r16

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 5. What's Next · lines 47–47

> - **Fusing request understanding and serving into one real-time model:** Today, understanding a request and deciding how to serve it are separate steps; Meta is working toward a single model that does both at once without requiring months of separate experiments—doing this jointly across every serving stage under shifting traffic and hard capacity limits remains an open problem (*"The Next Frontiers for Intelligent Delivery"*).

### Evidence r17

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 5. What's Next · lines 49–49

> - **Rethinking allocation levers for GPU-scale models:** As large ranking models (e.g., Meta's Generative Ads Model, GEM) move toward LLM scale and increasingly run on GPUs, capacity no longer divides the way CPU time does—it comes in fixed blocks, with different batching/throughput/memory behavior—meaning the allocation levers built for a CPU world have to be reimagined from scratch (*"The Next Frontiers for Intelligent Delivery"*).

### Evidence r19

[[AI Engineer - Raw/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · 5. What's Next · lines 54–54

> This article directly covers Meta's Intelligent Delivery system: a shared ML layer (the Resource Core Model) predicting per-request marginal compute value, a hierarchy of decision engines allocating resources across regions/hardware/hosts under a latency SLO, and—the most agent-engineering-relevant part—an agentic optimization loop where AI agents read source code, design docs, and years of experiment logs to propose and test system changes, now responsible for up to 80% of the engineering effort on Meta's most automated mechanism.

### Evidence s01

[[AI Engineer - Structured/Intelligent Delivery — Zhaojun Zhang et al., Meta|Source note]] · Overview · lines 13–13

> As Meta's ads ranking models grow toward LLM scale faster than serving hardware can keep up, **Intelligent Delivery** is their ML-driven system for deciding where each unit of compute should go to maximize system-wide ad quality under a fixed, heterogeneous serving fleet. It has delivered roughly a **10% cumulative improvement in ads ranking performance** on top of model and system advancements since 2017, through three capabilities: a shared ML layer that predicts the marginal value of compute per request, a hierarchy of allocation decision engines across regions/hardware/host, and—most relevant to agentic engineering—an **agentic optimization loop** that increasingly automates discovering and shipping new allocation mechanisms itself.

<!-- kg-data
{
  "id": "meta-intelligent-delivery",
  "raw": "Intelligent Delivery — Zhaojun Zhang et al., Meta.md",
  "title": "Intelligent Delivery",
  "source_kind": "article",
  "url": "https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/",
  "published": "2026-11-11",
  "entities": {
    "meta": [
      "Meta",
      "organization",
      "Company operating the Intelligent Delivery ads-serving system."
    ],
    "meta-intelligent-delivery-article": [
      "Intelligent Delivery engineering article",
      "artifact",
      "Meta's account of resource optimization in ads delivery."
    ],
    "meta-intelligent-delivery": [
      "Meta Intelligent Delivery",
      "system",
      "Predicts value of compute and allocates ads requests under capacity and latency constraints."
    ],
    "meta-marginal-compute-utility": [
      "Marginal request compute value",
      "metric",
      "Expected gain from an extra unit of compute for a particular request and system state."
    ],
    "meta-marginal-value-drift": [
      "Drift in optimal ads allocation",
      "problem",
      "New models, architectures and hardware change which allocations use resources best."
    ],
    "meta-local-global-allocation-conflict": [
      "Local versus global allocation conflict",
      "problem",
      "Optimizing one host, model or region can reduce efficiency elsewhere."
    ],
    "meta-resource-core-model": [
      "Meta Resource Core Model",
      "model",
      "Shared model run before candidate retrieval, supporting specialized predictions for outcome, compute and delay."
    ],
    "meta-core-model-offline-eval": [
      "Meta Resource Core Model offline benchmark",
      "experiment",
      "Identifying high-impact ads requests versus the prior production model."
    ],
    "meta-delivery-fleet-constraint": [
      "Meta ads fleet and latency constraint",
      "rule",
      "Maximize ranking performance under fixed heterogeneous capacity and latency SLOs."
    ],
    "meta-region-routing": [
      "Meta region traffic routing",
      "method",
      "Adjust service traffic across regions according to headroom and marginal efficiency."
    ],
    "meta-hardware-assignment": [
      "Meta workload-to-hardware assignment",
      "method",
      "Measure workload-by-SKU efficiency and assign limited compute to the jobs suited to it."
    ],
    "meta-host-slo-allocation": [
      "Meta intra-host latency-aware allocation",
      "method",
      "Trim costlier low-value work as load rises while maximizing request value under a latency SLO."
    ],
    "meta-end-to-end-closed-loop-test": [
      "Meta end-to-end allocation test",
      "method",
      "Exercise coupled resource decisions in closed-loop hardware testing."
    ],
    "meta-agentic-allocation-optimization": [
      "Meta agentic delivery optimization workflow",
      "process",
      "Monitor production, use accumulated evidence to find hypotheses, test candidates and require approval."
    ],
    "meta-allocation-monitor": [
      "Monitor delivery and gather prior evidence",
      "step",
      "Read performance signals with mechanism code, designs, and past experiments."
    ],
    "meta-allocation-hypothesize": [
      "Select high-value allocation hypotheses",
      "step",
      "Identify a small set of changes worth evaluating."
    ],
    "meta-allocation-test": [
      "Test candidate allocation mechanisms",
      "step",
      "Run experiments to check predicted effects and converge on a change."
    ],
    "meta-allocation-approval": [
      "Obtain engineer approval",
      "step",
      "Present a candidate change to an engineer before it can ship."
    ],
    "meta-allocation-deploy": [
      "Ship approved allocation change",
      "step",
      "Deploy a review-approved optimization."
    ],
    "meta-delivery-reported-ranking-gain": [
      "Meta cumulative ads ranking gain",
      "result",
      "Longitudinal aggregate ranking improvement credited to Intelligent Delivery."
    ],
    "meta-delivery-agent-adoption": [
      "Meta optimization automation share",
      "result",
      "Reported fractions separately measured across all optimizations and engineering effort on one mechanism."
    ],
    "meta-unified-resource-model-proposal": [
      "Unified request understanding and serving",
      "method",
      "Joint prediction and allocation across serving stages, described as future work."
    ],
    "meta-generative-ads-model": [
      "Meta Generative Ads Model",
      "model",
      "GEM, an example of ads rankers growing toward LLM scale."
    ],
    "gpu-ads-allocation-blocks": [
      "GPU-scale ads allocation",
      "problem",
      "Fixed blocks and coupled batching, memory and throughput change resource allocation compared with CPU time."
    ],
    "zhaojun-zhang": [
      "Zhaojun Zhang",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "qinwei-zhu": [
      "Qinwei Zhu",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "gang-li": [
      "Gang Li",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "jianwei-xiao": [
      "Jianwei Xiao",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "yanan-wang": [
      "Yanan Wang",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "hongmei-li": [
      "Hongmei Li",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "deepak-vijaywargi": [
      "Deepak Vijaywargi",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "ke-pan": [
      "Ke Pan",
      "person",
      "Listed co-author of Intelligent Delivery."
    ],
    "li-yu": [
      "Li Yu",
      "person",
      "Listed co-author of Intelligent Delivery."
    ]
  },
  "claims": [
    [
      "meta",
      "publishes",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "meta-intelligent-delivery-article",
      "uses",
      "meta-intelligent-delivery",
      "reported",
      [
        "r03",
        "r19",
        "s01"
      ]
    ],
    [
      "meta-intelligent-delivery",
      "has_outcome",
      "meta-delivery-reported-ranking-gain",
      "reported",
      [
        "r03",
        "s01"
      ]
    ],
    [
      "meta-intelligent-delivery",
      "has_metric",
      "meta-marginal-compute-utility",
      "description",
      [
        "r04",
        "r08"
      ],
      {
        "scope": "Estimate varies with surface, intent, candidate quality, and system state, within milliseconds."
      }
    ],
    [
      "meta-intelligent-delivery",
      "has_constraint",
      "meta-delivery-fleet-constraint",
      "description",
      [
        "r03",
        "r05",
        "r11"
      ]
    ],
    [
      "meta-intelligent-delivery-article",
      "warns_about",
      "meta-local-global-allocation-conflict",
      "description",
      [
        "r05",
        "r12"
      ]
    ],
    [
      "meta-intelligent-delivery-article",
      "warns_about",
      "meta-marginal-value-drift",
      "description",
      [
        "r06"
      ]
    ],
    [
      "meta-intelligent-delivery",
      "uses",
      "meta-resource-core-model",
      "reported",
      [
        "r07",
        "r08"
      ],
      {
        "baseline": "Hand-written segment rules struggle with nonlinear interactions and growing signals."
      }
    ],
    [
      "meta-resource-core-model",
      "has_metric",
      "meta-marginal-compute-utility",
      "description",
      [
        "r08"
      ],
      {
        "specializations": [
          "outcome",
          "compute consumption",
          "latency impact"
        ]
      }
    ],
    [
      "meta-core-model-offline-eval",
      "evaluates",
      "meta-resource-core-model",
      "reported",
      [
        "r08"
      ]
    ],
    [
      "meta-intelligent-delivery",
      "uses",
      "meta-region-routing",
      "reported",
      [
        "r09"
      ],
      {
        "frequency": "Several-minute cycle; targets comparable marginal efficiency."
      }
    ],
    [
      "meta-intelligent-delivery",
      "uses",
      "meta-hardware-assignment",
      "reported",
      [
        "r10"
      ],
      {
        "mapping": "Retrieval is often memory-bound, ranking compute-bound, serving accelerator-throughput-bound."
      }
    ],
    [
      "meta-intelligent-delivery",
      "uses",
      "meta-host-slo-allocation",
      "reported",
      [
        "r11"
      ],
      {
        "enforcement": "Kernel scheduler through application thread pools."
      }
    ],
    [
      "meta-host-slo-allocation",
      "has_constraint",
      "meta-delivery-fleet-constraint",
      "description",
      [
        "r11"
      ]
    ],
    [
      "meta-region-routing",
      "modifies",
      "meta-host-slo-allocation",
      "description",
      [
        "r12"
      ],
      {
        "scope": "Shifting traffic changes load observed by each host controller."
      }
    ],
    [
      "meta-end-to-end-closed-loop-test",
      "addresses",
      "meta-local-global-allocation-conflict",
      "reported",
      [
        "r12"
      ]
    ],
    [
      "meta-intelligent-delivery",
      "implements",
      "meta-agentic-allocation-optimization",
      "reported",
      [
        "r03",
        "r13",
        "r14",
        "r19",
        "s01"
      ],
      {
        "history": "Earlier search was slow, tried few knobs, and could not incorporate engineering priors."
      }
    ],
    [
      "meta-allocation-monitor",
      "consumes",
      "design-decision-context",
      "reported",
      [
        "r14"
      ],
      {
        "scope": "Sources include mechanism code, design docs, and a decade of experiment records."
      }
    ],
    [
      "meta-allocation-approval",
      "requires",
      "human-engineering-judgment",
      "requirement",
      [
        "r14",
        "r15"
      ]
    ],
    [
      "meta-agentic-allocation-optimization",
      "has_outcome",
      "meta-delivery-agent-adoption",
      "reported",
      [
        "r15",
        "r19"
      ],
      {
        "time_effect": "Most automated mechanism's iteration shortened from months to weeks."
      }
    ],
    [
      "meta-intelligent-delivery-article",
      "proposes",
      "meta-unified-resource-model-proposal",
      "proposal",
      [
        "r16"
      ],
      {
        "unknown": "Joint optimization across stages under changing traffic and hard capacity."
      }
    ],
    [
      "meta-generative-ads-model",
      "contributes_to",
      "gpu-ads-allocation-blocks",
      "description",
      [
        "r17"
      ],
      {
        "scope": "Illustrates shift to large GPU-hosted models with different allocation levers."
      }
    ],
    [
      "zhaojun-zhang",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "qinwei-zhu",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "gang-li",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "jianwei-xiao",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "yanan-wang",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "hongmei-li",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "deepak-vijaywargi",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "ke-pan",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "li-yu",
      "author_of",
      "meta-intelligent-delivery-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "meta-agentic-allocation-optimization",
      "has_step",
      "meta-allocation-monitor",
      "description",
      [
        "r14",
        "r15"
      ]
    ],
    [
      "meta-agentic-allocation-optimization",
      "has_step",
      "meta-allocation-hypothesize",
      "description",
      [
        "r14",
        "r15"
      ]
    ],
    [
      "meta-agentic-allocation-optimization",
      "has_step",
      "meta-allocation-test",
      "description",
      [
        "r14",
        "r15"
      ]
    ],
    [
      "meta-agentic-allocation-optimization",
      "has_step",
      "meta-allocation-approval",
      "description",
      [
        "r14",
        "r15"
      ]
    ],
    [
      "meta-agentic-allocation-optimization",
      "has_step",
      "meta-allocation-deploy",
      "description",
      [
        "r14",
        "r15"
      ]
    ],
    [
      "meta-allocation-monitor",
      "precedes",
      "meta-allocation-hypothesize",
      "description",
      [
        "r14",
        "r15"
      ],
      {
        "workflow": "meta-agentic-allocation-optimization"
      }
    ],
    [
      "meta-allocation-hypothesize",
      "precedes",
      "meta-allocation-test",
      "description",
      [
        "r14",
        "r15"
      ],
      {
        "workflow": "meta-agentic-allocation-optimization"
      }
    ],
    [
      "meta-allocation-test",
      "precedes",
      "meta-allocation-approval",
      "description",
      [
        "r14",
        "r15"
      ],
      {
        "workflow": "meta-agentic-allocation-optimization"
      }
    ],
    [
      "meta-allocation-approval",
      "branches_to",
      "meta-allocation-deploy",
      "description",
      [
        "r14",
        "r15"
      ],
      {
        "workflow": "meta-agentic-allocation-optimization",
        "condition": "An engineer explicitly approves the change."
      }
    ],
    [
      "meta-allocation-deploy",
      "repeats",
      "meta-allocation-monitor",
      "description",
      [
        "r14",
        "r15"
      ],
      {
        "workflow": "meta-agentic-allocation-optimization",
        "condition": "The monitored system continues operating after deployment."
      }
    ],
    [
      "meta-delivery-reported-ranking-gain",
      "has_value",
      {
        "value": 10,
        "unit": "percent improvement",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "metric": "ads ranking performance",
        "scope": "Cumulative Intelligent Delivery effect on top of other advancements since 2017, per Meta.",
        "approximate": true
      }
    ],
    [
      "meta-resource-core-model",
      "has_value",
      {
        "value": 6000000000,
        "unit": "parameters",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "sparse parameter count"
      }
    ],
    [
      "meta-resource-core-model",
      "has_value",
      {
        "value": 20000000,
        "unit": "parameters",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "dense parameter count"
      }
    ],
    [
      "meta-core-model-offline-eval",
      "has_value",
      {
        "value": 20,
        "unit": "percent improvement",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "identification of highest-impact ads requests",
        "baseline": "Previous production model; offline evaluation.",
        "approximate": true
      }
    ],
    [
      "meta-delivery-agent-adoption",
      "has_value",
      {
        "value": 20,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "share of optimizations with agent contributions",
        "approximate": true,
        "scope": "All Intelligent Delivery optimizations, first half of 2026."
      }
    ],
    [
      "meta-delivery-agent-adoption",
      "has_value",
      {
        "value": 80,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "share of engineering effort with agent contributions",
        "approximate": true,
        "scope": "Most automated mechanism only."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r18": [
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
    ],
    "s07": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "e59c0c4b8a5734eb7b4d37695a8226e570c5a6627c0a33f457d0fb856d799148",
  "summary_sha256": "fa5a50d68715533386b4b0906cdb6144ac950706b8e65a8e32b1cf270ba5b7c0"
}
-->
