---
title: How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search"
---
# How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg

## Overview

Swiggy—serving food from over 2.6 lakh restaurants across 750+ Indian cities to ~20 million monthly customers—needed search that understands *meaning*, not just matching words, because many real queries mix a dish, a diet, and intent in ways plain text search can't resolve (e.g., "Karnataka famous sweets" shares no words with its correct answers, Mysore Pak and Chandrahara). The constraint: each query had only **100 milliseconds** to resolve, on Swiggy's existing **CPU servers**, ruling out an LLM. The article walks through how Swiggy instead fine-tuned a **small language model (SLM)** in two stages to turn queries and dishes into embeddings, and how they measured the resulting gain in search relevance.

## Evidence and implications

- Swiggy fine-tunes a small embedding model in two stages to represent queries and dishes semantically. The production setting requires low-latency CPU serving.
- The motivating failure is a query whose intent matches the appropriate dishes despite little literal overlap. Semantic models should be evaluated on those cases as well as common keyword queries.
- Model selection starts from the end-to-end serving budget, then measures relevance improvements against the existing behavior.

## Topics covered

- 1. Why Text Search Falls Short, and Why Not an LLM
- 2. The Two-Stage Fine-Tuning Pipeline
- 3. Evaluation Methodology & Results

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]

## Source

[Original source](https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search)
