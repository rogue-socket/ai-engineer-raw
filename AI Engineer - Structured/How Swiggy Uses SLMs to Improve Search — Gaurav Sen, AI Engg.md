---
title: How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg

## Overview

Swiggy—serving food from over 2.6 lakh restaurants across 750+ Indian cities to ~20 million monthly customers—needed search that understands *meaning*, not just matching words, because many real queries mix a dish, a diet, and intent in ways plain text search can't resolve (e.g., "Karnataka famous sweets" shares no words with its correct answers, Mysore Pak and Chandrahara). The constraint: each query had only **100 milliseconds** to resolve, on Swiggy's existing **CPU servers**, ruling out an LLM. The article walks through how Swiggy instead fine-tuned a **small language model (SLM)** in two stages to turn queries and dishes into embeddings, and how they measured the resulting gain in search relevance.

## Topics covered

- 1. Why Text Search Falls Short, and Why Not an LLM
- 2. The Two-Stage Fine-Tuning Pipeline
- 3. Evaluation Methodology & Results

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **How Swiggy Uses SLMs to Improve Search — AI Engineering Case Study #2** (`[https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search](https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search)`), written by **Gaurav Sen**, published on **2026-11-24** (updated 2026-11-27) on **aiengg.dev**, focusing on small language models, embedding-based search, two-stage fine-tuning pipelines, and rigorous offline evaluation methodology—synthesized from Swiggy's own published engineering work (cited in full at the end of the article).

### High-Level Overview

Swiggy—serving food from over 2.6 lakh restaurants across 750+ Indian cities to ~20 million monthly customers—needed search that understands *meaning*, not just matching words, because many real queries mix a dish, a diet, and intent in ways plain text search can't resolve (e.g., "Karnataka famous sweets" shares no words with its correct answers, Mysore Pak and Chandrahara). The constraint: each query had only **100 milliseconds** to resolve, on Swiggy's existing **CPU servers**, ruling out an LLM. The article walks through how Swiggy instead fine-tuned a **small language model (SLM)** in two stages to turn queries and dishes into embeddings, and how they measured the resulting gain in search relevance.

### 1. Why Text Search Falls Short, and Why Not an LLM

- **Where plain string matching still works:** Swiggy kept classic string matching for literal dish names (e.g., "Biryani"), since that case is already well-served (*"1. What a text search can't find"*).
    
- **Where it breaks:** Queries that mix a dish, diet, and mood/context (e.g., "I want to have a local delicacy," "Zero calorie ice cream," "healthy snacks for binge watch") require matching on *meaning*, since the correct dishes often share zero vocabulary with the query itself (*"1. What a text search can't find"*).
    
- **Why not an LLM for this step:** An LLM could answer these queries, but fine-tuning one is expensive and inference is too slow to fit the 100ms-on-CPU budget—so Swiggy started from the smallest open embedding models that already did well at semantic search (`all-mpnet-base-v2`, `all-MiniLM-L6-v2`) and fine-tuned those instead (*"2. Why a small model"*).
    

### 2. The Two-Stage Fine-Tuning Pipeline

- **Stage 1 — Learn domain vocabulary from unlabeled order history (TSDAE):** A pre-trained model knows very little about Indian food specifically—which dishes map to which kinds of search intent. Swiggy converted **996,000** past search-to-order events into short documents (e.g., *"Customer searching for 'punjabi curries' bought 'Paneer lababdar'... 'curry' category, 'Punjabi' preparation style"*) and trained the model via **TSDAE** (a denoising auto-encoder): words are deleted/swapped from each document, and the model must reconstruct the original sentence purely from its own embedding. No manual labeling was required for this stage. Result: dishes ordered for similar searches moved closer together in embedding space—e.g., the similarity gap between a dosa–idli pair and a dosa–burger pair grew from 0.11 to 0.30 (*"3. Stage 1: learn from past orders"*).
    
- **Stage 2 — Curated query–dish pairs for hard, rare cases:** Past order history doesn't contain many of the harder query types (dish descriptions, diet terms, regional styles) because customers rarely type them. So the team hand-authored queries per food category, had an LLM fill in each dish's regional cuisine/main ingredient/preparation style, and had people verify every pair—yielding **300,000+** curated query–dish pairs. The model was then trained with a contrastive objective: pull each query's embedding close to its correct dish and away from the other dishes in the same training batch. This stage is kept running continuously: queries the live search serves badly are collected, their correct dishes curated, and fed back in as new training pairs (*"4. Stage 2: curated pairs of a query and a dish"*).
    
- **Concrete before/after example:** For the query *"I just finished gym, show me some good options,"* the pre-trained model's top three results were generic ("Grilled Protein Meal," "Beans Carrot Poriyal," "Homestyle Dal and Rotis"); after both fine-tuning stages, the top three became specifically intent-matched ("Weight Loss smoothie," "Fig shake," "Ultimate Whey Protein") (*"4. Stage 2: curated pairs of a query and a dish"*).
    

### 3. Evaluation Methodology & Results

- **Rigorous offline test set:** Swiggy evaluated on 5,000+ queries spanning 20 cuisines and 10+ dietary preferences, with every returned dish for every query manually marked relevant or not (*"5. What Swiggy measured"*).
    
- **Metrics used:** **P@1** (is the first result relevant?), **P@5** (how many of the top five are relevant?), and **MAP** (scores the full ranked list) (*"5. What Swiggy measured"*).
    
- **Headline numbers (on 3.7 lakh serviceable items):** The fully fine-tuned model (both stages) scored **0.95 MAP / 0.93 P@1 / 0.89 P@5**, versus **0.82 / 0.78 / 0.75** for the pre-trained base model, versus just **0.61 / 0.39 / 0.50** for **BM25** (classic text search)—meaning plain text search put a relevant dish first only 39% of the time (*"5. What Swiggy measured"*).
    
- **Why both stages matter, not just Stage 2:** Stage 2 alone actually scored a *higher* P@1 (0.98) but a *lower* overall MAP—without Stage 1's domain grounding, dishes with different names but the same real-world use never moved close together, hurting the rest of the ranked list even when the single top pick looked good. This is a concrete illustration of why breadth-building (Stage 1) and precision-sharpening (Stage 2) are both necessary, not substitutes for each other (*"5. What Swiggy measured"*).
    
- **Robustness on sparse/long-tail data:** On the roughly one-sixth of dishes with sparse search history, the fine-tuned model still scored 0.95 MAP, while the pre-trained baseline's scores were inconsistent there—evidence the two-stage approach generalizes rather than just memorizing head queries (*"5. What Swiggy measured"*).
    

[How Swiggy Uses SLMs to Improve Search](https://aiengg.dev/blog/how-swiggy-is-using-slms-to-improve-search)

This article directly covers Swiggy's two-stage small-language-model fine-tuning pipeline for food search (unlabeled-order TSDAE pretraining, then curated contrastive query–dish pairs), the 100ms/CPU latency constraint that ruled out LLMs, and the P@1/P@5/MAP evaluation results proving the approach's gains over both the pre-trained base model and classic BM25 text search.
