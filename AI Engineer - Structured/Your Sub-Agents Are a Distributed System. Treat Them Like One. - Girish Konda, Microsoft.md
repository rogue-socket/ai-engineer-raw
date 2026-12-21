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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Your Sub-Agents Are a Distributed System. Treat Them Like One. — Girish Konda, Microsoft** (`[http://www.youtube.com/watch?v=DxP5aW4VknQ](http://www.youtube.com/watch?v=DxP5aW4VknQ)`), published on **2026-11-10** by **AI Engineer** (23m 01s), focusing on coding agents, engineering setups, prompting/rules, harnesses/scaffolding, and how developers use AI for coding.

  

### High-Level Overview

**Girish Konda**, a principal software engineer at Microsoft (speaking in a personal capacity and sharing open-source work such as **MCP Pacemaker**, a supervised bridge for MCP servers), argues that multi-agent setups—where an orchestrator splits work across concurrent sub-agents reading shared state and calling real external systems (databases, APIs, CI, deployments)—are **distributed systems** [[00:00](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=0)], [[00:45](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=45)], [[01:08](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=68)], [[01:20](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=80)]. Treating a sub-agent handoff like a plain text-in / text-out function hides classic distributed systems failure modes, so Konda proposes a practical consistency framework he calls **SAFE** (**S**ource feeds, **A**t-most-once effects, **F**an-out budgets, **E**xplicit outcomes) enforced in code rather than relying on hope or prompts [[01:40](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=100)], [[10:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=619)], [[18:54](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1134)], [[22:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1339)].

  

### 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems

- **Sub-agents as concurrent workers over shared state:** When an orchestrator fans out tasks to parallel sub-agents over shared memory/files/worktrees/issues/stores and external side-effecting tools, concurrency bugs emerge—even though sub-agents often look like simple string-in, string-out calls [[00:45](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=45)], [[01:40](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=100)].
    
- **Partial failures & fluent guesses:** Unlike a normal function that raises an exception on failure, a half-finished or hallucinating sub-agent can return fluent, normal-looking text with the same outward shape as success [[01:57](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=117)], [[03:44](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=224)], [[03:54](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=234)]. Konda illustrates three sub-agents reaching the same "benign" conclusion on an alert via real telemetry lookup, title matching, or pure hallucination—where downstream steps only see the conclusion, not how much real work backed it [[04:07](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=247)], [[04:43](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=283)].
    
- **Timeouts, FLP/failure detectors & MCP Pacemaker lessons:** When a call times out, it is indistinguishable from the outside whether the worker is still running, crashed, or its reply was lost (tying back to FLP impossibility and Chandra–Toueg failure detectors) [[04:56](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=296)], [[05:11](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=311)]. In **MCP Pacemaker**, Konda ran into both sides: a slow first-run server download hitting a 30-second call timeout (fixed by giving `initialize` its own timeout) and a server crash getting masked when a later timeout overrode the exit code (fixed by recording timeouts as suspicion/unknown while preserving the real crash cause) [[05:26](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=326)], [[05:47](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=347)], [[05:56](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=356)].
    
- **Dirty reads & fake quorums:** Drawing on SQL isolation critiques and weighted voting/quorum concepts, Konda warns that having three sub-agents read the same shared context where one agent wrote an unverified guess (e.g., claiming error rate fell 80%) is not independent quorum agreement—it is reading one unverified claim three times [[07:32](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=452)], [[08:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=499)], [[08:35](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=515)], [[08:53](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=533)].
    

### 2. Engineering Setups, Harnesses & The SAFE Consistency Model

Instead of assuming strong global consistency across agents, Konda uses **SAFE** for sub-agents touching real production systems [[10:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=619)], [[21:45](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1305)]:

  

- **S — Source feeds (provenance & freshness):** Treat facts as structured records carrying claim/revision, source/version, scope, and timestamps (when data was current, read, and used)—checking freshness where the fact is applied (e.g., rejecting a stale record past a freshness window) and separating observations (which have a source and read time) from inferences [[11:36](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=696)], [[12:04](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=724)], [[12:25](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=745)], [[13:00](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=780)].
    
- **A — At-most-once effects (idempotency, read-back & fencing tokens):** Because an unknown outcome on a side-effecting tool call (like creating a PR) can cause duplicate writes on retry (the classic 1984 RPC uncertainty problem), bind approvals/side-effect rights to a specific action identity, use them once, confirm via read-back rather than assuming "submitted" means done, and apply fencing-token-style discipline when work pauses and resumes so stale workers/sessions cannot overwrite newer ones [[13:15](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=795)], [[13:46](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=826)], [[15:17](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=917)], [[15:36](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=936)], [[16:23](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=983)].
    
- **F — Fan-out budgets & backpressure:** Prevent thundering herds and lock contention—such as concurrent `npx` cold starts colliding on a shared package cache—using concurrency gates, bounded timeouts with explicit availability trade-offs (e.g., releasing a gate after 15 seconds rather than hanging forever), session caps with bounded waits, reserving capacity _before_ synchronous starts, and per-downstream budgets/refusals for sub-agents [[16:46](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1006)], [[17:34](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1054)], [[18:10](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1090)], [[18:22](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1102)], [[18:31](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1111)].
    
- **E — Explicit outcomes & code-enforced checks:** End handoffs in explicit states (`completed`, `failed`, `cancelled`, `rejected`, `partial`, `stale`, `unknown`) rather than raw prose, and validate agent outputs in code as untrusted input (checking schemas, evidence, freshness, and recomputing math—such as catching a claimed "drop" from 10/1,000 to 6/600 that is actually `1%` in both cases) instead of letting the same model self-certify a check [[06:16](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=376)], [[06:33](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=393)], [[18:40](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1120)], [[18:54](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1134)], [[19:29](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1169)].
    

### 3. Prompting, Rules & Where This Approach Fits (or Doesn't)

- **Enforce boundaries in code, not just prompts or warnings:** Relying on prompts or letting a model write a warning paragraph underneath a rejected claim doesn't create a real system boundary [[19:15](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1155)], [[19:22](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1162)]. Similarly, in MCP, an "idempotent" hint is only a hint unless enforced, and text-only rate-limit messages may be ignored by orchestrator code [[14:25](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=865)], [[17:22](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1042)].
    
- **Trade-offs & scope limits (CAP / PACELC / Sagas):** Konda notes that SAFE does not make facts inherently true, guarantee exactly-once delivery across lost replies, automatically roll back partial work without explicit Saga-style compensation steps, or establish a single global clock across workers—and reflects CAP/PACELC trade-offs between availability, consistency, and latency [[20:03](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1203)], [[20:41](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1241)], [[21:05](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1265)].
    
- **When to skip the overhead:** If a sub-agent is only drafting text for a human to read before any action happens, or if you have no single orchestrator point, heavy distributed-system machinery can be unnecessary overhead [[21:25](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1285)], [[21:36](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1296)].
    

[Your Sub-Agents Are a Distributed System talk](https://www.youtube.com/watch?v=DxP5aW4VknQ)

  

This video directly addresses multi-agent coordination, failure modes, harnesses, and how to engineer reliable agent workflows using distributed systems principles.