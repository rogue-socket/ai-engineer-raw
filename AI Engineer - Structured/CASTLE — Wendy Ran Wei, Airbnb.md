---
title: CASTLE — Wendy Ran Wei, Airbnb
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# CASTLE — Wendy Ran Wei, Airbnb

## Overview

Airbnb needed to launch natural language search (e.g., "romantic cabin near skiing") to work well from day one, with no existing user queries to train on and no relevance labels. **CASTLE** (Contrastive And Seed-guided Training for natural Language sEarch) solves this cold-start problem with a single mechanism: deriving contrastive (positive, negative) listing pairs from de-identified booking sessions — where a booked listing is positive and an unbooked-but-viewed alternative is negative — then using an LLM to generate a query that's satisfied by the positive listing but not the negative. Because the positive/negative labeling comes from real past user behavior rather than the LLM itself, the relevance label is correct by construction, with no post-hoc judgment step needed.

## Topics covered

- 1. The Cold-Start Problem and Why Prior Approaches Fall Short
- 2. CASTLE's Core Mechanism: Contrastive Listing Pairs
- 3. Results: Matching the Real Query Distribution
- 4. What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **CASTLE: training natural language search before the first real query** (`[https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828](https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828)`), written by **Wendy Ran Wei** (with Hao Li, Weiwei Guo, Xiaowei Liu, Xueyin Chen, Chun How Tan, Malay Haldar, Soumyadip Banerjee, Kedar Bellare, Huiji Gao, Sanjeev Katariya, Stephanie Moyerman), published on **2026-10-13** on The Airbnb Tech Blog, also accepted as a full research paper at **CIKM 2026**, focusing on synthetic training data generation, LLM evaluation methodology, and solving the cold-start problem for a new search system.

### High-Level Overview

Airbnb needed to launch natural language search (e.g., "romantic cabin near skiing") to work well from day one, with no existing user queries to train on and no relevance labels. **CASTLE** (Contrastive And Seed-guided Training for natural Language sEarch) solves this cold-start problem with a single mechanism: deriving contrastive (positive, negative) listing pairs from de-identified booking sessions — where a booked listing is positive and an unbooked-but-viewed alternative is negative — then using an LLM to generate a query that's satisfied by the positive listing but not the negative. Because the positive/negative labeling comes from real past user behavior rather than the LLM itself, the relevance label is correct by construction, with no post-hoc judgment step needed.

### 1. The Cold-Start Problem and Why Prior Approaches Fall Short

- **Two separate hard problems, usually solved independently:** You need both a body of synthetic queries that matches real user search patterns, and relevance labels connecting those queries to the right listings. Passage-based methods like InPars generate a query from a single document then need a second LLM-judgment pass for relevance labels (introducing a second error source); Promptagator improves query diversity with few-shot examples but is still limited by the gap between its generation distribution and real user behavior (*"Challenges"*).
    
- **Measuring the distribution mismatch with KL divergence:** Prior approaches scored 9.33–26.2 on KL divergence against the real query distribution (measured over both surface-level query statistics and attribute types like property type/amenity/location) — far from matching real guest search patterns (*"Challenges"*).
    

### 2. CASTLE's Core Mechanism: Contrastive Listing Pairs

- **Deriving labels from real booking behavior, not the LLM:** When a guest books a specific listing after viewing several alternatives, that's an implicit preference signal. CASTLE samples (positive, negative) listing pairs from this behavior — the negative randomly drawn from viewed-but-not-booked alternatives — strips personal identifying information, and instructs the LLM to generate a query satisfied by the positive listing but not the negative. Because "positive" and "negative" come from actual prior user behavior rather than the LLM's own judgment, there's no circularity in the resulting relevance labels (*"Solution"*).
    
- **Three combined prompt variants for query generation:** Template-based prompts for structural diversity across common query patterns; few-shot prompts using ~500 seed queries from targeted user research as linguistic exemplars; attribute-grounded prompts that focus the query on specific distinguishing attributes between the two listings (e.g., a fireplace, proximity to a ski resort). An explicit variety mechanism varies query length/phrasing across samples to prevent "query collapse," where an unconditioned LLM converges on the same short phrase repeatedly (*"Solution"*).
    
- **Flexible input design for edge cases:** For listing pairs without contrastive grounding (e.g., newly listed properties with no booking history), a **Virtual Judge (VJ)** — an LLM evaluator — assigns relevance labels directly, extending coverage to long-tail intents without sacrificing the quality guarantee of the core contrastive-constructed training set. A real-query-seed variant, **CASTLE-R**, supports production settings once some real traffic has accumulated (*"Solution"*).
    

### 3. Results: Matching the Real Query Distribution

- **Query length distribution nearly matches real users:** CASTLE's combined prompt variants produce a word-count standard deviation of σ = 2.48, closely matching real users' σ = 2.49, versus σ = 0.99 for baselines (InPars/Promptagator) without the seed-guided mechanism — and real Airbnb guests tend to search with concise, 4–8-word, intent-focused phrases rather than long sentences, which CASTLE is specifically designed to match rather than generate artificially verbose queries (*"Results"*).
    
- **A 9.2x improvement in distributional alignment:** CASTLE achieves 1.01 on KL divergence against real user queries, versus 9.33 for the best baseline (Promptagator). At the attribute-type level, CASTLE's KL of 0.08 is lower than even the hand-curated survey seed queries (0.09) — meaning the generated queries capture real guest intent diversity more faithfully than the human-written seeds themselves (*"Results"*).
    
- **Label quality validated by human evaluation:** Three independent subject matter experts reviewed 200 sampled triplets and agreed with CASTLE's relevance assignments at 91–93% across all three raters — confirming high-quality relevance labels with no human annotation required in the generation loop itself (*"Results"*).
    
- **Continued value past cold-start:** Because generation is conditioned on specific listing characteristics, CASTLE naturally oversamples long-tail intents (property types or amenity combinations guests search for only occasionally but that matter a lot when they do) that appear rarely in organic traffic even once real traffic accumulates (*"Results"*).
    

### 4. What's Next

- **Multi-turn conversational search:** Extending the approach to settings where a guest refines an initial query ("cabin near skiing" → "one that allows dogs")— an even harder cold-start data generation problem where the contrastive grounding approach may need to generalize further (*"Conclusion"*).
    

[CASTLE: training natural language search before the first real query](https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828)

This article directly covers Airbnb's CASTLE framework (also a CIKM 2026 paper) for jointly generating synthetic search queries and correct-by-construction relevance labels from de-identified booking behavior — solving natural language search's cold-start problem with a 9.2x improvement in query-distribution alignment over prior methods and 91–93% human-validated label accuracy.
