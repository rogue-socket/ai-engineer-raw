---
title: Audit Your Agent Files — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Audit Your Agent Files — Addy Osmani

## Overview

Osmani's thesis, stated as a TL;DR: a coding agent's configuration (`CLAUDE.md`, `AGENTS.md`, skills, hooks, memory) **has a half-life**. Models improve, harnesses gain new capabilities, codebases change—but the instructions written for an older, weaker setup stay behind, accumulating as bloat that raises token cost and can actively make the agent worse. Drawing on several recent empirical studies plus his own audit of his personal setup, he argues for treating agent configuration like code: periodically audited, pruned, and justified rather than endlessly appended to.

## Topics covered

- 1. Why Agent Configuration Rots
- 2. Do Personalized Skills Actually Help?
- 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help?
- 4. What Osmani Found Auditing His Own Setup
- 5. A Practical Cadence: Audit, Then Test Removal

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of **Audit your Agent files** (`[https://addyosmani.com/blog/audit-your-agent-files/](https://addyosmani.com/blog/audit-your-agent-files/)`), written by **Addy Osmani**, published on **2026-08-27** on addyosmani.com, focusing on prompting/skills, `CLAUDE.md`/`AGENTS.md` hygiene, harnesses/scaffolding, and research-backed guidance on what actually helps coding agents.

### High-Level Overview

Osmani's thesis, stated as a TL;DR: a coding agent's configuration (`CLAUDE.md`, `AGENTS.md`, skills, hooks, memory) **has a half-life**. Models improve, harnesses gain new capabilities, codebases change—but the instructions written for an older, weaker setup stay behind, accumulating as bloat that raises token cost and can actively make the agent worse. Drawing on several recent empirical studies plus his own audit of his personal setup, he argues for treating agent configuration like code: periodically audited, pruned, and justified rather than endlessly appended to.

### 1. Why Agent Configuration Rots

- **The classic failure loop:** Every time an agent steers wrong, people add another rule to `CLAUDE.md`/skills. The file balloons, adherence to any single rule drops, and people respond by adding *more* rules—treating the file as a full knowledge base instead of a short decision guide (*"Why agent configuration rots"*).
    
- **Quantified bloat across real repos:** A June study of 100 popular repositories found lint-related leakage in **62%**, context bloat in **42%**, and skill leakage in **35%**—with files commonly growing well past Anthropic's own ~200-line guidance, sometimes into the hundreds or thousands of lines, wasting tokens every single session (*"Why agent configuration rots"*).
    
- **Anthropic's own 80%+ cut, with caveats:** In "The new rules of context engineering," Anthropic reports removing more than 80% of Claude Code's system prompt for its Claude 5-generation models with no measurable loss on internal coding evaluations. Osmani is careful to flag this as not a universal target—the evaluations aren't public, and it's specific to particular models/harness—but takes the underlying lesson seriously: instruction value expires, so archive rather than endlessly append, and anything that must *always* hold should be encoded as a test, hook, or permission rather than left as prose the model might lose (*"Why agent configuration rots"*).
    
- **Common failure modes he found in his own files:** Overly long examples, content redundant with READMEs/package manifests/skill files, and a rule added every single time the agent made an error—a pattern that compounds without bound (*"Why agent configuration rots"*).
    

### 2. Do Personalized Skills Actually Help?

- **Personalization underperformed expectations:** A study testing whether turning a developer's own interaction history into a reusable personal skill improves Claude Code/Codex found that a skill built from *one* developer's history performed about as well as a skill borrowed from someone else entirely—while a generic skill built from many developers' aggregate history was more broadly useful (*"Do personalized skills help coding agents?"*).
    
- **Where personalization *did* help:** When the same specific preference recurred across several similar tasks. The caveat: the study used an LLM-based developer simulator, so Osmani treats this as promising, not conclusive (*"Do personalized skills help coding agents?"*).
    
- **Practical takeaway:** Start from a strong generic/community skill, add personal rules gradually and only once a preference has recurred—don't promote a one-off mention into permanent agent memory. He notes enterprises see more value in *team/org-level* skills (encoding shared engineering culture, compliance rules, internal tooling quirks) than purely individual personalization, since that compounds across many engineers (*"Do personalized skills help coding agents?"*).
    

### 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help?

- **No clear correctness gain across 288 runs:** A study testing whether `AGENTS.md`/`CLAUDE.md`-style context files improve Claude Code/Codex's ability to solve tasks ran 288 sessions across 17 real tasks and found no clear difference in *correctness* (*"Do context files help coding agents?"*).
    
- **But they do change *how* the agent works:** In one repo, a context file warning that the full test suite was slow led Claude to run more targeted tests and waste less time—it didn't get better at implementing the feature, but it followed the repo's workflow more efficiently. Osmani's distilled distinction: a context file can tell an agent about expensive commands, generated files, architectural boundaries, and project-specific safety rules—it can't teach subtle design judgment, since near-misses usually came down to implementation judgment that more prose wouldn't fix (*"Do context files help coding agents?"*).
    
- **Summaries lose detail that source code keeps:** A related study found prose summaries answered only 4 of 45 behavioral questions about code, versus 27 of 45 answered correctly from the source itself—because summaries smooth over exactly the small details that matter. His takeaway: keep context files focused on what the model genuinely can't infer from code (how to run checks, what's expensive, what must stay untouched, where unusual conventions live), skip generic "write clean code" advice, and point the agent at real code rather than descriptions of it (*"Do context files help coding agents?"*).
    

### 4. What Osmani Found Auditing His Own Setup

- **`/doctor` surfaced forgotten cruft:** Running Claude Code's `/doctor` hygiene command (which checks unused skills/MCP servers/plugins against their context cost, over-specified `CLAUDE.md`, slow hooks) turned up skills he'd completely forgotten installing—e.g., a pile of experimental "anti-slop" writing skills from several months earlier, with no idea whether they were conflicting, one overriding another, or all being silently ignored (*"What I found when I audited my own setup"*).
    
- **Installing ≠ keeping forever:** He cites someone on Twitter who pruned 250 installed skills down to 25. His framing: "installing a useful skill and keeping it forever are separate decisions" (*"Audit the quality, not just quantity"*).
    
- **A naming trap worth knowing:** Inside a Claude Code session, `/doctor` is the configuration audit; `claude doctor` run in a shell only prints installation diagnostics—explaining why some people report `/doctor` as "just a status check" when they ran the wrong form of the command (*"Auditing quality, not just quantity"*).
    
- **Skills don't dump their full body into every prompt:** An installed skill's name/description load for discovery within a listing budget that defaults to ~1% of the context window; the full body only loads on actual invocation—useful context for reasoning about how much skill bloat really costs per session (*"Auditing quality, not just quantity"*).
    
- **Review memory separately:** Auto-memory can retain stale preferences even after the project's config files are otherwise tidy, so Osmani reviews it via `/memory` as its own separate step, not assuming a `CLAUDE.md`/skill cleanup also cleans memory (*"Auditing quality, not just quantity"*).
    

### 5. A Practical Cadence: Audit, Then Test Removal

- **Run `/doctor` every couple of weeks to monthly**, auditing what still holds true in your setup (*"Audit on a cadence, then test removal"*).
    
- **Actually test deletion:** When you have time, instruct the agent to complete a task using *only* the raw model and harness, with no local skills at all, and see whether it's genuinely fine without them—rather than keeping installed skills as a trust crutch because you're unsure the underlying model/harness has gotten good enough to not need them (*"Audit on a cadence, then test removal"*).
    
- **Keep auditing quality and security, not just count:** Use tools like Anthropic's Skill Creator (which now includes evals/benchmark mode) and community `SKILL.md` quality/security auditors to check descriptions, triggers, steps, and examples are actually clear—hygiene is an ongoing practice, not a one-time cleanup (*"Audit on a cadence, then test removal"*).
    

[Audit your Agent files](https://addyosmani.com/blog/audit-your-agent-files/)

This article directly covers Addy Osmani's research-backed case for periodically auditing and pruning `CLAUDE.md`/`AGENTS.md` files, skills, and agent memory—citing studies on configuration bloat, personalized vs. generic skills, and whether context files improve correctness—plus his own practical cadence (`/doctor` runs, memory review, and testing whether skills can simply be removed).
