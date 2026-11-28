---
title: Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA
  Engineering
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm"
---
# Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering

## Overview

Spotify has been moving podcast (and broader) recommendations from traditional multi-stage retrieval/ranking pipelines toward a **Large Personalized Language Model** that generates recommendations directly, using **semantic IDs** as the output vocabulary. This post covers the production engineering challenges of that shift — beam search, candidate scoring, and personalization — and a deep collaboration with NVIDIA to close feature gaps in **TensorRT LLM (TRT-LLM)** so Spotify could unify all three inference needs into a single engine, cutting beam-search costs by up to 54%.

## Evidence and implications

- Spotify’s system emits catalog-linked semantic IDs with beam search, then scores candidates. Multiple candidate scores can share a request to reduce overhead compared with one request per candidate.
- Spotify consolidated scoring, beam search, and personalization in TensorRT LLM. Its personalization approach projects an existing user embedding into the model’s embedding space as a soft token.
- The source reports up to 54% lower beam-search cost and up to 7% lower scoring cost for its Qwen3 1.7B setup. These figures describe specific workloads and hardware.

## Topics covered

- 1. Spotify's Journey Into LLM-Powered Recommendations
- 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM
- 3. Results: Up to 54% Cost Reduction
- 4. The Road Ahead

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]

## Source

[Original source](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm)
