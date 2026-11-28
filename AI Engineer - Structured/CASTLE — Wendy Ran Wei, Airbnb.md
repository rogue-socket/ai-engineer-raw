---
title: CASTLE — Wendy Ran Wei, Airbnb
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828"
---
# CASTLE — Wendy Ran Wei, Airbnb

## Overview

Airbnb needed to launch natural language search (e.g., "romantic cabin near skiing") to work well from day one, with no existing user queries to train on and no relevance labels. **CASTLE** (Contrastive And Seed-guided Training for natural Language sEarch) solves this cold-start problem with a single mechanism: deriving contrastive (positive, negative) listing pairs from de-identified booking sessions — where a booked listing is positive and an unbooked-but-viewed alternative is negative — then using an LLM to generate a query that's satisfied by the positive listing but not the negative. Because the positive/negative labeling comes from real past user behavior rather than the LLM itself, the relevance label is correct by construction, with no post-hoc judgment step needed.

## Evidence and implications

- Airbnb constructs contrastive training examples from de-identified booking behavior. A booked listing and a viewed alternative give the model a concrete distinction to express in a synthetic query.
- The approach derives supervision from real behavior and uses generation to verbalize it. Booking behavior is still a proxy and can reflect factors beyond relevance.
- Compare synthetic queries with actual query distributions as traffic appears, and validate the resulting search system with live behavior.

## Topics covered

- 1. The Cold-Start Problem and Why Prior Approaches Fall Short
- 2. CASTLE's Core Mechanism: Contrastive Listing Pairs
- 3. Results: Matching the Real Query Distribution
- 4. What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]

## Source

[Original source](https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828)
