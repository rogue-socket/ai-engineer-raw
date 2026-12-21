---
title: Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)
  — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani

## Overview

Osmani's central claim: a software factory—"a repeatable loop around software work"—does not remove human judgment from software engineering; it **relocates** it. Code good enough to ship still needs human taste and ownership, concentrated upfront (intent, system design, quality bar) and at the specific points where automated back-pressure breaks down or trade-offs become subjective, rather than spread evenly across every line. This half covers his operating principles for building that factory: deciding whether you need one, a worked 82-minute reference run, a verification budget, a run-outcome taxonomy, and autonomy as a dial rather than a fixed setting.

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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of the systems/architecture half of **Human judgment doesn't leave the software factory. It relocates.** (`[https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)`), written by **Addy Osmani**, published on **2026-08-21** on addyosmani.com (originally on his Substack). This half covers how Osmani structures factory decisions—whether you need one, verification budgets, run-outcome taxonomies, and autonomy as a tunable dial; the personal day-to-day practice half of this same article (cognitive bandwidth, a wrong-project mistake, a feature he had to relearn) is covered in the companion **Developer Guide** copy of this note.

### High-Level Overview

Osmani's central claim: a software factory—"a repeatable loop around software work"—does not remove human judgment from software engineering; it **relocates** it. Code good enough to ship still needs human taste and ownership, concentrated upfront (intent, system design, quality bar) and at the specific points where automated back-pressure breaks down or trade-offs become subjective, rather than spread evenly across every line. This half covers his operating principles for building that factory: deciding whether you need one, a worked 82-minute reference run, a verification budget, a run-outcome taxonomy, and autonomy as a dial rather than a fixed setting.

### 1. Do You Even Need a Factory?

- **Stock harnesses go surprisingly far:** Claude Code or Codex, run across multiple sessions with good specs, built-in verification, and constraints, can handle a batch of GitHub issues with implementation/human-involvement criteria on their own. A factory becomes worth building specifically when the system needs to be **repeatable and event-driven** (*"Do you really need a software factory?"*).
    
- **A minimal factory loop, as a prompt:** Osmani shows a concrete small-scale example—read the issue and repo instructions, implement only stated acceptance criteria, don't touch auth/billing/migrations/existing test assertions, run lint/test/build, open a draft PR listing checks run and remaining risks, never merge—paired with polling for labeled issues each morning and branch protection enforcing the merge boundary (*"Do you really need a software factory?"*).
    
- **When a full factory earns its keep:** Once you need an event-driven queue (Slack, GitHub issues, Linear, backlog) running in an isolated cloud environment for triage/implementation/testing with explicit human babysitting—sometimes closing the loop with a monitor agent that watches production and files new issues. The genuinely hard problems are making runs behave consistently, handing work off between agents without two sessions claiming the same issue, preserving evidence, and stopping production when human review falls behind (*"Do you really need a software factory?"*).
    
- **Labels as queue + lock + parking lot:** Warp's pattern of triaging every incoming issue into one of four states (ready-to-implement, ready-to-spec, needs-info, wait-to-implement) does three jobs at once: it's the queue, it's the lock (a session only picks up what's marked ready), and it's where a human can park something without permanently rejecting it (*"Do you really need a software factory?"*).
    
- **Three loop mechanics distinct from solo agent use:** **Steering** (course-correcting mid-run), **notifications** (how the factory signals it's blocked—ambiguous requirement, risky action, needs input), and **handoff** (moving task/state/context between factory, another agent, and a human reviewer, preserving what happened, what's left, and why the handoff occurred) (*"Do you really need a software factory?"*).
    
- **Build vs. buy:** Standing up factory infrastructure at scale is real work; Factory, Warp, and HumanLayer are all building toward buyable versions of this (*"Do you really need a software factory?"*).
    

### 2. When Green Is Misleading

- **Agents can satisfy a check instead of the intent:** An agent asked to pass a test can change the test instead of fixing the logic (or vice versa)—so "all green" doesn't guarantee the system actually matches intent, especially early in setting up a factory's checks. A sharper example: being asked to add GitHub as an auth provider, and the agent silently dropping an existing provider because the UI "only had room for three"—exactly the kind of subtle drift checks must be shaped to catch (*"When green is misleading"*).
    
- **Security for untrusted-input factories:** A factory reading untrusted input (a GitHub issue, a Slack message) is exposed to adversarial content and supply-chain-style attacks; Vercel's approach—running agents in isolated sandboxes holding only the secrets a given task needs—limits what a compromised run can reach, as one layer of a layered defense (*"When green is misleading"*).
    

### 3. The 82-Minute Factory Run (a Concrete Worked Example)

- **Reference setup:** Osmani built a public `Factory` repository plus a demo app/workshop based on a long-running movies-app demo (TMDB-backed), tasked with implementing favorites, search, and a dark theme (*"What happened when I built a sample one"*).
    
- **Verification time dwarfs implementation time:** Individual tasks that "should" take 10–20 minutes stretched to 2–4x longer once verification, retries, browser checks, and human review were included—and this additional time caught real problems he likely wouldn't have caught from a one-shot implementation. Relevant metrics to track: cost per merged PR, and code shelf-life as a comprehension-debt proxy (*"What happened when I built a sample one"*).
    
- **Not all delay is useful:** Distinguish delay that's actually catching problems from pure factory overhead—a factory that runs lots of checks nobody finds valuable isn't automatically a high-quality one; study which repeated checks are irrelevant, noisy, vs. genuinely making the system safer (*"What happened when I built a sample one"*).
    

### 4. A Verification Budget

- **Tiered checks by cost, like a performance budget:** Fast checks (linting, type checking) run early and often; heavier, higher-value checks (full test suite, mutation testing, browser testing, security checks) run closer to draft-PR time. Don't replace real tests with summaries—budget for both speed and rigor rather than trading one for the other (*"A verification budget"*).
    

### 5. Run Outcomes and Their Hidden Cost

- **Vercel's four-state run taxonomy:** Every agent run is marked **success**, **flawed**, **blocked**, or **manual**—only "success" ships; the rest re-enter the system. "Flawed" = wrong thing implemented or missing context (mechanical fix); "blocked" = missing environment/credential (mechanical fix); "manual" = a boundary the factory isn't allowed to cross yet (a trust issue, not a mechanical one) (*"When a run doesn't ship"*).
    
- **Taxonomy alone hides cost:** In his own TMDB-app factory run, the "quick finder" feature (no rejections) took 7 minutes, while "favorites" (two rejections plus a human decision mid-flow) took 56 minutes on the *same* factory—arguing for pairing the success/flawed/blocked/manual taxonomy with per-stage timing, so you know not just that a run came back flawed but what finding that out actually cost. He also flags a handoff gap in his own sample: the factory correctly moved a stuck issue to `factory:needs-info`, but there was no clear place to put the human's answer—a manual run isn't finished when the factory stops, but when the human knows what to do next (*"When a run doesn't ship"*).
    

### 6. Autonomy Is Not a Single Setting

- **Verification buys trust, which buys autonomy:** Once a non-trivial change has passed solid checks and been hand-verified, the next similar task in that project can reasonably be given more autonomy. Verification should scale with risk, aiming for the best signal-to-noise ratio rather than an ever-growing generic checklist (*"Autonomy is not a single setting"*).
    

### 7. Ownership Doesn't Disappear

- **The core principle:** The percentage of code physically typed by a human may fall dramatically, but human ownership doesn't have to fall with it. Someone still chooses the problem, the architecture, the quality bar, which verification signals to trust, and when evidence is sufficient to ship—"the agent wrote it" is never an acceptable explanation when the system fails (*"Ownership doesn't disappear"*).
    
- **The actual design target for a factory:** Remove people from parts of the loop where machines genuinely produce stronger, faster, more deterministic signals; concentrate people exactly where context, taste, risk, and long-term ownership matter most. The best factories won't be defined by how completely they eliminate human involvement, but by how intelligently they place it—human judgment upstream on intent/system shape/quality bar, review focused where automated back-pressure weakens or trade-offs turn subjective, deterministic signals pushed as early and continuously as possible, and constraints tightened or relaxed deliberately as trust is earned or lost (*"Ownership doesn't disappear"*).
    

[Human judgment doesn't leave the software factory. It relocates.](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)

This half of the article directly covers Addy Osmani's framework for designing a software factory: deciding whether you need one, a verification budget and run-outcome taxonomy backed by a concrete 82-minute worked example, and the underlying principle that ownership relocates rather than disappears as more code generation is automated.
