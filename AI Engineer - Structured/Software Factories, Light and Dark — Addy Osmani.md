---
title: Software Factories, Light and Dark — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/software-factories/"
---
# Software Factories, Light and Dark — Addy Osmani

## Overview

Osmani defines a **software factory** as "harnessing loops at scale," and frames the central choice as **light vs. dark**: run the loop with humans still reading and judging (light factory—trading speed for retained understanding) or let agents scope/build/ship code with nobody really reading it (dark factory). His core argument, building on Horthy's talk: generation, tests, and scanning are all near-zero-cost at scale, but **verification is the one box that stubbornly resists scaling**—so the real engineering problem isn't producing more code, it's deciding which loops have earned full automation and which still need a human in the loop, and *where in the pipeline* that human judgment should sit.

## Evidence and implications

- A loop performs a bounded job, a harness supplies the environment and checks, and a factory coordinates many such loops with intake and review gates.
- Autonomous execution works best when verification is cheap and dependable. Comprehension debt can grow despite passing tests when no human can explain what shipped.
- Move human judgment upstream for design and architectural decisions. Test seams, types, and component boundaries provide continuing feedback.

## Topics covered

- 1. The Three-Layer Stack: Loop → Harness → Factory
- 2. What "Dark" Actually Means, and Why It's Tempting
- 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough
- 4. The Bottleneck Was Never Generation
- 5. Turning the Lights Back On
- 6. What Actually Earns a Loop "Dark" (Fully Automated) Status
- 7. Loops, Graphs, or State Machines?
- 8. Where the Human Actually Goes

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

## Source

[Original source](https://addyosmani.com/blog/software-factories/)
