---
title: Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://youtu.be/K5_ST-kMrvY"
---
# Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean

## Overview

**Chinmay Goyal**, a software engineer on the product engineering side of **Glean Assistant**, argues that most steps inside an AI product aren't generation problems at all—they're **bounded decisions** (query intent classification, ranking a suggestion out of *n* options, validating a citation, routing to the right expert) that teams have been paying full LLM cost and latency to answer [[00:35](https://youtu.be/K5_ST-kMrvY?t=35)], [[00:43](https://youtu.be/K5_ST-kMrvY?t=43)], [[01:01](https://youtu.be/K5_ST-kMrvY?t=61)]. He walks through how Glean moved several of these steps onto **Jev**, TypeSafe's decision model—a middle ground between general-purpose LLMs and fine-tuned classifiers—and shares the resulting metrics across five production use cases, closing with a simple decision rule for when a decision model (vs. an LLM or a fine-tuned classifier) is the right tool [[01:07](https://youtu.be/K5_ST-kMrvY?t=67)], [[14:45](https://youtu.be/K5_ST-kMrvY?t=885)].

## Evidence and implications

- Separate open-ended generation from tasks with enumerable outcomes such as routing, ranking, or citation validity. Compare decision models and classifiers against baselines on real tasks.
- Glean describes using a decision model where a full LLM was slow or prone to unconstrained output. Its case studies report improved latency and consistency under particular conditions.
- Use golden evaluation sets, internal soak, and customer experiments before replacing a model path. Label stability and workload volume influence whether fine-tuning is worth it.

## Topics covered

- 1. The Core Argument: Bounded Decisions vs. Generation
- 2. Engineering Setups: Multi-Phase Evaluation & Rollout
- 3. Case Studies: Where Jev Replaced LLMs in Production
- 4. Engineering Implications & When to Use a Decision Model

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]

## Source

[Original source](https://youtu.be/K5_ST-kMrvY)
