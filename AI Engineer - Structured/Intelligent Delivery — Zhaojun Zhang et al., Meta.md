---
title: Intelligent Delivery — Zhaojun Zhang et al., Meta
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/"
---
# Intelligent Delivery — Zhaojun Zhang et al., Meta

## Overview

As Meta's ads ranking models grow toward LLM scale faster than serving hardware can keep up, **Intelligent Delivery** is their ML-driven system for deciding where each unit of compute should go to maximize system-wide ad quality under a fixed, heterogeneous serving fleet. It has delivered roughly a **10% cumulative improvement in ads ranking performance** on top of model and system advancements since 2017, through three capabilities: a shared ML layer that predicts the marginal value of compute per request, a hierarchy of allocation decision engines across regions/hardware/host, and—most relevant to agentic engineering—an **agentic optimization loop** that increasingly automates discovering and shipping new allocation mechanisms itself.

## Evidence and implications

- Meta estimates the marginal quality benefit of compute for an ad-ranking request, then allocates a fixed fleet’s capacity using decision engines at several levels.
- An agentic optimization loop helps explore and validate candidate allocation changes. The optimization target is fleet-wide quality under capacity constraints.
- The approximate 10% cumulative ranking improvement reported by the source refers to the Intelligent Delivery program over years, beyond model and system advances.

## Topics covered

- 1. Why This Is Hard: Three Properties of the Problem
- 2. Capability 1: A Shared ML Intelligence Layer for Compute
- 3. Capability 2: A Hierarchy of Allocation Decision Engines
- 4. Capability 3: Self-Optimizing Serving via Agentic AI
- 5. What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]

## Source

[Original source](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)
