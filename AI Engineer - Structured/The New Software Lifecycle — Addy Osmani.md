---
title: The New Software Lifecycle — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/new-sdlc-vibe-coding/"
---
# The New Software Lifecycle — Addy Osmani

## Overview

This is Osmani's own curated pull-out of the ideas he considers most load-bearing from a Google whitepaper he co-wrote, skipping the "Day 1" basics (what an agent is, what vibe coding means) in favor of six specific ideas plus reusable figures: agents are mostly harness, not model; context engineering is the financial lever that decides your bill; verification is what separates vibe coding from engineering; each SDLC phase compresses unevenly; total cost of ownership (not velocity) is the real economic metric; and the same terminal workflow that produces a throwaway script can now produce a production agent.

## Evidence and implications

- Treat instructions, tools, orchestration, and safeguards as a versioned harness. Review what enters every request versus what can be loaded on demand.
- Use deterministic tests for known input-output cases, output evals for generated results, and trajectory evals when the tool path matters.
- Implementation can compress faster than architectural judgment or verification. Measure total cost of owning the change, including review, rework, and runtime cost.

## Topics covered

- 1. An Agent Is a Model Plus a Harness (Mostly Harness)
- 2. Context Engineering Is the Line Item That Decides Your Bill
- 3. Verification Is the Line Between Vibe Coding and Engineering
- 4. How Each SDLC Phase Actually Changes (Unevenly)
- 5. The Economics: Context and Routing Are Financial Levers
- 6. The Prototype Is Becoming the Production Agent
- 7. Adoption Numbers for Skeptics
- 8. Where to Start

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]

## Source

[Original source](https://addyosmani.com/blog/new-sdlc-vibe-coding/)
