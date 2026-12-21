---
title: Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA
  Engineering
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering

## Overview

Spotify has been moving podcast (and broader) recommendations from traditional multi-stage retrieval/ranking pipelines toward a **Large Personalized Language Model** that generates recommendations directly, using **semantic IDs** as the output vocabulary. This post covers the production engineering challenges of that shift — beam search, candidate scoring, and personalization — and a deep collaboration with NVIDIA to close feature gaps in **TensorRT LLM (TRT-LLM)** so Spotify could unify all three inference needs into a single engine, cutting beam-search costs by up to 54%.

## Topics covered

- 1. Spotify's Journey Into LLM-Powered Recommendations
- 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM
- 3. Results: Up to 54% Cost Reduction
- 4. The Road Ahead

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Advancing Generative Recommendation Inference: our collaboration with NVIDIA on TensorRT LLM** (`[https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm)`), co-authored by **Spotify Engineering and NVIDIA Engineering** (Ivo Senese, Reid Wilbur, Mark VanMiddlesworth, Guy Stone, Marek Pikulski, Stefan Niebler, Alexander Young), published on **2026-10-16** on Spotify's engineering blog, focusing on LLM inference engineering, model serving architecture, and production cost optimization for generative recommendations.

### High-Level Overview

Spotify has been moving podcast (and broader) recommendations from traditional multi-stage retrieval/ranking pipelines toward a **Large Personalized Language Model** that generates recommendations directly, using **semantic IDs** as the output vocabulary. This post covers the production engineering challenges of that shift — beam search, candidate scoring, and personalization — and a deep collaboration with NVIDIA to close feature gaps in **TensorRT LLM (TRT-LLM)** so Spotify could unify all three inference needs into a single engine, cutting beam-search costs by up to 54%.

### 1. Spotify's Journey Into LLM-Powered Recommendations

- **Beam search for candidate generation:** Since January 2026, Spotify's podcast recommendations use beam search over an LLM's output space to find high-probability token sequences — these sequences are semantic IDs that map back to catalog items. Their initial vLLM-based deployment had to use lower-tier accelerators because vLLM's beam search runs outside the core GPU engine, creating CPU-side bottlenecks and extra GPU work from recomputing partially filled KV blocks (*"Spotify's journey into LLM-powered recommendations"*).
    
- **Candidate scoring via SGLang:** For ranking a fixed set of candidates by log-probability, a naive "fan-out" approach scores each candidate in a separate request. SGLang (with a contribution from LinkedIn's engineering team) offers an efficient candidate-masking technique that scores multiple candidates in a single request, which Spotify adopted (*"Spotify's journey into LLM-powered recommendations"*).
    
- **Three personalization approaches tried:** (1) **Plain user text** — converting listening history to text in the prompt, which blows up prompt size/latency, so it's used sparingly for small cases like recent real-time streams; (2) **User semantic IDs** — extending model vocabulary with user-history tokens (per the PLUM paper), promising early results but needing more research before production; (3) **Soft tokens** — the most successful approach, projecting an existing user embedding into the LLM's embedding space as a single "soft token" inserted into the prompt before the first forward pass, using a method from Spotify Research's "Embedding to Prefix" white paper (*"Personalization"*).
    

### 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM

- **The unification goal:** Beam search, candidate scoring, and soft-token personalization previously required three different inference setups (vLLM, SGLang, and a custom approach). TensorRT LLM offered superior hardware utilization for beam search but initially lacked a Score API (available via SGLang) and soft-token/multi-beam-sequence support (available via vLLM) (*"Partnering with NVIDIA: Building for Feature Parity"*).
    
- **Concrete engineering contributions landed in TRT-LLM:** support for returning multiple sequences in beam search (v1.2.0rc3); support for out-of-tree models in `trtllm-serve` (v1.2.0rc4); support for passing multi-modal embeddings via `image_embeds` (v1.3.0rc0); support for multi-item scoring via the Python API (v1.3.0rc20); plus general bug fixes and performance improvements (*"Partnering with NVIDIA: Building for Feature Parity"*).
    
- **Architectural changes that enabled this:** TRT-LLM implements beam search as part of the sampler (reducing host overhead) combined with overlap scheduling for GPU utilization, and replaced its C++-based sampler with a more flexible PyTorch-based design. Spotify used TRT-LLM's out-of-tree model support to build a customized Qwen3 extension plugin implementing their soft-token approach, passing user vectors via multi-modal request parameters (*"Partnering with NVIDIA: Building for Feature Parity"*).
    

### 3. Results: Up to 54% Cost Reduction

- **Measured cost savings on the 1.7B Qwen3 variant:** Up to **54% cost reduction** for beam-search workloads and up to **7% cost reduction** for scoring workloads, directly from the TRT-LLM feature-parity work (*"Partnering with NVIDIA: Building for Feature Parity"*).
    
- **Why multi-item scoring matters architecturally:** It avoids the overhead of one request per candidate while keeping computational effort linear in the number of candidates — an important property as candidate sets grow (*"Partnering with NVIDIA: Building for Feature Parity"*).
    

### 4. The Road Ahead

- **Next optimization targets:** Quantization and NVIDIA Blackwell-specific techniques, aimed at supporting increasingly sophisticated personalization at scale while keeping latency and infrastructure cost under control (*"The Road Ahead"*).
    

[Advancing Generative Recommendation Inference](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm)

This article directly covers Spotify and NVIDIA's joint engineering work closing feature gaps in TensorRT LLM — unifying beam search, candidate scoring, and soft-token personalization into a single inference engine for Spotify's generative recommendation models, cutting beam-search costs by up to 54%.
