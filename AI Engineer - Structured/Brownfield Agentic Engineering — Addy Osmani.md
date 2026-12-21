---
title: Brownfield Agentic Engineering — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Brownfield Agentic Engineering — Addy Osmani

## Overview

Osmani argues that in a brownfield system—where the repository is no longer a complete description of how the thing actually behaves, because institutional knowledge, duct tape, and other teams' expectations live outside the tree—agentic engineering is about **making hidden constraints visible and making cheap changes trustworthy**. Turn an agent loose unsupervised on an old codebase and you can get something that "works" while encoding the wrong system design and brittle tests. The article works through a set of concrete patterns: zones and blast radius, writing down only what code can't say, durable research artifacts, turning repeated corrections into harness rules, starting with zero-risk characterization work, migrating in complete units, and parallelizing only after the review bottleneck is solved.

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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of **Brownfield Agentic Engineering** (`[https://addyosmani.com/blog/brownfield-agentic-engineering/](https://addyosmani.com/blog/brownfield-agentic-engineering/)`), written by **Addy Osmani**, published on **2026-09-14** on addyosmani.com, focusing on engineering setups, harnesses/scaffolding, verification, and migration practice for running coding agents against old, legacy ("brownfield") codebases.

### High-Level Overview

Osmani argues that in a brownfield system—where the repository is no longer a complete description of how the thing actually behaves, because institutional knowledge, duct tape, and other teams' expectations live outside the tree—agentic engineering is about **making hidden constraints visible and making cheap changes trustworthy**. Turn an agent loose unsupervised on an old codebase and you can get something that "works" while encoding the wrong system design and brittle tests. The article works through a set of concrete patterns: zones and blast radius, writing down only what code can't say, durable research artifacts, turning repeated corrections into harness rules, starting with zero-risk characterization work, migrating in complete units, and parallelizing only after the review bottleneck is solved.

### 1. Zones & Blast Radius

- **Green / yellow / red zones:** Map the codebase by sensitivity and quality—green is safe, well-tested, isolated code agents can work on in a tight loop; yellow is mixed-quality code agents can change *after* characterization tests exist; red is sensitive code (auth, billing, permissions, payroll) where unsupervised rewrites are off-limits (*"Zones"*).
    
- **Three rules that make zones operational, not just metaphorical:** (1) a person draws the zone map, never the agent—left alone, an agent gravitates to the scariest file because it has the most interesting names; (2) zones only move up (yellow→green) once characterization tests exist *and* the module owner has reviewed the agent's first changes; (3) the zone dictates the verb—green is a tight loop, yellow is tests-first, red is human-paired on every step or the work doesn't happen (*"Zones"*).
    
- **Autonomy should track blast radius, not model confidence:** A model's confidence in its own output is a poor proxy for how much autonomy it should be given; that should instead follow blast radius, observability, and recoverability (*"Write down what the code can't say"*).
    

### 2. What to Write Down, and How to Make Research Durable

- **Write down only what the code can't say:** Agents already infer a lot from the code itself—conventions, patterns, structure. What's actually worth capturing in prose is the non-obvious: business/team-specific nuance, trade-offs behind why the system is shaped a certain way, unenforced guidelines, domain rules, external constraints, and the historical reasoning behind counter-intuitive implementations. Nothing else (*"Write down what the code can't say"*).
    
- **A durable comprehension memo for yellow/red work:** For riskier work, run a separate read-only exploration pass that produces a short, citation-backed memo (entry points, owners, callers, existing abstractions, tests, production signals, relevant history, open questions)—because otherwise an agent's exploration dies with the session, and the next agent re-does the same archaeology. Chat history and compaction are not a reliable system of record (*"Make the research survive the session"*).
    
- **Clean-context planning and review:** After research, start planning fresh: ask which files each plausible approach touches, which invariants it preserves, how it could be reversed—then a human picks the path. Implementation should stop if it discovers the map was wrong. Review should also start from a clean context and work backward from acceptance criteria, since a clean reviewer more easily notices when a test proves the implementation but misses the actual requirement (*"Make the research survive the session"*).
    

### 3. When Instructions Become a Harness

- **Instructions vs. skills vs. plugins vs. harness:** Instructions record unusual repo facts; skills package reusable procedures (e.g., checking blast radius, verifying a schema change); plugins provide governed access to things like an ownership catalog or incident archive. The harness is the full working environment—context, tools, permissions, tests, logs, recovery—and a factory schedules many dependable loops with durable state, handing novel cases back to humans (*"When instructions become a harness"*).
    
- **The practical test for a repeated mistake:** If you quietly repair a diff by hand, the next session repeats the same mistake. When the same review comment recurs, convert it into a lint rule, hook, type, test, or skill—reserve prose only for constraints that genuinely can't be enforced mechanically. A deny rule, scoped credential, or CI check doesn't need to "remember"; over time the harness becomes a record of failures the team decided not to pay for twice (*"When instructions become a harness"*).
    

### 4. Start With Zero-Risk Work: Characterization Tests

- **Lock today's behavior before changing it:** Rather than opening with an ambitious rewrite, start with zero-risk work—generating **characterization tests** that pin down a module's actual current behavior, ugly parts included, since in an old system some "ugly" behavior is exactly what the business runs on, and an agent will happily "fix" it behind a green suite if nobody pins it down first (*"Start with zero-risk work"*).
    
- **Netflix's replay/shadow-traffic pattern for surfaces with no honest unit suite:** For a homepage-class surface where no reliable unit suite exists, replay and shadow production traffic against both the old and new paths, diff the payloads, and only promote the new path once they match—don't guess, run both and compare (*"Start with zero-risk work"*).
    
- **Don't let the same session both write and pass its own tests:** If an agent both authors the characterization tests and makes them pass, you risk a green suite that encodes the implementation you just invented, not the original behavior. Pin behavior first, in a separate pass or by a person, then let the agent work (*"Start with zero-risk work"*).
    
- **A personal anecdote on production-only surfaces:** Osmani recounts being called in to fix a completely broken AOL.com homepage with dozens of departments owning different components/scripts/A/B tests and no unit coverage across much of it—forcing manual user-testing as the actual gate. His point: agents don't remove the "dozens of departments" problem, they just make it cheaper to *attempt* a change against it; a surface only production traffic really understands is a red zone by definition until you've built a stand-in for that traffic (*"Start with zero-risk work"*).
    

### 5. Migrate in Complete Units

- **A migration isn't done until the old path is gone:** Half-finished migrations confuse agents—search returns the old approach in 40 files, the replacement in 12, and a shim presenting both as current, giving the agent contradictory precedent. Finish one route end-to-end (including deleting the old path) rather than converting 30 files and leaving both patterns alive; if deletion is a future ticket, the unit isn't complete (*"Migrate in complete units"*).
    
- **"Migration Blindness":** Tests can stay green while a replacement still silently calls the legacy implementation underneath. SWE Refactor Bench names this failure mode; across 520 agent runs, only 28 passed its full migration audit, behavioral tests, and independent verification (*"Migrate in complete units"*).
    
- **Codemods over ad hoc agent edits for routine changes:** If a codemod can handle the mechanical change, use the agent to help write and verify the codemod itself, and reserve agent attention for the exception queue. Stripe's own TypeScript migration (no agents involved) is cited as a model precisely because the durable artifact was the migration *machine*, not a pile of one-off diffs (*"Migrate in complete units"*).
    
- **Evidence from real large migrations:** Bun's Zig-to-Rust port (~50 workflows over 11 days across a 535,000-line codebase) used two adversarial reviewers per generated unit and the full pre-existing test suite as the merge gate—with hours invested in a Zig-to-Rust idiom porting guide *before* any agent ran. Anthropic reportedly stress-tests its own migration rulebook on a disposable mini-migration and discards the trial output before the real run. A controlled VB6-to-C# study found 92% behavioral equivalence on simple features vs. 47% on complex ones, showing unit size is the real lever—predating agents entirely, as in Stripe's 3.7M-line TypeScript migration (no agents, months of codemod work) and Google's large-scale-changes practice of keeping atomic changes small as codebases grow. Spotify now reports 650+ agent PRs merged monthly on Backstage rails built years earlier. Asana cleared a multi-year Enzyme backlog in two weeks for ~$12,000 in model/infra cost—a vendor-reported generation cost, not a controlled savings study, but still built on the same structure: a narrow mechanical migration, a pre-existing test suite, humans reviewing every change (*"The lessons from bigger migrations"*).
    

### 6. What's Actually Changed, and Parallelizing Last

- **Cheaper trials, same evidentiary bar:** Agents have changed the price of trying several plausible implementations in parallel (e.g., CTOs letting teams attempt the same rewrite in multiple languages/frameworks and compare), but they haven't changed the evidence required to actually choose one. Shopify rebuilt its Shop consumer app from React Native to native Swift/Kotlin in 12 weeks using a small team and agent-gated, screen-sized checkpoints—while the much larger merchant app remains the harder brownfield problem on the same gates, just a longer clock (*"What's actually changed"*).
    
- **Parallelize only after the review bottleneck is solved:** More generated code should mean *more selective* human review, not less human ownership. Parallelism multiplies whatever bottleneck already exists: automated verification can handle five checked changes, but one senior engineer reading every line just gets a fragmented, eventually ceremonial review queue. Favor automated review that leads with intent, changed invariants, test results, parity mismatches, and the rollback route—routing human attention first to the largest blast radius and weakest oracle. Worktrees isolate changes, not behavior (they can still share Git metadata, credentials, local services, network access), so unattended agents touching untrusted content need stronger sandboxes and scoped credentials than "trusted work" does (*"Parallelize last"*).
    

### 7. Measuring What Actually Matters

- **Track outcomes, not line counts:** Lines generated says nothing about whether the codebase improved. Better signals: lead time, review minutes, human interventions, escaped defects, rollbacks, oracle mismatches, and suppressions left behind. For a migration specifically: remaining old imports, traffic share on the new path, parity mismatches, and legacy dependencies actually removed—a green suite with all traffic still on the old path is busywork (*"Agents put a price on ambiguity"*).
    
- **Agents make tribal cost visible, not new:** The cost of undocumented tribal conventions was always being paid—in onboarding, review, incident recovery. Agents simply make more of that cost countable, strengthening the case for maintenance work teams already knew was valuable. The goal for the next "homepage incident" is for the agent to leave behind more than a repair: a synthetic user journey, an ownership record, and a regression test (*"Agents put a price on ambiguity"*).
    

[Brownfield Agentic Engineering](https://addyosmani.com/blog/brownfield-agentic-engineering/)

This article directly covers Addy Osmani's playbook for running coding agents against legacy codebases: zone-based blast-radius mapping, durable research artifacts, converting repeated corrections into harness rules, characterization-test-first migration, completing migrations in whole units, and measuring outcomes (not line counts) with evidence drawn from Netflix, Stripe, Bun, Anthropic, Spotify, Asana, and Shopify's own migration efforts.
