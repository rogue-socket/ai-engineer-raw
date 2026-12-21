---
title: "Pocock vs Pstack vs Osmani: Which Skill Pack Wins?"
category: Developer Guide
speaker: Rob Shocks
organization: Switch Dimension
source_type: YouTube talk
source_channel: Rob Shocks - Switch Dimension
video_published: 2026-10-07
duration: 12m 54s
tags:
  - ai-engineering
  - skills
  - verification
  - risk-management
---
# Pocock vs Pstack vs Osmani: Which Skill Pack Wins?

## Overview

A comparison of three agent-skill philosophies: alignment-first design, verification-first investigation, and full-lifecycle process guardrails.

## Central claim

There is no universally best skill pack. The right level of ceremony depends on task risk, ambiguity, reversibility, and the evidence required before shipping.

## Key concepts and mechanisms

- **Alignment-first:** interrogate assumptions, form a shared design concept, then build thin vertical slices.
- **Proof-first:** investigate and verify in multiple modalities; a passing build is not sufficient evidence.
- **Lifecycle-first:** define, plan, build, verify, review, and ship with specialized reviewer roles.
- **Doubt-driven development:** use fresh context to challenge non-trivial claims and resist rationalized shortcuts.
- **Risk-scaled rigor:** avoid loading every skill or review stage for trivial work.

## Evidence and examples

- Osmani’s approach includes anti-rationalization tables and distinct review personas.
- Multi-agent isolation must cover infrastructure and data dependencies, not only Git branches.
- Each pack encodes established engineering principles such as vertical slices, tests, and understanding before deletion.

## Practical implications

Borrow mechanisms rather than adopting a pack wholesale. Match prompts, skills, reviews, and isolation to the consequence of being wrong.

## Limitations and open questions

The comparison is interpretive and the packs evolve rapidly. Local task outcomes and context costs should decide what remains in a team’s harness.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/shocks-skill-pack-comparison|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Pocock vs Pstack vs Osmani: Which Skill Pack Wins?** (`[http://www.youtube.com/watch?v=sU9MW8Ycq2M](http://www.youtube.com/watch?v=sU9MW8Ycq2M)`), published on **2026-10-07** by **Rob Shocks - Switch Dimension** (12m 54s), focusing on coding agents, engineering setups, prompting/skills/harnesses/scaffolding, and how developers use AI for coding.

  

### High-Level Overview

**Rob Shocks** compares three prominent agent skill ecosystems—**Matt Pocock's** skills, **Lauren Tan's** **Pstack** (from Cursor), and **Addy Osmani's** newly open-sourced skill pack (written after moving from Google to Anthropic)—to show what each optimizes for, how they encode engineering judgment into Markdown/skills, and why developers should match ceremony/tooling to task stakes rather than running everything at once [[00:00](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=0)], [[00:19](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=19)], [[01:06](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=66)], [[09:13](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=553)], [[10:02](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=602)].

  

### 1. Comparing the Three Skill Packs: Focus & Philosophy

- **Matt Pocock — Alignment & Design Concept First:** Focuses on making sure you and the agent agree on what is being built before writing code—centered on skills like `/grill-me` (relentless questioning with recommendations), ADRs/specs/tickets, thin vertical slices, and small composable skills rather than heavy frameworks [[01:44](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=104)], [[06:19](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=379)], [[06:51](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=411)].
    
- **Lauren Tan (`Pstack`) — Proof, Investigation & Verification:** Focuses on _can you prove it works?_ Rather than heavy upfront planning skills, it emphasizes investigation, multi-modal review, and swarms/arenas for gnarly bugs, migrations, or long-running tasks—treating passing builds alone as insufficient proof until verified in practice [[01:44](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=104)], [[07:05](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=425)], [[07:19](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=439)], [[08:35](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=515)].
    
- **Addy Osmani — Full SDLC Lifecycle & Guardrails:** Structures work across six stages (**define, plan, build, verify, review, ship**) with 25 skills and four reviewer personas (staff engineer, test engineer, security auditor, web performance auditor), plus commands like `/build-auto`, `/constraints`, `/web-perf`, and `/code-simplify`—fitting existing teams and full production lifecycles [[01:24](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=84)], [[02:27](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=147)], [[03:24](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=204)], [[07:25](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=445)].
    

### 2. Engineering Setups, Harnesses & Scaffolding Patterns

- **Anti-rationalization tables & "doubt-driven development":** Osmani's skills include **anti-rationalization tables** that anticipate common excuses agents use to skip steps (such as claiming something is "too simple to test" or "tested manually") paired with rebuttals, alongside **doubt-driven development** (spinning up a fresh context to challenge non-trivial claims during a build) [[03:40](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=220)], [[05:16](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=316)].
    
- **Classic engineering principles codified into instructions:** Across the packs, timeless engineering heuristics show up directly in agent rules—such as **Hyrum's Law** (API design), testing discipline ("if you liked it, put a test on it"), **Chesterton's fence** (don't delete code/logic until you understand why it exists), small commits, and vertical slices [[04:21](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=261)], [[05:38](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=338)], [[05:57](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=357)], [[06:05](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=365)].
    
- **Isolated environments for multi-agent work:** When running multiple agents, Shocks highlights isolating not just git/code branches, but also dependent infrastructure—databases, storage buckets, functions, auth, and gateways (using branching platforms like **Neon**)—so concurrent agents don't collide or touch production resources [[04:14](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=254)], [[04:45](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=285)], [[05:04](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=304)].
    

### 3. How to Use AI for Coding & Prune Your Stack

- **Match ceremony to risk/stakes:** Avoid installing 25 skills on every repo or running heavy multi-stage reviews for trivial changes like tweaking a button color—extra skill definitions bloat context and risk accidental auto-triggers [[09:21](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=561)], [[09:44](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=584)], [[09:49](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=589)], [[10:56](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=656)].
    
- **Scale rigor with task complexity:** Use quick visual checks for UI/prototyping, `/grill-me` + TDD for small/fuzzy features, phased specs/verification for larger features, and full review/doubt/security checks for high-stakes or irreversible production changes [[10:02](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=602)], [[10:31](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=631)].
    
- **Treat skill packs as textbooks, not dogma:** Borrow ideas from these packs, prune bloated `AGENTS.md`/skill files as models improve, and continuously refine your own personal/team harness when an agent makes a mistake [[09:26](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=566)], [[11:50](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=710)], [[12:18](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=738)].
    

[Pocock vs Pstack vs Osmani skill pack comparison](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DsU9MW8Ycq2M)

  

This video directly compares Matt Pocock's, Lauren Tan's (Pstack), and Addy Osmani's agent skill packs and explains how to structure coding-agent workflows and harnesses around real software engineering practices.