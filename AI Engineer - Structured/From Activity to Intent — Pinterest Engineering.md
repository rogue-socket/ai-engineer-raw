---
title: From Activity to Intent — Pinterest Engineering
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626"
---
# From Activity to Intent — Pinterest Engineering

## Overview

Pinterest replaced a multi-stage keyword-clustering pipeline for inferring user "journeys" (longer-horizon goals like "figuring out what's in style for a summer wedding," as distinct from a single interest like "summer dresses") with a single **generative model**: a fine-tuned 4-billion-parameter Qwen3 student that reads a chronological activity log and emits a ranked list of journey names directly as structured JSON. The post covers why the staged clustering approach compounded its own errors, how the new system is trained via distillation from a frontier teacher, how it's served at hundreds-of-millions-of-users scale, and what's being built next (semantic IDs, offsite signals, multi-output generation, and feedback-based preference optimization).

## Evidence and implications

- Pinterest defines a user journey as a longer-horizon goal inferred from chronological activity. A fine-tuned 4B Qwen3 student emits ranked journey names in structured output.
- Distillation transfers labeling ability from a larger teacher to a model suitable for frequent serving. The generative approach replaces a cascade that previously compounded errors.
- Evaluation spans manual inspection, offline measurement, and a causal online test. Structured output alone does not establish user value.

## Topics covered

- 1. Why the Legacy Clustering Pipeline Broke Down
- 2. Journey Inference as Generation
- 3. Distilling a Frontier Teacher Into a 4B Student
- 4. Serving at Notification Scale
- 5. Evaluation: Three Levels, From Inspection to a Causal Test
- 6. What's Being Built Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]

## Source

[Original source](https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626)
