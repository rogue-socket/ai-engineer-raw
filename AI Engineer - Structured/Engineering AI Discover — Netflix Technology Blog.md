---
title: Engineering AI Discover — Netflix Technology Blog
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://netflixtechblog.com/engineering-ai-discover-e244944cdc38"
---
# Engineering AI Discover — Netflix Technology Blog

## Overview

Netflix built **AI Discover**, a new TV-app tab where members pick a conversational theme (e.g., "Quick Watches") and get a steerable row of matching titles plus narrower sub-themes to explore. The engineering problem wasn't the UX—it was designing an **intelligence layer** (an "agent harness") that decides, per request, how to combine LLMs with Netflix's existing recommendation systems, without sacrificing the speed, reliability, and safety a TV-scale product requires. The post walks through seven design challenges and the architectural decisions made for each, centered on a **plan-and-execute agent** pattern rather than a free-running reasoning loop.

## Evidence and implications

- Netflix’s controller plans a bounded workflow and an executor invokes existing recommendation capabilities. The design combines established retrieval and ranking with an LLM’s ability to interpret themes.
- Model choice can vary without changing the executor’s contract. Asynchronous work and memory support interaction without forcing every step into the on-screen latency budget.
- Code-level controls validate policy and output structure. Scope the feature so useful behavior is reachable within serving and reliability constraints.

## Topics covered

- 1. Why an Intelligence Layer, Not a Bare LLM
- 2. System Architecture: Controller + Executor
- 3. Key Decision 1 & 2: Redesign Around LLMs, Make Existing Systems Composable
- 4. Key Decision 3 & 4: Plan-and-Execute, Stay Model-Agnostic
- 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory
- 6. Scope Discipline and What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]

## Source

[Original source](https://netflixtechblog.com/engineering-ai-discover-e244944cdc38)
