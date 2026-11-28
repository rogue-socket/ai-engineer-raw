---
title: Brownfield Agentic Engineering — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/brownfield-agentic-engineering/"
---
# Brownfield Agentic Engineering — Addy Osmani

## Overview

Osmani argues that in a brownfield system—where the repository is no longer a complete description of how the thing actually behaves, because institutional knowledge, duct tape, and other teams' expectations live outside the tree—agentic engineering is about **making hidden constraints visible and making cheap changes trustworthy**. Turn an agent loose unsupervised on an old codebase and you can get something that "works" while encoding the wrong system design and brittle tests. The article works through a set of concrete patterns: zones and blast radius, writing down only what code can't say, durable research artifacts, turning repeated corrections into harness rules, starting with zero-risk characterization work, migrating in complete units, and parallelizing only after the review bottleneck is solved.

## Evidence and implications

- Map areas by blast radius and write down the dependencies and expectations the code cannot tell the agent. Store research where later sessions can check it.
- Begin with characterization tests that record existing behavior. Migrate end-to-end units and preserve interface expectations for neighboring systems.
- Move repeated corrections into the harness when they can be verified. Increase parallelism once review and integration have capacity to absorb it.

## Topics covered

- 1. Zones & Blast Radius
- 2. What to Write Down, and How to Make Research Durable
- 3. When Instructions Become a Harness
- 4. Start With Zero-Risk Work: Characterization Tests
- 5. Migrate in Complete Units
- 6. What's Actually Changed, and Parallelizing Last
- 7. Measuring What Actually Matters

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

## Source

[Original source](https://addyosmani.com/blog/brownfield-agentic-engineering/)
