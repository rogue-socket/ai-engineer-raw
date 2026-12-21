---
title: Agentic Skill Decay — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Agentic Skill Decay — Addy Osmani

## Overview

Osmani's core claim: mastery still comes from doing the reps, but agents let you skip most of the struggle that used to *build* those reps (trying approaches, debugging failures, reading others' code), so building expertise now has to be **deliberate** rather than incidental. He frames good agent work as depending on two abilities—**deep expertise** (understanding the problem domain well enough to define a good outcome) and **applied judgment** (turning that into a clear, testable plan via context, constraints, tests, and verification)—and argues the practical skills to train are decision-making, specifying, steering, and verifying.

## Topics covered

- 1. The Reps That Build Expertise, and the Short-Circuit Agents Create
- 2. Use Agents Aggressively Anyway—But Know What You're Trading Away
- 3. Why the Next Generation Still Needs Expertise
- 4. Put the Lesson Where the Next Agent Can Find It
- 5. The Outer Loop

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-skill-decay|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of **Agentic Skill Decay** (`[https://addyosmani.com/blog/agentic-skill-decay/](https://addyosmani.com/blog/agentic-skill-decay/)`), written by **Addy Osmani**, published on **2026-08-31** on addyosmani.com, focusing on new-age developers, prompting/judgment, verification, and how to deliberately keep building expertise while using coding agents aggressively.

### High-Level Overview

Osmani's core claim: mastery still comes from doing the reps, but agents let you skip most of the struggle that used to *build* those reps (trying approaches, debugging failures, reading others' code), so building expertise now has to be **deliberate** rather than incidental. He frames good agent work as depending on two abilities—**deep expertise** (understanding the problem domain well enough to define a good outcome) and **applied judgment** (turning that into a clear, testable plan via context, constraints, tests, and verification)—and argues the practical skills to train are decision-making, specifying, steering, and verifying.

### 1. The Reps That Build Expertise, and the Short-Circuit Agents Create

- **How expertise used to form:** Osmani describes his own early career—forming a rough hypothesis, trying it, hitting failure, searching Stack Overflow/docs, and repeating—as the literal mechanism that built his JavaScript, C++, and graphics-performance expertise. Most of the judgment he uses today "came from thousands of small reps like these" (*"The reps I actually did"*).
    
- **The short-circuit:** Agents let you jump straight from problem to solution, skipping the explanations and trade-off reasoning that used to come along the way—which especially burdens engineers early in their careers, since plausible code can now arrive faster than their ability to judge it. AI labs are mostly optimized for fastest-outcome, not for teaching, unless you explicitly ask for that (*"The short-circuit"*).
    
- **A completed task is not automatically a learning rep:** Finishing a task just means the task is finished—not that you learned anything. Mistakes force reflection ("why did it go wrong?"); smooth successes don't. Osmani recommends proactively asking the agent to summarize key learnings during/after a build, especially in domains you're not expert in (he cites 3D graphics programming as his own example) (*"A completed task is not necessarily a rep"*).
    
- **Supporting data (Anthropic/Trio study):** A 2026 Anthropic study had junior engineers learn the Python library Trio; those using AI assistants scored 50% on a follow-up quiz vs. 67% for those working by hand. Within the AI-assisted group, the engineers who asked conceptual questions and requested explanations (rather than treating the model as a "code vending machine") did noticeably better—supporting the idea that *how* you use the agent, not whether you use it, determines whether you actually learn (*"A completed task is not necessarily a rep"*).
    
- **His own practice when learning something unfamiliar:** Form a hypothesis before prompting, ask "why," inspect the diff, predict what might fail, give the agent a concrete way to verify its own work, and occasionally work a small piece by hand—deliberately staying in the loop while the agent closes the task (*"A completed task is not necessarily a rep"*).
    

### 2. Use Agents Aggressively Anyway—But Know What You're Trading Away

- **No romanticizing manual typing:** Osmani explicitly doesn't advocate avoiding agents; he runs five to ten sessions some days, and once caught himself asking the wrong project to add dark mode—evidence that "agent throughput scales faster than my attention" (*"Use them aggressively anyway"*).
    
- **A concrete skill at risk—performance debugging:** He contrasts how performance optimization expertise used to be built (grinding through Chrome DevTools' performance/memory panels, forming hypotheses about flame-graph hotspots or GC pressure through trial and error) with today's flow, where a DevTools MCP can do the profiling and propose the fix directly—meaning that specific expertise builds up far less if you let the agent fully own that loop (*"A thousand hours in the performance panel"*).
    
- **Verification is the floor, imagination is the ceiling:** With agents, the barrier to building something ambitious (interactive 3D UI, generative visuals) has collapsed, but you still need the imagination to conceive of it and the expertise to verify it actually works (performance, interaction pattern, mobile behavior). He illustrates this with his own 3D album-site build (CD player, vinyl/tape player skeuomorphs) where initial agent output looked okay but had real interaction and mobile-performance problems only his prior expertise let him catch (*"You can only prompt what you can imagine"*).
    

### 3. Why the Next Generation Still Needs Expertise

- **Task-specific expertise predicts verified success:** An Anthropic study of ~400,000 Claude Code sessions found that even *intermediate* task-specific expertise increased the odds of reaching verified success, versus a more novice user—you don't need a decade of full-stack experience, but you do need enough domain understanding to recognize what "good" actually looks like (i.e., taste) (*"Does the next generation need the expertise?"*).
    
- **Skills/MCPs encode a workflow, not judgment:** "Skills and MCPs can encode a useful workflow. They cannot tell you when its assumptions no longer fit your system"—reinforcing why the Claude Code best-practices guide leading with verification (tests, screenshots, other concrete signals) matters more than a simple "task complete" summary (*"Does the next generation need the expertise?"*).
    
- **The return on expertise is rising, not falling:** Because the floor for producing *plausible* software has dropped so far, the premium on being able to judge whether something is good, maintainable, and safe to ship is going up, not down. Osmani gives his own text-editor side project as an example: a frontier model produced an "okay" UI with real issues (poor screen real-estate use, bad color contrast, bad scroll model) that only his accumulated UI expertise let him catch and fix (*"The return on expertise is going up"*).
    

### 4. Put the Lesson Where the Next Agent Can Find It

- **A dual loop—agent improves you, you improve the agent:** Every work session should ideally leave behind something durable (a lesson, test, lint rule, or memory entry), or each new session starts like "onboarding a new hire with amnesia," re-encountering the same subtleties about your business, product, and users (*"Put the lesson where the next agent can find it"*).
    
- **Chat memory isn't reliable; codify instead:** A useful lesson discovered mid-session can simply vanish once the chat window closes, especially after context compaction. Osmani's practice: after learning something (a subtle bug, a preference), spend a few minutes deciding whether it belongs in `lessons.md`, agent memory, or—better—a lint rule, type constraint, test, or documentation convention that doesn't depend on the model "remembering" anything (*"Put the lesson where the next agent can find it"*).
    
- **Caution against over-investing in markdown-as-memory:** While it's fine to capture preferences in markdown files, he warns against treating this as the *primary* strategy—every correction is a candidate for becoming a hard rule (test, lint, type, permission) rather than prose the model might lose or ignore.
    

### 5. The Outer Loop

- **What's left for engineers to own:** Invest in expertise and craftsmanship, do the reps, learn from mistakes, and use that judgment to write/refine plans, define what "done" means, and decide exactly where humans must stay in the loop for correctness, safety, or user impact. As engineering keeps moving up the abstraction stack, the scarcer resource becomes choosing *where* your limited time, taste, and judgment actually go (*"The outer loop"*).
    

[Agentic Skill Decay](https://addyosmani.com/blog/agentic-skill-decay/)

This article directly covers Addy Osmani's argument that coding agents remove the natural friction that used to build engineering expertise, why deliberate practices (hypothesizing before prompting, asking for explanations, codifying lessons into tests/lint rules) are now required to keep building judgment, and why task-specific expertise (backed by Anthropic's Trio study and 400K-session analysis) remains the strongest predictor of getting good, verified results from an agent.
