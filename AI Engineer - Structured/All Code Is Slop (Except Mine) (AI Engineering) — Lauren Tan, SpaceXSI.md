---
title: All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI

## Overview

Lauren Tan ("Potato"), an engineer on **Grokbot** at **SpaceXSI**, explains how her team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. Her core thesis is that high-volume AI coding succeeds not through "blind trust," but by investing in **earned trust** via deterministic code constraints, strong verification, and clean architecture so agents turn "slop" into reliable software [[01:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=85)], [[16:59](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1019)]. This half covers the specific codebase architecture and verification infrastructure that makes that possible.

## Topics covered

- 1. Engineering Setups & Codebase Architecture ("Gardening")
- 2. Harnesses, Scaffolding & Verification Loops

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

See the companion edition from the same source, [[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Developer Guide]].

See also the earlier [[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|combined summary]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/tan-all-code-is-slop-architecture-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of the architecture/infrastructure half of **All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI** (`[http://www.youtube.com/watch?v=O_zcc6Xl12g](http://www.youtube.com/watch?v=O_zcc6Xl12g)`), published on **2026-11-14** by **AI Engineer** (17m 32s). This half covers the harness, codebase-architecture, and formal-verification infrastructure Lauren Tan's Grokbot team built to let agents ship at volume without degrading the codebase; the day-to-day developer-practice half of this same talk (prompting rules, comment bans, nuance-trap elimination) is covered in the companion **Developer Guide** copy of this note.

### High-Level Overview

Lauren Tan ("Potato"), an engineer on **Grokbot** at **SpaceXSI**, explains how her team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. Her core thesis is that high-volume AI coding succeeds not through "blind trust," but by investing in **earned trust** via deterministic code constraints, strong verification, and clean architecture so agents turn "slop" into reliable software [[01:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=85)], [[16:59](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1019)]. This half covers the specific codebase architecture and verification infrastructure that makes that possible.

### 1. Engineering Setups & Codebase Architecture ("Gardening")

- **Codebase as a garden, not static monuments:** Code used to arrive a few PRs at a time; now hundreds of PRs arrive and agents treat the existing codebase as their biggest input [[03:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=213)], [[04:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=265)]. If workarounds, anti-patterns, or deprecated code sit in the repo, agents will copy them like weeds [[04:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=274)].
    
- **Dune framework & directory-enforced boundaries:** Tan built **Dune** (described as roughly like Next.js for Electron apps) for Grokbot [[05:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=304)]. To stop Electron agents from accidentally importing main-thread code into the renderer thread (causing jank/long tasks), they separate `electron-renderer` and `electron-main` directories and block cross-imports with dependency graph checks and lint rules [[06:15](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=375)].
    
- **Avoiding architecture mismatches:** She points to Cursor's Electron/VS Code vs. React architecture clash, where agents reached for imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as patches—causing heavy garbage collection and lag [[07:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=448)].
    
- **Outer-loop fuzzing & auto-fix PRs:** On new releases, Grokbot spins up a **Cursor** project to fuzz the build like a real user, open fix PRs for bugs found, and auto-merge them when the underlying codebase foundation is strong enough [[16:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=981)].
    

### 2. Harnesses, Scaffolding & Verification Loops

Tan outlines an **inverse pyramid** for agent environments: prioritize **deterministic code/architecture constraints** and **verification** first, with **prose (rules, skills, `AGENTS.md`)** as a lighter layer on top [[02:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=124)].

- **High token share on verification:** Citing a peer ("Cindy") whose verification spend rose to ~70% of daily tokens over six months, Tan notes that most of her own token usage goes to verification—and that agents make formerly expensive verification techniques practical [[11:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=711)], [[12:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=730)], [[12:45](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=765)].
    
- **Runtime verification, feature maps & custom CLIs:** Give agents ways to run and inspect the app themselves (such as Chrome DevTools protocol), paired with a **feature map** (shared user-facing vocabulary for UI elements) and reusable **custom CLIs** inside skills to cut token costs and stay testable [[10:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=602)], [[10:19](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=619)], [[10:37](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=637)].
    
- **Formal verification & property-based UI testing:** Grokbot uses **TLA+** to model-check multi-device/platform flows (like notifications), **Lean** to check properties/algorithms (such as avoiding jitter/flicker in a custom virtualization library), and **Bombadil** for property-based UI testing [[10:52](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=652)], [[11:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=665)], [[11:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=700)].
    
- **Reviewing artifacts instead of raw diffs:** With a **state chart** skill in her **pstack** plugin alongside screenshots, videos, and diagrams, code review shifts toward verifying behavior and state machines rather than manually inspecting every line of generated code [[09:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=590)], [[13:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=785)].
    

[All Code Is Slop (Except Mine) talk](https://www.youtube.com/watch?v=O_zcc6Xl12g)

This half of the talk directly covers the infrastructure behind Grokbot's high-volume agentic shipping: the Dune framework's directory-enforced architectural boundaries, an inverse-pyramid harness prioritizing deterministic constraints over prose, and formal/property-based verification tooling (TLA+, Lean, Bombadil) that lets code review shift from raw diffs to verified artifacts.
