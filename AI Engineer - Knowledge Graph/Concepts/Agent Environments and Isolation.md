---
type: concept
status: active
aliases:
  - agent environments
  - cloud sessions
  - sandboxes
---
# Agent Environments and Isolation

## Definition

The reproducible execution context—VMs, sandboxes, dependencies, secrets, network policy, repositories, and services—in which an agent works.

## Design principles

- Make the environment reproducible, fresh, and safe enough for autonomous iteration.
- Keep secrets and side-effecting credentials outside an agent’s direct transcript where possible.
- Bring testing close to the agent so feedback arrives before expensive CI or review.
- Treat environment failures as first-class operational problems.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Agent Infrastructure and Safe Environments|Agent Infrastructure and Safe Environments]]
- [[Agentic Software Factory]]
- [[Agent Autonomy and Safety]]
- [[Agent Harnesses and Runtime]]

## Evidence

- [[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Cognition]] uses isolated VMs, Docker Compose, mocks, and hourly rebuilds.
- [[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Anthropic]] explains sandboxes and fresh cloud sessions.
- [[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Codex]] describes multi-repo cloud environments, snapshots, and private-network access.
