---
title: Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)
  — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/"
---
# Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani

## Overview

Osmani's central claim: a software factory—"a repeatable loop around software work"—does not remove human judgment from software engineering; it **relocates** it. Code good enough to ship still needs human taste and ownership, concentrated upfront (intent, system design, quality bar) and at the specific points where automated back-pressure breaks down or trade-offs become subjective, rather than spread evenly across every line. This half covers his operating principles for building that factory: deciding whether you need one, a worked 82-minute reference run, a verification budget, a run-outcome taxonomy, and autonomy as a dial rather than a fixed setting.

## Evidence and implications

- Factory design needs a verification budget and explicit run outcomes. A green run can still fail to match the requested behavior or impose hidden review cost.
- Place human judgment around intent, architecture, and quality criteria, then escalate during the run when evidence fails or the trade-off requires judgment.
- Adjust autonomy to a task’s consequences, reversibility, and available evidence. A worked 82-minute run illustrates an operating example, not a universal budget.

## Topics covered

- 1. Do You Even Need a Factory?
- 2. When Green Is Misleading
- 3. The 82-Minute Factory Run (a Concrete Worked Example)
- 4. A Verification Budget
- 5. Run Outcomes and Their Hidden Cost
- 6. Autonomy Is Not a Single Setting
- 7. Ownership Doesn't Disappear

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]

See the companion edition from the same source, [[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani|Developer Guide]].

## Source

[Original source](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)
