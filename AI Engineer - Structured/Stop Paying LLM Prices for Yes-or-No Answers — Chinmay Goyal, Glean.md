---
title: Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean

## Overview

**Chinmay Goyal**, a software engineer on the product engineering side of **Glean Assistant**, argues that most steps inside an AI product aren't generation problems at all—they're **bounded decisions** (query intent classification, ranking a suggestion out of *n* options, validating a citation, routing to the right expert) that teams have been paying full LLM cost and latency to answer [[00:35](https://youtu.be/K5_ST-kMrvY?t=35)], [[00:43](https://youtu.be/K5_ST-kMrvY?t=43)], [[01:01](https://youtu.be/K5_ST-kMrvY?t=61)]. He walks through how Glean moved several of these steps onto **Jev**, TypeSafe's decision model—a middle ground between general-purpose LLMs and fine-tuned classifiers—and shares the resulting metrics across five production use cases, closing with a simple decision rule for when a decision model (vs. an LLM or a fine-tuned classifier) is the right tool [[01:07](https://youtu.be/K5_ST-kMrvY?t=67)], [[14:45](https://youtu.be/K5_ST-kMrvY?t=885)].

## Topics covered

- 1. The Core Argument: Bounded Decisions vs. Generation
- 2. Engineering Setups: Multi-Phase Evaluation & Rollout
- 3. Case Studies: Where Jev Replaced LLMs in Production
- 4. Engineering Implications & When to Use a Decision Model

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/goyal-glean-decision-models|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean** (`[https://youtu.be/K5_ST-kMrvY](https://youtu.be/K5_ST-kMrvY)`), published on **2026-11-28** by **AI Engineer** (~15m 45s), focusing on engineering setups, evaluation/rollout rigor, harnesses/guardrails, and how teams can use AI (and when to avoid LLMs) for bounded, production decision problems.

### High-Level Overview

**Chinmay Goyal**, a software engineer on the product engineering side of **Glean Assistant**, argues that most steps inside an AI product aren't generation problems at all—they're **bounded decisions** (query intent classification, ranking a suggestion out of *n* options, validating a citation, routing to the right expert) that teams have been paying full LLM cost and latency to answer [[00:35](https://youtu.be/K5_ST-kMrvY?t=35)], [[00:43](https://youtu.be/K5_ST-kMrvY?t=43)], [[01:01](https://youtu.be/K5_ST-kMrvY?t=61)]. He walks through how Glean moved several of these steps onto **Jev**, TypeSafe's decision model—a middle ground between general-purpose LLMs and fine-tuned classifiers—and shares the resulting metrics across five production use cases, closing with a simple decision rule for when a decision model (vs. an LLM or a fine-tuned classifier) is the right tool [[01:07](https://youtu.be/K5_ST-kMrvY?t=67)], [[14:45](https://youtu.be/K5_ST-kMrvY?t=885)].

### 1. The Core Argument: Bounded Decisions vs. Generation

- **Most AI product steps are classification, not generation:** Intent classification, ranking, citation validity checks, and expert/model routing are all bounded-output problems, yet teams default to paying for a full generative LLM call to answer them [[00:35](https://youtu.be/K5_ST-kMrvY?t=35)], [[00:51](https://youtu.be/K5_ST-kMrvY?t=51)].
    
- **Four approaches compared:** general-purpose LLM, an open model (e.g., Llama-class), that open model fine-tuned on Glean's own compute, or Jev—each with different cost/latency/maintenance trade-offs [[01:21](https://youtu.be/K5_ST-kMrvY?t=81)], [[01:34](https://youtu.be/K5_ST-kMrvY?t=94)].
    
- **Why Jev specifically:** A general LLM incurs heavy cost/latency and free-form text risk; a fine-tuned classifier needs data collection, retraining on every taxonomy change, and hosting/inference overhead. Jev needs no training, produces no free-text output, and can absorb a changing decision taxonomy via a prompt change alone [[01:41](https://youtu.be/K5_ST-kMrvY?t=101)], [[01:48](https://youtu.be/K5_ST-kMrvY?t=108)], [[01:56](https://youtu.be/K5_ST-kMrvY?t=116)].
    

### 2. Engineering Setups: Multi-Phase Evaluation & Rollout

- **Golden eval sets for every intelligence surface:** Because Glean serves a large customer base, any place with generative AI or "intelligence" gets a dedicated golden eval set before a change ships [[02:39](https://youtu.be/K5_ST-kMrvY?t=159)], [[02:46](https://youtu.be/K5_ST-kMrvY?t=166)].
    
- **Internal soak before customer A/B:** Changes are soaked inside Glean's own ~1,500-person internal instance for a couple of weeks with an active feedback loop, and only then rolled into customer-facing A/B testing [[02:53](https://youtu.be/K5_ST-kMrvY?t=173)], [[03:10](https://youtu.be/K5_ST-kMrvY?t=190)].
    

### 3. Case Studies: Where Jev Replaced LLMs in Production

- **Query classification:** Tested open-source Llama, Jev, and a fine-tuned Llama side by side on the same test bed. Jev nearly doubled a base Llama model's output quality and reached ~90% of fine-tuned-model quality with no training pipeline at all [[03:50](https://youtu.be/K5_ST-kMrvY?t=230)], [[04:01](https://youtu.be/K5_ST-kMrvY?t=241)], [[04:08](https://youtu.be/K5_ST-kMrvY?t=248)].
    
- **Expert routing at ~8x lower latency:** Routing a user query to the best-fit expert previously used a general LLM; switching to Jev gave significantly higher precision and an ~8x latency reduction, justifying the infrastructure rework it required [[04:45](https://youtu.be/K5_ST-kMrvY?t=285)], [[05:08](https://youtu.be/K5_ST-kMrvY?t=308)], [[05:18](https://youtu.be/K5_ST-kMrvY?t=318)].
    
- **Ranking follow-up suggestions ("Q") within a hard time budget:** 10–15 independent sources generate natural-language follow-up suggestions; a ranker must pick the best one inside a strict 1.5–2s latency budget to stay "snappy." Jev hit the time budget in **99.2%** of cases versus ~90% for a general LLM, directly increasing user engagement [[06:10](https://youtu.be/K5_ST-kMrvY?t=370)], [[06:53](https://youtu.be/K5_ST-kMrvY?t=413)], [[07:17](https://youtu.be/K5_ST-kMrvY?t=437)], [[07:34](https://youtu.be/K5_ST-kMrvY?t=454)].
    
- **Zero invalid outputs:** Against Glean's own programmatic guardrail checks (wrong language, malformed output, etc.), the general LLM produced a valid suggestion ~90% of the time; Jev produced **zero** invalid cases in the same test, using a near-identical prompt to keep the comparison fair [[07:58](https://youtu.be/K5_ST-kMrvY?t=478)], [[08:14](https://youtu.be/K5_ST-kMrvY?t=494)], [[08:30](https://youtu.be/K5_ST-kMrvY?t=510)], [[08:38](https://youtu.be/K5_ST-kMrvY?t=518)].
    
- **Self-tuning thresholds:** Because Jev returns calibrated probabilities over options rather than a binary yes/no, Glean built a self-learning system that tunes acceptance thresholds per customer deployment based on that customer's usage patterns, instead of shipping one generic threshold for everyone [[08:53](https://youtu.be/K5_ST-kMrvY?t=533)], [[09:13](https://youtu.be/K5_ST-kMrvY?t=553)], [[09:30](https://youtu.be/K5_ST-kMrvY?t=570)].
    
- **Consistent LLM-as-judge for citation checks:** Glean's eval pipeline checks whether a cited document really supports a claim—normally an LLM-as-judge task repeated multiple times to account for response variance. Jev gave better latency/cost *and* much higher run-to-run consistency (only 1 divergent result across ~28–30 cases versus a comparison judge like Luna), which compounds: more consistent, faster judging lets ~300–500 engineers iterate and ship features several times faster, turning a linear quality gain into an exponential product improvement [[10:16](https://youtu.be/K5_ST-kMrvY?t=616)], [[11:11](https://youtu.be/K5_ST-kMrvY?t=671)], [[11:34](https://youtu.be/K5_ST-kMrvY?t=694)], [[12:10](https://youtu.be/K5_ST-kMrvY?t=730)].
    
- **Security-classifier recall from 31.5% to 90.2%:** Glean previously hosted a per-customer "virtue" (safety) classifier on T4 GPUs for every single-tenant deployment—an expensive, engineer-heavy maintenance burden across hundreds/thousands of customer instances. Replacing the recall-heavy first phase of that pipeline with Jev lifted recall from **31.5% to 90.2%** while cutting both compute cost and the multiple full-time engineers previously needed to maintain those classifiers (savings "far more than 50%") [[13:16](https://youtu.be/K5_ST-kMrvY?t=796)], [[13:46](https://youtu.be/K5_ST-kMrvY?t=826)], [[13:53](https://youtu.be/K5_ST-kMrvY?t=833)], [[14:14](https://youtu.be/K5_ST-kMrvY?t=854)].
    

### 4. Engineering Implications & When to Use a Decision Model

- **A simple decision rule:** Can the output be enumerated in advance? If **no**, treat it as a free-form generative problem and use an LLM. If **yes**, ask whether labels are stable and volume is high—if labels are genuinely stable (rare in practice), fine-tuning a model is viable; if labels change frequently (the more common case), use a decision model like Jev instead. For cases needing dynamic text, hybrid approaches (Jev plus a free-form LLM) are reasonable [[14:45](https://youtu.be/K5_ST-kMrvY?t=885)], [[14:54](https://youtu.be/K5_ST-kMrvY?t=894)], [[15:03](https://youtu.be/K5_ST-kMrvY?t=903)], [[15:19](https://youtu.be/K5_ST-kMrvY?t=919)], [[15:31](https://youtu.be/K5_ST-kMrvY?t=931)].
    
- **Complexity is sometimes worth it:** Glean explicitly favors simple systems, but calls out expert routing as one of the rare places where the infrastructure rework needed to integrate Jev was worth the latency win it bought [[05:27](https://youtu.be/K5_ST-kMrvY?t=327)], [[05:37](https://youtu.be/K5_ST-kMrvY?t=337)].
    

[Stop Paying LLM Prices for Yes-or-No Answers talk](https://youtu.be/K5_ST-kMrvY)

This video directly covers Chinmay Goyal's case for replacing LLM calls with a decision model (Jev) on bounded classification/ranking/routing/validation steps inside Glean Assistant, the evaluation rollout process behind those changes, and a concrete rule for choosing between LLMs, fine-tuned classifiers, and decision models.
