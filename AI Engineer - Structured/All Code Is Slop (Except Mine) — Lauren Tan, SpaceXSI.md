---
title: All Code Is Slop (Except Mine)
speaker: Lauren Tan
organization: SpaceXSI
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-14
duration: 17m 32s
tags:
  - ai-engineering
  - coding-agents
  - architecture
  - verification
---
# All Code Is Slop (Except Mine)

## Overview

A thesis on high-velocity AI coding: quality comes from architecture and deterministic verification that make bad paths hard or impossible, not from asking agents to be careful.

## Central claim

Scale agent output only after building a codebase “garden” with enforceable boundaries and strong verification. Prose rules are the weakest layer of control.

## Key concepts and mechanisms

- **Inverse pyramid:** deterministic architecture and verification first; rules, skills, and markdown guidance above them.
- **Codebase gardening:** remove legacy patterns and workarounds that agents would otherwise copy.
- **Architectural constraints:** use directories, dependency checks, type rules, and linting to remove nuance traps.
- **Artifact-based review:** review screenshots, videos, diagrams, and state machines—not only generated diffs.

## Evidence and examples

- The Grokbot team reportedly shipped 11,000 PRs/month across 227 contributors with a roughly 0.5% revert rate.
- A ban on general-product-code useEffect use removes a repeated misuse path.
- Runtime inspection, formal methods, and property-based UI testing broaden what agents can verify.

## Practical implications

When an agent repeatedly fails in the same way, make the correct path executable or enforced. Invest verification tokens where human review cannot scale.

## Limitations and open questions

Strong constraints can make a codebase less flexible if designed poorly. The approach assumes enough engineering investment to build and maintain high-signal checks.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

This is the original combined summary. The categorized editions cover separate aspects of the same talk.

- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Developer Guide]]
- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|AI Engineering]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/tan-all-code-is-slop-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI** (`[http://www.youtube.com/watch?v=O_zcc6Xl12g](http://www.youtube.com/watch?v=O_zcc6Xl12g)`), published on **2026-11-14** by **AI Engineer** (17m 32s), focusing on coding agents, engineering setups, prompting/rules, harnesses/verification scaffolding, new-age developers, and how to use AI for coding.

  

### High-Level Overview

Introducing herself as **Potato** (also known as **Lauren Tan**), an engineer working on **Grokbot** at **SpaceXSI** (and previously involved in React/Cursor), she explains how she shipped **3,000 PRs** personally over the prior month—and how her Grokbot team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [[00:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12)], [[00:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=42)], [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. Her core thesis is that high-volume AI coding succeeds not through "blind trust," but by investing in **earned trust** via deterministic code constraints, strong verification, and clean architecture so agents turn "slop" into reliable software [[01:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=85)], [[16:59](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1019)].

  

### 1. Coding Agents & How to Use AI for Coding

- **Anyone can become a "coding machine":** Previously, massive output came from rare outliers (like Bret Taylor rewriting Google Maps in a weekend); now agents let developers scale output dramatically—provided quality is protected [[00:57](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=57)], [[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)].
    
- **Invest in the environment before automating:** If your inner coding loop produces slop, automating it just produces slop faster at high token cost [[15:38](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=938)]. Fix the codebase and verification loop first, then scale outer-loop automation [[15:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=912)].
    
- **Eliminate nuance traps by design:** Things requiring high nuance often produce slop when left to agents [[05:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=333)]. For example, banning `useEffect` in general product code (restricting it to framework internals) prevents a common class of agent misuse without needing manual code review [[05:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=339)].
    
- **Outer-loop fuzzing & auto-fix PRs:** On new releases, Grokbot spins up a **Cursor** project to fuzz the build like a real user, open fix PRs for bugs found, and auto-merge them when the underlying codebase foundation is strong enough [[16:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=981)].
    

### 2. Engineering Setups & Codebase Architecture ("Gardening")

- **Codebase as a garden, not static monuments:** Code used to arrive a few PRs at a time; now hundreds of PRs arrive and agents treat the existing codebase as their biggest input [[03:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=213)], [[04:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=265)]. If workarounds, anti-patterns, or deprecated code sit in the repo, agents will copy them like weeds [[04:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=274)].
    
- **Dune framework & directory-enforced boundaries:** Tan built **Dune** (described as roughly like Next.js for Electron apps) for Grokbot [[05:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=304)]. To stop Electron agents from accidentally importing main-thread code into the renderer thread (causing jank/long tasks), they separate `electron-renderer` and `electron-main` directories and block cross-imports with dependency graph checks and lint rules [[06:15](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=375)].
    
- **Avoiding architecture mismatches:** She points to Cursor's Electron/VS Code vs. React architecture clash, where agents reached for imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as patches—causing heavy garbage collection and lag [[07:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=448)].
    

### 3. Prompting, Rules, Comments & Markdown Pitfalls

- **Prefer deterministic checks over prose rules:** When an agent makes a mistake, turning the fix into a lint rule, type constraint, or architectural boundary is far more reproducible than adding another line to `AGENTS.md` or rules files [[03:13](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=193)].
    
- **Why agents misuse comments and markdown:** Agents can over-rotate on a small correction and treat it as an unbreakable dogma, or write justifications in comments/markdown/skills to rationalize shortcuts [[07:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=420)].
    
- **Banning 99% of comments:** Because comments easily go stale, aren't enforced, and can act as an "escape hatch" for rationalizing hard work, Grokbot banned 99% of comments—using lint rules with clear error messages to push agents to fix root causes instead [[08:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=501)], [[09:01](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=541)].
    

### 4. Harnesses, Scaffolding & Verification Loops

Tan outlines an **inverse pyramid** for agent environments: prioritize **deterministic code/architecture constraints** and **verification** first, with **prose (rules, skills, `AGENTS.md`)** as a lighter layer on top [[02:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=124)].

- **High token share on verification:** Citing a peer ("Cindy") whose verification spend rose to ~70% of daily tokens over six months, Tan notes that most of her own token usage goes to verification—and that agents make formerly expensive verification techniques practical [[11:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=711)], [[12:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=730)], [[12:45](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=765)].
    
- **Runtime verification, feature maps & custom CLIs:** Give agents ways to run and inspect the app themselves (such as Chrome DevTools protocol), paired with a **feature map** (shared user-facing vocabulary for UI elements) and reusable **custom CLIs** inside skills to cut token costs and stay testable [[10:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=602)], [[10:19](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=619)], [[10:37](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=637)].
    
- **Formal verification & property-based UI testing:** Grokbot uses **TLA+** to model-check multi-device/platform flows (like notifications), **Lean** to check properties/algorithms (such as avoiding jitter/flicker in a custom virtualization library), and **Bombadil** for property-based UI testing [[10:52](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=652)], [[11:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=665)], [[11:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=700)].
    
- **Reviewing artifacts instead of raw diffs:** With a **state chart** skill in her **pstack** plugin alongside screenshots, videos, and diagrams, code review shifts toward verifying behavior and state machines rather than manually inspecting every line of generated code [[09:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=590)], [[13:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=785)].
    

### 5. New-Age Developers

- **Changing role of the engineer:** Being a software engineer increasingly means acting like a **gardener** and **verifier**—shaping constraints, guardrails, and verification loops so high-velocity agent output stays clean, fast, and aligned with intent [[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)], [[04:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=258)], [[12:55](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=775)].
    
- **High velocity without chaos:** Shipping ~11,000 PRs in a month with ~227 contributors and daily client releases still yielded better startup, typing, chat-creation, and chat-switching speed in Grokbot when backed by strong guardrails and verification [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=879)].