---
title: How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason
  Varbedain, Uday Kiran Medisetty, Uber
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber

## Overview

Three Uber engineers—**Andrew Mager** (Staff Engineer, Frontier Tech Labs), **Jason Varbedain** (Sr Staff Engineer, Mobility Applied AI), and **Uday Kiran Medisetty** (VP, Distinguished Engineer)—detail how Uber scaled its internal "agent skills" marketplace from 1 skill (October 2025) to more than 5,000 in a year, with agents invoking skills over **1 million times a month**. The post covers how skills are packaged, distributed across every agent surface via a unified CLI (`aifx`), measured for cost and quality, systematically evaluated and ablated, and continuously improved through agents that file their own "papercut" bug reports.

## Topics covered

- 1. What a Skill Is & How It Loads
- 2. Engineering Setups: Distribution Across Every Agent
- 3. Prompting & Skills: Spec-First Authoring and a Code-Smell Linter
- 4. Harnesses & Verification: Evals, Ablation, and Cost Control
- 5. Cost Engineering: Measuring and Reducing What a Skill Spends
- 6. Code Mode: Use Code Over LLMs When You Can
- 7. Continuous Improvement: Agents Filing Their Own Bugs
- 8. What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber** (`[https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/](https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/)`), published on **2026-11-24** on Uber's Engineering blog, focusing on engineering setups, prompting/skills, harnesses/scaffolding, and verification/evaluation at enterprise scale.

### High-Level Overview

Three Uber engineers—**Andrew Mager** (Staff Engineer, Frontier Tech Labs), **Jason Varbedain** (Sr Staff Engineer, Mobility Applied AI), and **Uday Kiran Medisetty** (VP, Distinguished Engineer)—detail how Uber scaled its internal "agent skills" marketplace from 1 skill (October 2025) to more than 5,000 in a year, with agents invoking skills over **1 million times a month**. The post covers how skills are packaged, distributed across every agent surface via a unified CLI (`aifx`), measured for cost and quality, systematically evaluated and ablated, and continuously improved through agents that file their own "papercut" bug reports.

### 1. What a Skill Is & How It Loads

- **A skill packages one workflow:** Defined as "the atomic unit of the enterprise," a skill is a directory with a `SKILL.md` (name, description, instructions) plus optional scripts/reference files, following the open **Agent Skills** specification (*"What Is a Skill"*).
    
- **Three-stage lazy loading keeps thousands of skills cheap:** The name+description (~100 tokens) is always loaded so the agent can decide relevance; the body (kept under 500 lines) loads only when the skill runs; scripts/references load only when the specific step needs them (*"What Is a Skill"*).
    

### 2. Engineering Setups: Distribution Across Every Agent

- **Git as the single source of truth:** Skills live in a Git repository because version control already gives each skill an owner, review, and history (*"Distributing Skills"*).
    
- **Three-tier marketplace (Domain / Core / Always-on):** Any team can publish to its own **Domain** area after one peer review + CI check; widely used skills graduate to **Core** (platform-team reviewed, tested, maintained); ~100 broadly useful skills are **Always-on** for every new employee from day one, covering PRs, code review, tool access, data analysis, and chat (*"Organizing the Madness: Always-On, Core, and Domain"*).
    
- **`aifx`: one CLI, one config, every agent:** Because Claude Code, Codex, OpenCode, and Uber's internal agent each define/install skills differently, `aifx` abstracts skill management, MCP calls, and observability across all of them (`aifx plugin add data-analyst`, `aifx skill add analyze`), merging six configuration layers (company → team/program → repository → working directory → user → local override) where later layers only add, never remove—so an engineer keeps the same skills switching between agents, and a repo can mandate plugins for everyone working in it (*"One Install for Every Agent"*).
    
- **Discovery via a context graph:** A `find-skills` skill locates and downloads the right skill for a given workflow, backed by run counts, evals, and a computed skill quality score, letting any employee ask "give me the skills my peers are using that I'm not" (*"Skill Discovery"*).
    
- **Usage telemetry via OpenTelemetry hooks:** Every session-start/tool-call event records the skill, its version, and whether the agent or the user invoked it—carrying no prompt text or file contents—feeding 12 computed measures per skill (users, retention, cost, latency, errors) shown to authors in **Skill Workshop** (*"Measuring Skill Usage"*).
    

### 3. Prompting & Skills: Spec-First Authoring and a Code-Smell Linter

- **Spec before `SKILL.md`:** A `spec.md` captures intent—goal, outputs, required/forbidden tool actions, target agents/models—independent of implementation, so **Skill Workshop** can compile (and recompile) the actual `SKILL.md` and its test prompts whenever a model or harness changes, keeping the skill's intent stable while the underlying prompt/harness churns (*"Skill Workshop"*).
    
- **A linter for skill "code smell":** Distilled from internal experience, research papers, and model prompting guides into pass/fail checks—e.g., numbered steps with one objective each and a soft-verification method, each step pairing a concrete command with a result check before proceeding, and a mandatory error-recovery table of failure→fix pairs ("try again" doesn't count) (*"Skill Code Smell Distilled Into a Linter"*).
    

### 4. Harnesses & Verification: Evals, Ablation, and Cost Control

- **Eval suite composition:** ~5% golden cases (fixed input/expected output with tool mocks), ~80% real prompts graded on **trajectory** (did the agent use the right skills/tools in the right order, independent of outcome), and ~15% judged directly by the skill's author (*"Evals"*).
    
- **Three clean-room test environments:** Evals run in Minion (background agent platform), AES (managed agent sandbox), and devpods (remote dev machines)—deliberately not the author's laptop, which surfaced hidden dependencies on local file paths, cached documents, or OS tooling ("it works on my machine," remotely falsified) (*"Evals"*).
    
- **Imperfect pass rates can be healthier than 100%:** With non-deterministic LLMs, evals passing 70–90% of runs can be more informative than ones passing 100%, since a perfect pass rate often means the eval isn't sensitive enough to catch meaningful answer changes; LLM-as-judge works best grounded in a human-annotated set that authors build and refresh (*"Evals"*).
    
- **Ablation testing ("less is sometimes more"):** Real prompts are replayed with and without a skill (or with only parts of it), and a blind judge picks the better answer, inside a noise band representing natural run-to-run variance. Skills mostly won when they gave the agent something it couldn't otherwise find or do easily (internal docs, warehouse query access)—and as models improve, extra words in a skill can start to *hurt* rather than help, so word-level ablation gets tested too (*"Less Is Sometimes More: Ablation"*).
    
- **Concrete efficiency delta:** In one ablation of a warehouse-query skill, sessions *without* the skill made 13% more tool calls, hit 6x more tool errors, took 31% longer, and lost 87% of blind comparisons to the skill-equipped run (*"Skill Efficiency"*).
    

### 5. Cost Engineering: Measuring and Reducing What a Skill Spends

- **Cost-per-invocation measurement:** Agents report a running session-cost total; subtracting the pre-call total from the post-call total isolates a given skill invocation's cost (including the model reading the skill, follow-on turns, and any nested tool calls), aggregated daily per skill (*"How We Measure the Cost of a Skill"*).
    
- **Four concrete cost-reduction levers:** (1) **Code over LLMs** for steps that never vary, via Code Mode (below); (2) **dispatch to a cheaper-model subagent worker**, keeping large tool results in the worker's context and returning only a bounded summary—cutting one tracing skill's cost per invocation by **46%**; (3) **run the script at skill-load time** when the result is small and always needed, collapsing a model turn (one search skill went 4→3 turns, mean cost down **32%**); (4) **move polling out of the main session**—notification/polling turns were ~⅓ of spend across the 20 highest-spend sessions, so PR-monitoring polling moved to a background agent on a cheaper model (*"The Levers We've Used to Reduce the Cost of a Skill"*).
    

### 6. Code Mode: Use Code Over LLMs When You Can

- **The MCP tool-loading tax:** A default MCP install loads every tool's full description into every call; with 100+ tools that alone cost 50,000–70,000 tokens before the user typed anything, for flows (run a query and read it, send a Slack message, search code, send email) where the agent only ever wanted the final result (*"Code Mode: Use Code Over LLMs When You Can"*).
    
- **Moving deterministic flows into scripts:** Inspired by Cloudflare's Code Mode, Uber moved these flows into utility scripts that call tools through their internal gateway, avoiding tool-definition preloading and letting the agent read only the parts of a result it needed—improving success rate, latency, and cost on their most-used flows. These code-mode scripts became shared packages other skills depend on by name, and `.mcp.json` tool-server installs are now blocked inside skills/plugins entirely (*"Code Mode: Use Code Over LLMs When You Can"*).
    

### 7. Continuous Improvement: Agents Filing Their Own Bugs

- **"Papercuts":** An always-on `log-papercut` skill lets any agent file a structured report the moment it hits friction—a flag the help text lists but the tool rejects, a command that exits 0 on failure, a query that silently returns nothing—without being asked to. This also helps the *current* session, since the agent can look up how others worked around the same issue, not just future ones (*"Problem Discovery"*).
    
- **The papercut loop:** Reports are grouped, triaged, root-caused, fixed, evaluated, and approved, with humans acting at only two points in the loop; thousands of papercuts were filed in three months, with hundreds fixed. Concrete bugs caught this way: a PR skill writing commit messages to a shared temp file (corrupting concurrent sessions' PRs), a deployment skill passing epoch seconds where an API expected milliseconds, a config-lookup skill silently returning the wrong property for a missing key, and a PR skill looping on 404s waiting for CI checks on a repo with no CI (*"Problem Resolution"*).
    
- **Human signal as a backstop:** Independent of agent self-reporting, human reviewers on Uber's **Fawkes** automatic software-maintenance factory grade whether agent-opened PRs get accepted, commented on, or iterated—feeding rejected/blocked PRs back into the eval set across many domains and agent platforms (*"Human Signals"*).
    

### 8. What's Next

- Uber is moving toward **A/B testing skills** (including canarying changes to important ones), **per-model skill compiling** (since different model families respond better to different `SKILL.md` phrasing/length), **systematic trace collection and indexing** of skill runs, proactive **skill recommendations** to users, and a unified **task router** that sends any request to the right agent, skills, and context (*"What's Next?"*).
    

[How Uber Evals 1 Million Agent Skill Invocations a Month](https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/)

This article directly covers Uber's enterprise-scale agent-skills platform: how skills are packaged, distributed across every coding/chat agent via `aifx`, evaluated and ablated for quality, measured and reduced for cost (including Code Mode), and continuously improved through agent-filed "papercut" bug reports.
