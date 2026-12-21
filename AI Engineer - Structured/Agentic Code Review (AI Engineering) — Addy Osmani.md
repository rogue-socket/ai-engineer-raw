---
title: Agentic Code Review (AI Engineering) — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Agentic Code Review (AI Engineering) — Addy Osmani

## Overview

Osmani's thesis: as coding agents get extraordinarily good, the hard part of engineering has moved from **writing** code to **deciding whether to trust it**, making review the most leveraged skill in software right now. This half backs that with four independent 2026 datasets showing output up sharply while quality and reviewability fall, reframes what review is structurally *for* once an agent's reasoning is discarded before it reaches a human, and covers what this means for anyone running a team.

## Topics covered

- 1. What the 2026 Data Actually Shows
- 2. What Review Is Actually For Now
- 3. Should We Just Let AI Review More of It? (The System-Design Question)
- 4. What This Means if You Run a Team
- 5. Closing Thesis

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

See the companion edition from the same source, [[AI Engineer - Structured/Agentic Code Review (Developer Guide) — Addy Osmani|Developer Guide]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-evidence|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of the data/organizational half of **Agentic Code Review** (`[https://addyosmani.com/blog/agentic-code-review/](https://addyosmani.com/blog/agentic-code-review/)`), written by **Addy Osmani**, published on **2026-06-15** on addyosmani.com. This half covers the 2026 industry data on what AI-generated code is actually doing to review load and quality, what review is structurally for now that agents can reason but discard that reasoning, and the organizational economics of review capacity; the tactical day-to-day checklist half of this same article is covered in the companion **Developer Guide** copy of this note.

### High-Level Overview

Osmani's thesis: as coding agents get extraordinarily good, the hard part of engineering has moved from **writing** code to **deciding whether to trust it**, making review the most leveraged skill in software right now. This half backs that with four independent 2026 datasets showing output up sharply while quality and reviewability fall, reframes what review is structurally *for* once an agent's reasoning is discarded before it reaches a human, and covers what this means for anyone running a team.

### 1. What the 2026 Data Actually Shows

- **Faros AI (22,000 developers, 4,000 teams, March 2026):** As teams moved from low to high AI adoption—throughput genuinely rose, but: code churn **+861%**, incidents-to-PR ratio **+242.7%**, per-developer defect rate **9%→54%**, median review duration **+441.5%**, and PRs merged with **zero review +31.3%**. Critically, mature, disciplined engineering teams were hit just as hard—good process didn't protect them because volume arrived faster than any process was built to absorb (*"What the 2026 data actually shows"*).
    
- **CodeRabbit (470 OSS PRs, Dec 2025):** AI-coauthored changes carried ~1.7x more issues than human-only ones—logic/correctness problems up ~75%, security issues 1.5–2x more common, readability problems more than tripling. Their AI director called these "predictable, measurable weaknesses"—meaning review (human or automated) can be aimed straight at them (*"What the 2026 data actually shows"*).
    
- **GitClear:** Daily AI users produce ~4x the raw output of non-users, but measured against their own prior-year output, the real productivity gain is only **~12%**—roughly 4x the code for a tenth more delivered value, with all four times still needing review. Even some of that 12% is flagged as selection bias (stronger developers concentrated in the AI cohort) (*"What the 2026 data actually shows"*).
    
- **GitHub Copilot review:** Over 60 million reviews run (10x increase in under a year), with more than 1 in 5 reviews on the platform now involving an agent—no longer niche (*"What the 2026 data actually shows"*).
    
- **Vendor caveat flagged explicitly:** CodeRabbit and Faros both sell into this market, so their framing isn't disinterested—but the effect sizes are large and consistent across unrelated sources (*"What the 2026 data actually shows"*).
    

### 2. What Review Is Actually For Now

- **Intent used to come free; now it has to be reconstructed:** When a human wrote code, their reasoning lived in their head and review meant checking that reasoning. Agents do reason, often visibly, but that reasoning is usually discarded the moment the diff is produced—so review shifts from checking visible reasoning to reconstructing intent that was never written down, which is slower (unsurprising given the 441% review-time increase) (*"What review is actually for now"*).
    
- **"The first human being to ever lay eyes on this code":** A 2026 paper, *AI Slop and the Software Commons* (1,154 posts across 15 Reddit/HN threads), surfaces this exact developer quote—review "wasn't built to recover missing intent." Osmani's fix: have the agent state what it was trying to do and what it ruled out, captured as a decision log on the PR—a tooling problem, and tooling problems get solved (*"What review is actually for now"*).
    
- **AI reviewing AI isn't a complete answer:** A second model catches real bugs, and you should run one—but it can't supply human judgment about whether this is the right change to build in the first place. That judgment stays with a person (*"What review is actually for now"*).
    

### 3. Should We Just Let AI Review More of It? (The System-Design Question)

- **The honest framing:** The machine is already reviewing more code than humans are (zero-review merges up 31%, review times up triple digits)—the real question isn't "should we let AI review more" but whether teams are deliberate about that fact or pretending otherwise (*"Should we just let AI review more of it?"*).
    
- **The danger of a fully closed loop:** When an agent writes code, another reviews it, and a third judges it, you get a closed loop of models with correlated blind spots (especially from the same model family) confidently agreeing with each other in the same places—"a confident 'looks good' with no human anywhere in it is borrowed confidence" (*"Should we just let AI review more of it?"*).
    
- **Where the human relocates:** Not reading every diff, but owning: accountability (you can't page a model at 3am), judging whether this is the *right* change to build (distinct from whether the code is correct), high-blast-radius gates, and the "awkward gap"—behavior nobody specified, since a model reviews the code that exists and rarely flags the requirement nobody wrote down. "Human in the loop" becomes "human **on** the loop": sampling, spot-checking, auditing rather than reading every PR (*"Should we just let AI review more of it?"*).
    

### 4. What This Means if You Run a Team

- **Review capacity is a real resource, not freed-up slack:** Faros is direct that QA/review work rises even as output rises—cutting headcount because "AI made us faster" is dangerous unless the review gap is closed first. The senior-engineer review-time tax (up triple digits) falls hardest on the people a team can least afford to bottleneck, and it's invisible to any metric that only counts merged PRs. Open-source maintainers hit this wall first; companies are next (*"What this means if you run a team"*).
    

### 5. Closing Thesis

- **Writing got cheap; understanding didn't.** Code review didn't become less important when agents arrived—it became the central activity, since the durable advantage is the system that lets you trust what was written, not the speed of generation. As Osmani paraphrases Simon Willison: "your job is to deliver code you have proven to work"—agents haven't changed that, they've made proving it the center of the job rather than an afterthought (*"Writing got cheap, understanding didn't"*).
    

[Agentic Code Review](https://addyosmani.com/blog/agentic-code-review/)

This half of the article directly covers the data-backed case (Faros, CodeRabbit, GitClear, GitHub) that review—not generation—is now software's binding constraint, why review's structural purpose shifted once agent reasoning stops reaching the PR, and what sustaining review capacity means for a team's economics as agent-generated PR volume scales.
