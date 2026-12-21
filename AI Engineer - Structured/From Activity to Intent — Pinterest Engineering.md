---
title: From Activity to Intent — Pinterest Engineering
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# From Activity to Intent — Pinterest Engineering

## Overview

Pinterest replaced a multi-stage keyword-clustering pipeline for inferring user "journeys" (longer-horizon goals like "figuring out what's in style for a summer wedding," as distinct from a single interest like "summer dresses") with a single **generative model**: a fine-tuned 4-billion-parameter Qwen3 student that reads a chronological activity log and emits a ranked list of journey names directly as structured JSON. The post covers why the staged clustering approach compounded its own errors, how the new system is trained via distillation from a frontier teacher, how it's served at hundreds-of-millions-of-users scale, and what's being built next (semantic IDs, offsite signals, multi-output generation, and feedback-based preference optimization).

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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **From Activity to Intent: Generating User Journeys with LLMs** (`[https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626](https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626)`), written by **Pinterest Engineering** (Lin Zhu, Manan Kalra, Byung Eun Jeon, Ye Liu, Xiangyi Chen, Jaewon Yang, Jinwen Xu, Tingting Zhu, Sudarshan Lamkhede), published on **2026-10-09** on the Pinterest Engineering Blog, focusing on generative model architecture, model distillation, and production serving for a long-horizon personalization system.

### High-Level Overview

Pinterest replaced a multi-stage keyword-clustering pipeline for inferring user "journeys" (longer-horizon goals like "figuring out what's in style for a summer wedding," as distinct from a single interest like "summer dresses") with a single **generative model**: a fine-tuned 4-billion-parameter Qwen3 student that reads a chronological activity log and emits a ranked list of journey names directly as structured JSON. The post covers why the staged clustering approach compounded its own errors, how the new system is trained via distillation from a frontier teacher, how it's served at hundreds-of-millions-of-users scale, and what's being built next (semantic IDs, offsite signals, multi-output generation, and feedback-based preference optimization).

### 1. Why the Legacy Clustering Pipeline Broke Down

- **The original 5-stage pipeline:** Extract keywords → embed and cluster hierarchically → name each cluster by its top keyword → rank/diversify with a pointwise model and similarity penalty → classify stage (evergreen vs. situational, ongoing vs. ended) via heuristics. This lifted email click rate by 88%, push open rate by 32%, and positive survey feedback by 23% against interest-based notifications (*"The legacy clustering system"*).
    
- **Why it still failed:** Every stage was locally reasonable but together fragmented coherent goals — cabinets, countertops, and backsplash splitting into three competing journeys instead of one "kitchen remodel"; messy clusters falling back to generic names like "Art" or "Shopping"; and clustering having no way to distinguish a genuine goal from incidental noise (a handful of meme Pins) (*"The legacy clustering system"*).
    

### 2. Journey Inference as Generation

- **Collapsing the pipeline into one generative act:** A single prompt (semi-static user profile + chronological activity log) produces strict JSON — a ranked list of up to ~12 journey names, 1–5 words each, in the user's locale. No keyword extraction, embeddings, clustering, or separate naming model (*"Journey inference as generation"*).
    
- **Deliberate prompt design choices:** Actions collapse into a tiny vocabulary (search, save, like, click, comment, dislike) with an explicit strength ordering; events are grouped by (date, action) with token-economical punctuation; dislikes are included as evidence to suppress weakly-supported journeys; temperature is 0 with reasoning tokens off for deterministic, replayable, cheap inference; lookback is 360 days / up to 150 events (*"Journey inference as generation"*).
    
- **The prompt becomes the ranking and safety policy:** Once the pipeline collapses into one model call, everything the staged system encoded in model weights and thresholds (diversity, negative-signal filtering, tag-noise handling) has to be explicitly stated in the prompt — so Pinterest treats prompt changes with the same review discipline as model code, as launches (*"Journey inference as generation"*).
    

### 3. Distilling a Frontier Teacher Into a 4B Student

- **Teacher-generated synthetic training data:** Frontier models can infer coherent journeys zero-shot but are too expensive to run at Pinterest's scale, so they're used as teachers generating synthetic (activity history, target journey) pairs — with teacher output quality improving further when allowed extra reasoning tokens before the final structured response (*"Distilling a frontier teacher into a 4B student"*).
    
- **SFT + LoRA on open-weight Qwen3 students (0.6B/1.7B/4B/8B):** Quality improved rapidly on the first few thousand examples then plateaued — diverse, high-quality examples (especially hard consolidation and multilingual cases) mattered more than additional similar examples. The 4B model was chosen for production as the best balance of output quality vs. serving throughput (*"Distilling a frontier teacher into a 4B student"*).
    

### 4. Serving at Notification Scale

- **Online beats offline on throughput:** Served via NVIDIA Dynamo in front of vLLM decode workers on L40S GPUs, using PagedAttention, continuous batching, KV-cache-aware routing, prefix caching, and chunked prefill — leveraging that every request shares a long, stable system prompt. In production, ~100 GPUs sustain ~775 requests/second with median latency ~1.2s and p95 ~3.0s (*"Serving at notification scale"*).
    
- **The single most effective throughput lever wasn't a GPU at all:** Tracking when each user was last inferred and skipping anyone processed within the last couple of days, since journeys don't change hour to hour — avoiding the "most expensive kind of waste: the kind that looks like progress on a dashboard" (*"Serving at notification scale"*).
    
- **Safety-by-construction:** Failed decodes are retried rather than storing a partial list; an empty-but-valid JSON list counts as a successful inference rather than forcing a generic fallback; input keywords and output journey names both pass content-safety filters; the model is explicitly instructed never to infer sensitive traits (health, politics, religion, sexual orientation, gender identity, race); profile inputs are minimized (bucketed ages); under-18 users in the EEA/Switzerland/UK are excluded for legal reasons (*"Serving at notification scale"*).
    

### 5. Evaluation: Three Levels, From Inspection to a Causal Test

- **Same-user qualitative comparison:** Side-by-side clustering vs. LLM output on the same activity log, explicitly including honest misses (over-generalization, under-generation), since this is the only way to see fragmentation and language quality that aggregate metrics flatten (*"How we know it's better"*).
    
- **Evidence-grounded diagnosis:** A separate LLM judge scores emitted journeys on relevance, support (is the name actually faithful to the shown log — the most important axis, since a fluent but unsupported name is a failure even if a user might have clicked it), diversity, and granularity (*"How we know it's better"*).
    
- **Online experiment:** Initial US/Canada rollout (clustering as control) showed +1.1% email click-through, +1.3% push opens, plus statistically significant sitewide engagement/retention gains; a subsequent multilingual international rollout replicated the direction and increased DAU/WAU/MAU (*"How we know it's better"*).
    

### 6. What's Being Built Next

- **Semantic IDs (SIDs) instead of tags:** Each Pin compressed via a residual-quantized VAE into a 64-bit integer unpacked into special tokens at prompt-build time, bridged into the model's vocabulary via continued pre-training — trading interpretability (a human can't read a SID prompt mid-debug) for fewer input tokens and no dependency on text annotations. Production uses a fallback ladder: tags for sparse-engagement users, SIDs otherwise, literal text always kept for search queries (*"What we're building now"*).
    
- **Offsite conversions as a secondary signal:** Page visits, add-to-carts, sign-ups, and checkouts supplement sparse onsite signals, but remain secondary (onsite outweighs offsite; checkout outweighs add-to-cart/page-visit), capped in prompt footprint, and never allowed to push an offsite-only journey to the top (*"What we're building now"*).
    
- **One model, multiple outputs:** Because inference is now generative, adding a new output is a prompt-and-fine-tune change rather than a new service — e.g., multi-granularity journeys (a journey plus deeper cuts and adjacent topics in one call) and notification copy generation (journey names finalized first, then copy, with a hard ordering constraint so copy never reshapes the name) (*"What we're building now"*).
    
- **Closing the loop with real user feedback:** Distillation quality is bounded by the teacher's judgment, so Pinterest is layering in direct preference optimization from real feedback (explicit "Are you interested in X?" Yes/No responses, plus implicit engagement signals), using a two-stage training approach (preference optimization on single journeys, then "feedback-as-edit" fine-tuning that restores list-level ranking/diversity/format behavior) (*"Closing the loop with User feedback"*).
    

[From Activity to Intent: Generating User Journeys with LLMs](https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626)

This article directly covers Pinterest's replacement of a multi-stage keyword-clustering personalization pipeline with a single fine-tuned 4B-parameter generative model, including the distillation-from-a-frontier-teacher training approach, the production serving stack (vLLM + NVIDIA Dynamo), safety/privacy guardrails baked into the prompt and output filters, and the roadmap toward semantic IDs and direct preference optimization from user feedback.
