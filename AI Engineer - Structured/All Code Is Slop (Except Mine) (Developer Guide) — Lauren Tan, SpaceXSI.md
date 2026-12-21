---
title: All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI

## Overview

Introducing herself as **Potato** (also known as **Lauren Tan**), an engineer working on **Grokbot** at **SpaceXSI** (and previously involved in React/Cursor), she explains how she shipped **3,000 PRs** personally over the prior month—and how her Grokbot team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [[00:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12)], [[00:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=42)], [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. This half focuses on the concrete day-to-day habits and rules she applies when prompting and reviewing agent output.

## Topics covered

- 1. Coding Agents & How to Use AI for Coding
- 2. Prompting, Rules, Comments & Markdown Pitfalls
- 3. New-Age Developers

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]

See the companion edition from the same source, [[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|AI Engineering]].

See also the earlier [[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|combined summary]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/tan-all-code-is-slop-practice-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of the developer-practice half of **All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI** (`[http://www.youtube.com/watch?v=O_zcc6Xl12g](http://www.youtube.com/watch?v=O_zcc6Xl12g)`), published on **2026-11-14** by **AI Engineer** (17m 32s). This half covers the concrete day-to-day rules and habits Lauren Tan ("Potato") uses when prompting and reviewing coding-agent output; the architecture/infrastructure half of this same talk (Dune's directory boundaries, formal verification tooling, token-budgeted verification) is covered in the companion **AI Engineering** copy of this note.

### High-Level Overview

Introducing herself as **Potato** (also known as **Lauren Tan**), an engineer working on **Grokbot** at **SpaceXSI** (and previously involved in React/Cursor), she explains how she shipped **3,000 PRs** personally over the prior month—and how her Grokbot team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [[00:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12)], [[00:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=42)], [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. This half focuses on the concrete day-to-day habits and rules she applies when prompting and reviewing agent output.

### 1. Coding Agents & How to Use AI for Coding

- **Anyone can become a "coding machine":** Previously, massive output came from rare outliers (like Bret Taylor rewriting Google Maps in a weekend); now agents let developers scale output dramatically—provided quality is protected [[00:57](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=57)], [[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)].
    
- **Invest in the environment before automating:** If your inner coding loop produces slop, automating it just produces slop faster at high token cost [[15:38](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=938)]. Fix the codebase and verification loop first, then scale outer-loop automation [[15:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=912)].
    
- **Eliminate nuance traps by design:** Things requiring high nuance often produce slop when left to agents [[05:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=333)]. For example, banning `useEffect` in general product code (restricting it to framework internals) prevents a common class of agent misuse without needing manual code review [[05:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=339)].
    

### 2. Prompting, Rules, Comments & Markdown Pitfalls

- **Prefer deterministic checks over prose rules:** When an agent makes a mistake, turning the fix into a lint rule, type constraint, or architectural boundary is far more reproducible than adding another line to `AGENTS.md` or rules files [[03:13](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=193)].
    
- **Why agents misuse comments and markdown:** Agents can over-rotate on a small correction and treat it as an unbreakable dogma, or write justifications in comments/markdown/skills to rationalize shortcuts [[07:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=420)].
    
- **Banning 99% of comments:** Because comments easily go stale, aren't enforced, and can act as an "escape hatch" for rationalizing hard work, Grokbot banned 99% of comments—using lint rules with clear error messages to push agents to fix root causes instead [[08:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=501)], [[09:01](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=541)].
    

### 3. New-Age Developers

- **Changing role of the engineer:** Being a software engineer increasingly means acting like a **gardener** and **verifier**—shaping constraints, guardrails, and verification loops so high-velocity agent output stays clean, fast, and aligned with intent [[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)], [[04:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=258)], [[12:55](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=775)].
    
- **High velocity without chaos:** Shipping ~11,000 PRs in a month with ~227 contributors and daily client releases still yielded better startup, typing, chat-creation, and chat-switching speed in Grokbot when backed by strong guardrails and verification [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=879)].
    

[All Code Is Slop (Except Mine) talk](https://www.youtube.com/watch?v=O_zcc6Xl12g)

This half of the talk directly covers Lauren Tan's day-to-day rules for prompting and reviewing agent output—preferring deterministic checks over prose, banning comments as an escape hatch, eliminating nuance traps like `useEffect` misuse, and treating the engineer's role as gardener/verifier rather than line-by-line author.
