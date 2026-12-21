---
title: Rethinking Claude Code Best Practices
category: Developer Guide
speaker: Lydia Hallie
organization: Anthropic
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-12
duration: 17m 32s
tags:
  - ai-engineering
  - claude-code
  - agent-safety
  - verification
---
# Rethinking Claude Code Best Practices

## Overview

A workflow shift from closely steering short coding sessions to supervising many longer, better-contained sessions that rely on permissions, sandboxes, CI, hooks, and risk-based review.

## Central claim

As models become more capable, move human effort from constant intervention to designing the environment, hard rules, verification checkpoints, and escalation boundaries.

## Key concepts and mechanisms

- **Reversibility-based delegation:** let agents make reversible mistakes; put destructive or sensitive actions behind explicit rules.
- **Layered safety:** use auto-mode classification for routine actions, deny rules for hard boundaries, and OS sandboxing for runtime controls.
- **Verification hooks:** run deterministic checks at lifecycle milestones and use the correct failure signal to require repair.
- **Orchestrated sessions:** an orchestrator decomposes work and uses role-appropriate models for planning/judgment and execution.

## Evidence and examples

- Anthropic’s cited change volume grew from about 2,500/day in May to more than 30,000/day in September.
- The auto-mode study illustrates why classifier approval is useful but insufficient for hard guarantees.
- Cloud sessions isolate long-running work from local secrets and continue after the laptop closes.

## Practical implications

Start with a larger-than-usual but reversible task, ensure CI covers the outcome you care about, then use observed friction to decide what to automate, sandbox, or prohibit.

## Limitations and open questions

Permission systems and sandboxes have scope boundaries; MCP servers and hooks may sit outside a local sandbox. Risk policies must be verified against the actual deployment environment.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Environments and Isolation|Agent Environments and Isolation]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic** (`[http://www.youtube.com/watch?v=vlfCjWuv4es](http://www.youtube.com/watch?v=vlfCjWuv4es)`), published on **2026-11-12** by **AI Engineer** (17m 32s), focusing on Claude Code, coding agents, engineering setups, prompting, harnesses/scaffolding, and how developers can work with AI for coding.

  

### High-Level Overview

**Lydia Hallie**, a member of the **Claude Code** team at Anthropic (recording from home after morning technical issues), explains how stronger models—highlighting **Opus 5.5** as her daily driver and **Fable 5.2** (which launched earlier that week, particularly strong at verifying its own output)—change how developers should run coding sessions [[00:00](https://www.youtube.com/watch?v=vlfCjWuv4es&t=0)], [[00:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=12)]. Instead of steering every step, approving commands manually, or running just one or two short sessions, Anthropic developers increasingly run dozens of longer sessions, orchestrate sessions across sessions, and rely on the model, harness, and environment to take over old human-in-the-loop duties—helping scale Anthropic from ~2,500 changes/day in May to over 30,000/day in September [[01:16](https://www.youtube.com/watch?v=vlfCjWuv4es&t=76)], [[01:46](https://www.youtube.com/watch?v=vlfCjWuv4es&t=106)], [[02:19](https://www.youtube.com/watch?v=vlfCjWuv4es&t=139)].

  

### 1. Claude Code & How to Use AI for Coding

- **From hands-on steering to managing parallel sessions:** Earlier in the year (e.g., with **Opus 4.5**), sessions stopped sooner, needed frequent mid-session steering, and required manual approvals or `--dangerously-skip-permissions` [[00:38](https://www.youtube.com/watch?v=vlfCjWuv4es&t=38)], [[01:00](https://www.youtube.com/watch?v=vlfCjWuv4es&t=60)]. Now, better intent and codebase comprehension let developers run many concurrent, multi-hour sessions and act more like managers overseeing threads and outcomes [[01:22](https://www.youtube.com/watch?v=vlfCjWuv4es&t=82)], [[01:34](https://www.youtube.com/watch?v=vlfCjWuv4es&t=94)], [[02:58](https://www.youtube.com/watch?v=vlfCjWuv4es&t=178)].
    
- **Where to hand off tasks vs. keep rules:** Hallie suggests asking whether a mistake is reversible—if Claude writes wrong code you can revert, you can often leave judgment to the model, whereas destructive actions (like discarding uncommitted changes) or reading sensitive secrets into a transcript belong in explicit rules [[06:32](https://www.youtube.com/watch?v=vlfCjWuv4es&t=392)], [[06:41](https://www.youtube.com/watch?v=vlfCjWuv4es&t=401)].
    
- **How to start adopting this workflow:** Pick a task noticeably larger than what you normally delegate to Claude, ensure CI catches what you care about, configure environment network access/secrets/setup scripts, run in the cloud, and watch where sessions get stuck or pull you back into the loop—those friction points show what to automate or harden next [[17:04](https://www.youtube.com/watch?v=vlfCjWuv4es&t=1024)].
    

### 2. Engineering Setups, Sandboxes & Cloud Sessions

- **Auto mode & plain-English configuration:** Made the default permission mode in August, **auto mode** runs a separate classifier on non-trivial actions beyond basic file reads/edits—allowing routine commands like tests or dependency installs while blocking uncertain ones (such as pushing to a deploy repo outside the trusted project/repo by default) [[04:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=252)], [[04:38](https://www.youtube.com/watch?v=vlfCjWuv4es&t=278)]. You can tune auto mode in settings using plain English to specify trusted repos, buckets, domains, allow-lists, and hard prohibitions [[04:54](https://www.youtube.com/watch?v=vlfCjWuv4es&t=294)].
    
- **Deny rules for hard guarantees:** In an August study comparing auto mode to human reviewers, only ~14% of humans caught a clearly dangerous command versus ~89% blocked by auto mode—meaning ~1 in 10 still got through [[05:44](https://www.youtube.com/watch?v=vlfCjWuv4es&t=344)], [[05:58](https://www.youtube.com/watch?v=vlfCjWuv4es&t=358)]. For strict guarantees (such as blocking Claude from reading a `.env` file), **deny rules** are evaluated _before_ the auto-mode classifier even sees the tool call [[06:09](https://www.youtube.com/watch?v=vlfCjWuv4es&t=369)], [[06:14](https://www.youtube.com/watch?v=vlfCjWuv4es&t=374)].
    
- **OS sandboxing for local commands:** Permissions only check the top-level command (like `npm test`), not what a dependency or helper script tries to access at runtime [[07:19](https://www.youtube.com/watch?v=vlfCjWuv4es&t=439)], [[08:36](https://www.youtube.com/watch?v=vlfCjWuv4es&t=516)]. Running local shell commands inside a **sandbox** lets the OS enforce file read/write boundaries, child-process restrictions, and approved network hosts—though Claude's own files, MCP servers, and hooks still run outside that local sandbox [[08:18](https://www.youtube.com/watch?v=vlfCjWuv4es&t=498)], [[09:13](https://www.youtube.com/watch?v=vlfCjWuv4es&t=553)].
    
- **Cloud sessions for long runs & isolation:** Cloud sessions run on a separate machine with a fresh repo checkout and continue even after you close your laptop—avoiding local `.env` files, SSH keys, or GitHub tokens in the workspace, restricting network access by default (e.g., to GitHub and package registries unless extra domains are added), and injecting API keys as network secrets without exposing them to the model [[09:24](https://www.youtube.com/watch?v=vlfCjWuv4es&t=564)], [[09:52](https://www.youtube.com/watch?v=vlfCjWuv4es&t=592)], [[10:03](https://www.youtube.com/watch?v=vlfCjWuv4es&t=603)]. Because outputs like commits or connector messages leave the disposable VM, keep auto mode and repo-committed deny rules active [[10:23](https://www.youtube.com/watch?v=vlfCjWuv4es&t=623)], [[10:36](https://www.youtube.com/watch?v=vlfCjWuv4es&t=636)].
    

### 3. Prompting, `CLAUDE.md` & Verification Scaffolding

- **Trim all-caps urgency and obvious instructions from `CLAUDE.md`:** Heavy-handed instructions like `IMPORTANT!` or `NEVER DO THIS!` can actually cause modern models to go off track, make more tool calls, and produce worse results [[03:21](https://www.youtube.com/watch?v=vlfCjWuv4es&t=201)], [[03:26](https://www.youtube.com/watch?v=vlfCjWuv4es&t=206)]. Keep `CLAUDE.md` focused on things Claude cannot infer from the codebase itself (such as an unreferenced legacy service dependency) [[03:38](https://www.youtube.com/watch?v=vlfCjWuv4es&t=218)].
    
- **Audit prompts with `/doctor`:** Hallie points to `/doctor` (referenced in the talk as `doctor prompt audit`) to check `CLAUDE.md` and skills for instructions that a newer model like Opus 5.5 no longer needs [[03:54](https://www.youtube.com/watch?v=vlfCjWuv4es&t=234)].
    
- **Verification checkpoints & hooks (watch the exit code):** Long autonomous runs can take subtly different paths (for example, migrating an auth API in ways that leave old code behind, cover only new logins, or log users out) [[11:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=672)], [[11:21](https://www.youtube.com/watch?v=vlfCjWuv4es&t=681)]. While prompts can ask Claude to break work into testable chunks and report outputs, **hooks** guarantee checks run at specific lifecycle points (such as linting on file edits, running relevant tests on task completion, or running the full suite at session end) [[12:09](https://www.youtube.com/watch?v=vlfCjWuv4es&t=729)], [[12:24](https://www.youtube.com/watch?v=vlfCjWuv4es&t=744)], [[12:42](https://www.youtube.com/watch?v=vlfCjWuv4es&t=762)]. Crucially, Hallie notes that hook scripts must exit with code `2`—not `1`—to send Claude back to fix a failure rather than letting the task be marked complete [[13:06](https://www.youtube.com/watch?v=vlfCjWuv4es&t=786)].
    
- **CI autofix, auto-merge & tiered code review:** Once PRs are opened, CI runs uniform checks across all sessions, with **CI autofix** letting Claude fix failing checks and optional auto-merge for low-risk changes [[14:04](https://www.youtube.com/watch?v=vlfCjWuv4es&t=844)], [[14:13](https://www.youtube.com/watch?v=vlfCjWuv4es&t=853)]. At Anthropic, PRs go through a fresh-context Claude review (plus a secondary agent pass to double-check findings) before human review scaled by risk—from automated-only for simple docs/copy to one or two human reviewers for higher-risk changes [[14:40](https://www.youtube.com/watch?v=vlfCjWuv4es&t=880)], [[14:59](https://www.youtube.com/watch?v=vlfCjWuv4es&t=899)].
    

### 4. Multi-Session Orchestration (`Claude Code Projects`)

- **Orchestrator + worker threads:** Rather than juggling many parallel sessions manually and losing focus to context switching, **Claude Code Projects** (in beta) uses an orchestrator session to split work, spawn task threads/sessions, track results, and automatically manage context compaction/clearing [[15:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=912)], [[15:29](https://www.youtube.com/watch?v=vlfCjWuv4es&t=929)], [[16:22](https://www.youtube.com/watch?v=vlfCjWuv4es&t=982)].
    
- **Splitting models by role:** Hallie recommends pairing a strong planning/judging model (like **Fable**) for the main orchestrator session with a strong execution model (like **Opus 5.5**) for worker threads [[15:55](https://www.youtube.com/watch?v=vlfCjWuv4es&t=955)], [[16:11](https://www.youtube.com/watch?v=vlfCjWuv4es&t=971)].
    

[Rethinking Claude Code Best Practices talk](https://www.youtube.com/watch?v=vlfCjWuv4es)

  

This video directly covers Lydia Hallie's talk on how Claude Code workflows, permissions, sandboxing, hooks, and multi-session orchestration evolve as coding models improve.