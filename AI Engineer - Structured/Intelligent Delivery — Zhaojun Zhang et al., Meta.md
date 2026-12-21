---
title: Intelligent Delivery — Zhaojun Zhang et al., Meta
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Intelligent Delivery — Zhaojun Zhang et al., Meta

## Overview

As Meta's ads ranking models grow toward LLM scale faster than serving hardware can keep up, **Intelligent Delivery** is their ML-driven system for deciding where each unit of compute should go to maximize system-wide ad quality under a fixed, heterogeneous serving fleet. It has delivered roughly a **10% cumulative improvement in ads ranking performance** on top of model and system advancements since 2017, through three capabilities: a shared ML layer that predicts the marginal value of compute per request, a hierarchy of allocation decision engines across regions/hardware/host, and—most relevant to agentic engineering—an **agentic optimization loop** that increasingly automates discovering and shipping new allocation mechanisms itself.

## Topics covered

- 1. Why This Is Hard: Three Properties of the Problem
- 2. Capability 1: A Shared ML Intelligence Layer for Compute
- 3. Capability 2: A Hierarchy of Allocation Decision Engines
- 4. Capability 3: Self-Optimizing Serving via Agentic AI
- 5. What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Intelligent Delivery: Making Every Unit of Compute Serve Better Ads** (`[https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)`), written by **Zhaojun Zhang, Qinwei Zhu, Gang Li, Jianwei Xiao, Yanan Wang, Hongmei Li, Deepak Vijaywargi, Ke Pan, and Li Yu**, published on **2026-11-11** on Engineering at Meta, focusing on harnesses/scaffolding, ML systems architecture, and agentic optimization loops for compute allocation at ads-ranking scale.

### High-Level Overview

As Meta's ads ranking models grow toward LLM scale faster than serving hardware can keep up, **Intelligent Delivery** is their ML-driven system for deciding where each unit of compute should go to maximize system-wide ad quality under a fixed, heterogeneous serving fleet. It has delivered roughly a **10% cumulative improvement in ads ranking performance** on top of model and system advancements since 2017, through three capabilities: a shared ML layer that predicts the marginal value of compute per request, a hierarchy of allocation decision engines across regions/hardware/host, and—most relevant to agentic engineering—an **agentic optimization loop** that increasingly automates discovering and shipping new allocation mechanisms itself.

### 1. Why This Is Hard: Three Properties of the Problem

- **Marginal compute impact is heterogeneous and context-dependent:** The same extra unit of compute returns very differently depending on surface, user intent, candidate quality, and system state—requiring a per-request return estimate across a vast decision space, computed within milliseconds (*"The Goal and What Makes It Difficult"*).
    
- **Local optimality doesn't imply global optimality:** Ads delivery spans multi-stage ranking, hundreds of models, many hardware generations, and many data centers; resources can't be reliably shifted across these boundaries without adaptive controls that understand the stack's dependencies (*"The Goal and What Makes It Difficult"*).
    
- **The optimum keeps moving:** Every new model, hardware generation, or architecture change reshapes the optimization landscape and can invalidate previously optimal allocation decisions, so the system has to adapt continuously just to retain optimality (*"The Goal and What Makes It Difficult"*).
    

### 2. Capability 1: A Shared ML Intelligence Layer for Compute

- **From hand-written segment rules to a learned model:** Early approaches grouped requests into coarse segments (by surface, context, ad creative) with engineer-authored allocation policies per group—this didn't scale, since every new signal multiplied the rule count and independent segments couldn't capture nonlinear interactions among thousands of signals (*"1. Request Understanding"*).
    
- **The Resource Core Model:** A deep learning model (6B sparse parameters, 20M dense parameters) that runs once before candidate retrieval, shared across the whole delivery funnel, using learned embeddings and deep feature interactions to capture request patterns manual segments couldn't. It's then fine-tuned into specialized models predicting outcome, compute consumption, and latency impact per request—together forming a shared ML intelligence layer, achieving ~20% improvement in identifying the highest-impact ad requests in offline benchmarks versus the prior production model (*"1. Request Understanding"*).
    

### 3. Capability 2: A Hierarchy of Allocation Decision Engines

- **Region-level routing:** Since traffic and capacity aren't colocated and each region has a different hardware mix and headroom, Meta built real-time infrastructure to dynamically shift traffic between regions on a cycle of minutes, driving every region toward the same marginal efficiency (*"2. Allocation Mechanisms"*).
    
- **Hardware assignment:** Across CPUs (Intel, AMD, Arm) and accelerators (NVIDIA, AMD, Meta's own MTIA) spanning several generations each, capacity isn't interchangeable—retrieval is memory-bound, ranking is compute-bound, inference is accelerator-throughput-bound. Meta benchmarks measured efficiency per workload-SKU pair and solves an assignment problem routing scarce hardware to the workloads that extract the most useful work from it (*"2. Allocation Mechanisms"*).
    
- **Intra-host allocation under a latency SLO:** For concurrent requests with differing latency budgets and impact, deep learning models predict expected outcome plus compute/latency cost in real time, solving a constrained optimization that maximizes impact within the host's latency budget—trimming resource-intensive, low-impact work first as load rises, enforced from the kernel-level scheduler up through application thread pools (*"2. Allocation Mechanisms"*).
    
- **Tight coupling requires closed-loop validation:** Because these decisions ripple across the system (shifting regional traffic changes per-host load, which drives the intra-host feedback controller), changes are validated in an end-to-end, closed-loop hardware testing environment to confirm they optimize the global rather than a local optimum (*"2. Allocation Mechanisms"*).
    

### 4. Capability 3: Self-Optimizing Serving via Agentic AI

- **Why brute-force and constrained-optimization approaches failed to scale:** Manually exploring new configurations across millions of tunable dimensions for every new model/mechanism/hardware generation isn't feasible, and an earlier automated constrained-optimization approach proved inflexible, slow, could only cover a few key knobs, and couldn't incorporate engineers' prior intuition (*"3. Optimization Loop"*).
    
- **Agents reading the whole system landscape, not blind search:** AI agents continuously monitor the system, reading mechanism source code, design documents, and a decade of experiment logs in a long context window to narrow down to a handful of changes worth testing—with engineers reviewing and approving every change before it ships (*"3. Optimization Loop"*).
    
- **Measured automation share:** In the first half of 2026, agents contributed to ~20% of Intelligent Delivery optimizations overall; on the most automated mechanism, agents now contribute to ~80% of the engineering effort—from forming hypotheses through running experiments to converging on the final change—shortening the optimization loop from months to weeks while keeping humans in the approval loop and steadily capturing engineers' accumulated expertise (*"3. Optimization Loop"*).
    

### 5. What's Next

- **Fusing request understanding and serving into one real-time model:** Today, understanding a request and deciding how to serve it are separate steps; Meta is working toward a single model that does both at once without requiring months of separate experiments—doing this jointly across every serving stage under shifting traffic and hard capacity limits remains an open problem (*"The Next Frontiers for Intelligent Delivery"*).
    
- **Rethinking allocation levers for GPU-scale models:** As large ranking models (e.g., Meta's Generative Ads Model, GEM) move toward LLM scale and increasingly run on GPUs, capacity no longer divides the way CPU time does—it comes in fixed blocks, with different batching/throughput/memory behavior—meaning the allocation levers built for a CPU world have to be reimagined from scratch (*"The Next Frontiers for Intelligent Delivery"*).
    

[Intelligent Delivery](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)

This article directly covers Meta's Intelligent Delivery system: a shared ML layer (the Resource Core Model) predicting per-request marginal compute value, a hierarchy of decision engines allocating resources across regions/hardware/hosts under a latency SLO, and—the most agent-engineering-relevant part—an agentic optimization loop where AI agents read source code, design docs, and years of experiment logs to propose and test system changes, now responsible for up to 80% of the engineering effort on Meta's most automated mechanism.
