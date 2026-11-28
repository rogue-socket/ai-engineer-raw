---
type: concept
status: active
aliases:
  - software factory
  - agent operations
---
# Agentic Software Factory

## Definition

An operating model in which agents continuously deliver software through a repeatable loop of target selection, execution, verification, review, and improvement.

## Core pattern

**Select → execute → verify → resolve → learn.** The organization designs the environment and feedback system so that agent output becomes safer and more useful over time.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[Verification and Guardrails]]
- [[Agent Environments and Isolation]]
- [[Agent Harnesses and Runtime]]
- [[Agent Evaluation and Observability]]
- [[Human Role and Specification Layers]]

## Evidence

- [[AI Engineer - Structured/225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo|Duolingo]] applies the loop to test generation and PR lifecycle management.
- [[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Cognition]] frames the system as metric-driven jobs in self-repairing VMs.
- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Lauren Tan, AI Engineering]] argues that the codebase and verification system must be made ready before output is scaled.
- [[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|ZazenCodes]] demonstrates a repo-local implementation using explicit roles, Markdown state, approval gates, and worktrees.
- [[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Matt Pocock]] supplies the day-shift/night-shift operating model and vertical-slice planning.

- [[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Warp]] describes factory-as-code, trace-driven scoring, and task replay to improve the factory.
- [[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Dex Horthy]] balances forward pressure to start work with verification back pressure and reviewer capacity.
