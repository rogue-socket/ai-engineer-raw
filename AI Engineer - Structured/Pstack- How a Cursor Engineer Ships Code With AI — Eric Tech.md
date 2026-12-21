---
title: "Pstack: How a Cursor Engineer Ships Code With AI"
category: Developer Guide
source_type: YouTube walkthrough
source_url: https://youtu.be/4wBVuj2an8E
organization: "Eric Tech"
speaker: Eric Tech
video_published: "2026-10-15"
duration: "~14m 49s"
tags:
  - developer-guide
  - coding-agents
  - verification
---
# Pstack: How a Cursor Engineer Ships Code With AI

## Overview

Eric Tech walks through Pstack as a developer workflow, from learning an existing codebase to trying designs, building and testing a change, and getting the PR reviewed.

## Central claim

Pstack’s daily value comes from choosing a skill that fits the problem and bringing verifiable evidence to the next stage.

## Key concepts and mechanisms

- On a brownfield change, use investigation and ticketing skills to understand how code works, why it is shaped that way, and what decisions the next developer needs.
- For uncertain design, generate competing proposals and combine them after review. During implementation, use focused tests and a scoped cleanup of the branch diff.
- Use `create-verification` for checks that exercise real user behavior through the running system. Specialized reviewers or parallel workers can supply additional perspectives and evidence.
- Load principles as needed. `attack-the-premise` prompts a check of the underlying assumption when repeated fixes fail, and type constraints can encode states the system must reject.

## Evidence and examples

- The walkthrough distinguishes code-level tests during development from end-to-end verification with realistic infrastructure and observable results.
- It demonstrates skill use across the PR lifecycle, including preparation, review feedback, and failing checks. Eric offers separate opinions about when other packs fit greenfield work or maintenance intake.

## Practical implications

Start with codebase investigation and one verification skill on an existing change. Add design comparison or parallel review when the uncertainty or review workload warrants it.

## Limitations and open questions

These are one practitioner’s comparisons and preferences. The companion architecture analysis covers the implementation of the pack separately.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

See the [[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|AI Engineering companion on Pstack]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of **Pstack: How a Cursor Engineer Ships Code With AI** (`[https://youtu.be/4wBVuj2an8E](https://youtu.be/4wBVuj2an8E)`), published on **2026-10-15** by **Eric Tech** (~14m 49s), focusing on Claude Code/Cursor skills, prompting/workflow design, and day-to-day engineering practice.

### High-Level Overview

**Eric Tech** breaks down **Pstack**—the open-source pack of AI coding skills, workflows, and principles published by **Lauren Tan** ("Poteto"), principal engineer at SpaceX, technical staff at Cursor, and a React core team member [[00:00](https://youtu.be/4wBVuj2an8E?t=0)], [[00:08](https://youtu.be/4wBVuj2an8E?t=8)]. He maps Pstack's skills across **six stages of the AI software development lifecycle**—planning, design, build, testing, deploy, and maintain—comparing it against Matt Pocock's skills and Superpowers throughout, and closes with the specific principles he's personally adopting into his own Claude Code workflow [[00:50](https://youtu.be/4wBVuj2an8E?t=50)], [[00:25](https://youtu.be/4wBVuj2an8E?t=25)].

### 1. Planning Skills (Brownfield-First, Not for Greenfield Solo Builders)

- **Learn-the-code-first workflow:** `how` explains how existing code works, `why` explains why it was built that way, and `teach` combines both—oriented at brownfield projects with existing code, not new builds [[01:13](https://youtu.be/4wBVuj2an8E?t=73)], [[01:20](https://youtu.be/4wBVuj2an8E?t=80)], [[01:28](https://youtu.be/4wBVuj2an8E?t=88)].
    
- **Breaking work into tickets:** `figure-out` and `show-me-your-work` split a task/project into smaller tickets and log decisions to a doc/markdown file [[01:31](https://youtu.be/4wBVuj2an8E?t=91)], [[01:40](https://youtu.be/4wBVuj2an8E?t=100)].
    
- **Eric's own take:** Because Pstack's planning skills are tuned for large existing-codebase migrations rather than greenfield or solo building, he says he personally still prefers Matt Pocock's skills or Superpowers for new/solo projects over Pstack's planning stage [[01:49](https://youtu.be/4wBVuj2an8E?t=109)], [[01:57](https://youtu.be/4wBVuj2an8E?t=117)], [[02:04](https://youtu.be/4wBVuj2an8E?t=124)].
    

### 2. Design Skills: Multi-Model "Arena" Before Writing Code

- **`settle-the-code-shape` workflow:** `architect` triggers an **arena**—multiple different models/agents (e.g., Opus, GPT, Grok) independently fan out and produce competing designs for the same problem [[02:13](https://youtu.be/4wBVuj2an8E?t=133)], [[02:20](https://youtu.be/4wBVuj2an8E?t=140)], [[02:27](https://youtu.be/4wBVuj2an8E?t=147)], [[02:58](https://youtu.be/4wBVuj2an8E?t=178)].
    
- **`interrogate` aggregates the results:** A judging model evaluates the competing designs and merges the best parts of each into one consolidated design report before any code is written—explicitly different from the single-model approach most other skill packs use [[02:35](https://youtu.be/4wBVuj2an8E?t=155)], [[02:43](https://youtu.be/4wBVuj2an8E?t=163)], [[02:50](https://youtu.be/4wBVuj2an8E?t=170)], [[03:05](https://youtu.be/4wBVuj2an8E?t=185)].
    

### 3. Build Skills: TDD, TypeScript Discipline & Anti-Slop Cleanup

- **TDD skill, benchmarked against competitors:** Pstack's write-tests-first TDD skill is compared directly against Matt Pocock's and Superpowers' TDD skills on criteria like quick bug fixes, new features, and strict-team discipline, with Eric pointing viewers to his own comparison page to pick the best fit [[03:20](https://youtu.be/4wBVuj2an8E?t=200)], [[03:28](https://youtu.be/4wBVuj2an8E?t=208)], [[03:35](https://youtu.be/4wBVuj2an8E?t=215)], [[03:44](https://youtu.be/4wBVuj2an8E?t=224)].
    
- **TypeScript best-practice enforcement:** Since Tan's work is React/TypeScript-heavy, a dedicated skill enforces TypeScript conventions during generation [[04:00](https://youtu.be/4wBVuj2an8E?t=240)], [[04:08](https://youtu.be/4wBVuj2an8E?t=248)].
    
- **`cleanup-diff` / de-slop pass:** Diffs the current branch against `main`, then checks for extra comments, caught-and-swallowed exceptions, untyped variables, and deep nesting—running tests to confirm behavior is unchanged—and produces a 1–3 sentence summary of the cleanup [[04:16](https://youtu.be/4wBVuj2an8E?t=256)], [[04:25](https://youtu.be/4wBVuj2an8E?t=265)], [[04:33](https://youtu.be/4wBVuj2an8E?t=273)], [[04:41](https://youtu.be/4wBVuj2an8E?t=281)], [[04:48](https://youtu.be/4wBVuj2an8E?t=288)].
    
- **Why Pstack bans comments:** The `no-comments` skill removes comments because when a comment and the actual code disagree, a model will sometimes trust the comment over the code's real behavior—stripping comments removes that specific failure mode and forces the model to read the code itself [[04:58](https://youtu.be/4wBVuj2an8E?t=298)], [[05:03](https://youtu.be/4wBVuj2an8E?t=303)], [[05:11](https://youtu.be/4wBVuj2an8E?t=311)], [[05:19](https://youtu.be/4wBVuj2an8E?t=319)], [[05:27](https://youtu.be/4wBVuj2an8E?t=327)].
    

### 4. Testing Skills: End-to-End Verification & Adversarial Review

- **`create-verification` vs. TDD:** Where the TDD skill covers unit/functional tests, this skill builds actual end-to-end test infrastructure—standing up databases/servers, driving real user behavior, collecting evidence, and tearing down temporary infra afterward—organized one feature per folder rather than bundled together [[05:43](https://youtu.be/4wBVuj2an8E?t=343)], [[05:51](https://youtu.be/4wBVuj2an8E?t=351)], [[05:59](https://youtu.be/4wBVuj2an8E?t=359)], [[06:09](https://youtu.be/4wBVuj2an8E?t=369)], [[06:43](https://youtu.be/4wBVuj2an8E?t=403)].
    
- **`swarm`:** Rather than one agent running the entire end-to-end flow serially, multiple agents (optionally different models) each take a slice of the verification work in parallel, and results are aggregated into a single report [[06:59](https://youtu.be/4wBVuj2an8E?t=419)], [[07:06](https://youtu.be/4wBVuj2an8E?t=426)], [[07:15](https://youtu.be/4wBVuj2an8E?t=435)].
    
- **Adversarial diff attack, reusing `interrogate`:** Compares the feature branch against `main`, then has multiple AI models actively try to break the change—paired with a bluntly-named **"thermonuclear code quality review"** skill that applies an extra-harsh review pass looking for ways to simplify the code further, similar in spirit to the "ponytail" skill Eric has covered previously [[07:21](https://youtu.be/4wBVuj2an8E?t=441)], [[07:30](https://youtu.be/4wBVuj2an8E?t=450)], [[07:38](https://youtu.be/4wBVuj2an8E?t=458)], [[07:53](https://youtu.be/4wBVuj2an8E?t=473)], [[08:01](https://youtu.be/4wBVuj2an8E?t=481)], [[08:09](https://youtu.be/4wBVuj2an8E?t=489)].
    

### 5. Deploy & Maintain Skills

- **PR lifecycle automation:** A set of skills covers the full PR pipeline—making the pull request easy to review, babysitting it toward merge, auto-resolving merge conflicts when teammates' changes collide with yours, pulling in review comments to act on, and fixing failing CI/CD checks [[08:25](https://youtu.be/4wBVuj2an8E?t=505)], [[08:33](https://youtu.be/4wBVuj2an8E?t=513)], [[08:49](https://youtu.be/4wBVuj2an8E?t=529)], [[08:53](https://youtu.be/4wBVuj2an8E?t=533)], [[09:01](https://youtu.be/4wBVuj2an8E?t=541)], [[09:08](https://youtu.be/4wBVuj2an8E?t=548)].
    
- **Maintain stage is thin in Pstack:** Pstack has no dedicated skill for cycling production issues back into planning; Eric points to Superpowers' "collect" skill as the better option for that specific gap [[09:16](https://youtu.be/4wBVuj2an8E?t=556)], [[09:25](https://youtu.be/4wBVuj2an8E?t=565)], [[09:33](https://youtu.be/4wBVuj2an8E?t=573)].
    

### 6. Extra/Secondary Skills

- **`potato-mode` as a router:** When you don't know which skill applies, describing the problem to this skill routes you to the right one automatically [[11:56](https://youtu.be/4wBVuj2an8E?t=716)], [[12:04](https://youtu.be/4wBVuj2an8E?t=724)].
    
- **Catch-up / plain-talk skills for context switching:** Eric specifically calls these out as valuable for recalling what happened in a project after switching away to work on something else [[12:13](https://youtu.be/4wBVuj2an8E?t=733)], [[12:20](https://youtu.be/4wBVuj2an8E?t=740)], [[12:29](https://youtu.be/4wBVuj2an8E?t=749)].
    

### 7. Principles: Why They're Skills, Not a System Prompt

- **Rules as retrievable skills, not baked into every prompt:** Pstack keeps principles in separate skill files with an index map rather than one giant system prompt, because a system prompt is read on every single message regardless of relevance—burning tokens on rules that don't apply to the current task [[12:39](https://youtu.be/4wBVuj2an8E?t=759)], [[12:47](https://youtu.be/4wBVuj2an8E?t=767)], [[12:55](https://youtu.be/4wBVuj2an8E?t=775)], [[13:00](https://youtu.be/4wBVuj2an8E?t=780)], [[13:09](https://youtu.be/4wBVuj2an8E?t=789)].
    
- **"Attack the premise":** When an agent is stuck in a fix→still-broken→fix-again loop, this principle has the agent stop and question whether the underlying assumption/direction is even correct, rather than continuing to patch symptoms—Eric says he's adding this directly into his own Superpowers-based workflow [[13:25](https://youtu.be/4wBVuj2an8E?t=805)], [[13:32](https://youtu.be/4wBVuj2an8E?t=812)], [[13:39](https://youtu.be/4wBVuj2an8E?t=819)], [[13:46](https://youtu.be/4wBVuj2an8E?t=826)], [[13:54](https://youtu.be/4wBVuj2an8E?t=834)].
    
- **Code-structure safety via impossible-state rejection:** A principle enforcing type discipline so that invalid combined states can't exist (e.g., a payment can't be simultaneously "paid" and "pending")—another one Eric says he's folding into his own setup [[14:02](https://youtu.be/4wBVuj2an8E?t=842)], [[14:10](https://youtu.be/4wBVuj2an8E?t=850)], [[14:18](https://youtu.be/4wBVuj2an8E?t=858)].
    

[Pstack: How a Cursor Engineer Ships Code With AI](https://youtu.be/4wBVuj2an8E)

This video directly covers Eric Tech's stage-by-stage breakdown of Lauren Tan's Pstack skill pack across the AI SDLC (planning, multi-model design, build, testing, deploy, maintain), his direct comparisons against Matt Pocock's skills and Superpowers, and the specific Pstack principles (multi-model design arenas, attack-the-premise, impossible-state rejection) he's personally adopting into his own Claude Code workflow.
