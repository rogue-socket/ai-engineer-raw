---
title: Your Sub-Agents Are a Distributed System. Treat Them Like One.
category: AI Engineering
speaker: Girish Konda
organization: Microsoft
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-10
duration: 23m 01s
tags:
  - ai-engineering
  - multi-agent-systems
  - distributed-systems
  - reliability
source_url: "https://www.youtube.com/watch?v=DxP5aW4VknQ"
---
# Your Sub-Agents Are a Distributed System. Treat Them Like One.

## Overview

A reliability model for multi-agent systems in which workers share state and call real services. It applies distributed-systems thinking to agent handoffs, retries, evidence, concurrency, and side effects.

## Central claim

A fluent sub-agent response is not proof of success. Treat multi-agent coordination as a distributed system and enforce provenance, idempotency, budgets, and explicit outcomes in code.

## Key concepts and mechanisms

- **SAFE:** Source feeds, At-most-once effects, Fan-out budgets, and Explicit outcomes.
- **Provenance and freshness:** facts carry source, version, scope, and timestamps; observations remain distinct from inferences.
- **Side-effect control:** action identities, read-back verification, and fencing prevent duplicate or stale writes.
- **Bounded concurrency:** gates, reservations, caps, and downstream budgets avert thundering herds.
- **Typed outcomes:** completed, failed, cancelled, rejected, partial, stale, and unknown replace optimistic prose.

## Evidence and examples

- MCP Pacemaker exposed separate initialization-timeout and crash-masking failures.
- Multiple agents repeating an unverified claim is a fake quorum, not independent confirmation.
- Recomputing a rate example catches an apparent improvement that is mathematically unchanged.

## Practical implications

Validate agents’ evidence and output schemas outside the model, reserve capacity before fan-out, and make every external effect idempotent and observable.

## Limitations and open questions

SAFE does not establish universal truth, exactly-once delivery, global time, or automatic compensation. It is unnecessary overhead for purely drafted, human-reviewed work.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]

## Source

[Original source](https://www.youtube.com/watch?v=DxP5aW4VknQ)
