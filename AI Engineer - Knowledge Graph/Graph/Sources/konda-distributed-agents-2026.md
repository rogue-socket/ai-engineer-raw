---
type: kg-source
kg_id: konda-distributed-agents-2026
document_key: "youtube:DxP5aW4VknQ"
raw_sha256: 8df58d6a5efec2246da7ae2d6a64cabe8b6ed906103ace2f2ffda1703c984fb1
summary_sha256: abb241acdabc9f9bfe3d24e378c0c92ade97a6fbe3ffe5e8794027ad1330dc6b
source_kind: talk
tags: ["kg/source", "source/talk", "topic/orchestration", "topic/infrastructure", "topic/agent-safety"]
source_url: "https://www.youtube.com/watch?v=DxP5aW4VknQ"
published: "2026-11-10"
---
# Your Sub-Agents Are a Distributed System

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Raw note]] · [[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Structured note]]

[Published source](https://www.youtube.com/watch?v=DxP5aW4VknQ)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/girish-konda|Girish Konda]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] · proposal · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r16|r16]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-d0f6b8cacae7
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-agent-state|Shared agent state]] · description · condition = Workers share stores or invoke external services. · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-8c3caa8382ca
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/unknown-effect-outcome|Unknown effect outcome]] · description · condition = Fluent output or timeout alone leaves success unestablished. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-67dcf7994649
- [[AI Engineer - Knowledge Graph/Graph/Entities/unknown-effect-outcome|Unknown effect outcome]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/duplicate-external-write|Duplicate external write]] · description · condition = Caller retries a possibly completed side-effecting operation. · [[#Evidence r05|r05]] [[#Evidence r09|r09]] ^a-b1b91f539920
- [[AI Engineer - Knowledge Graph/Graph/Entities/shared-agent-state|Shared agent state]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/correlated-evidence|Correlated evidence]] · description · example = Several workers repeat a single unverified claim. · [[#Evidence r06|r06]] [[#Evidence s09|s09]] ^a-309a249c4a6b
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/source-feeds|Source feeds]] · definition · [[#Evidence r02|r02]] [[#Evidence r08|r08]] [[#Evidence s03|s03]] [[#Evidence s04|s04]] ^a-ed3a50ff0c6b
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/at-most-once-effects|At-most-once effects]] · definition · [[#Evidence r02|r02]] [[#Evidence r09|r09]] [[#Evidence s03|s03]] [[#Evidence s05|s05]] ^a-11417f94c809
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/fan-out-budget|Fan-out budget]] · definition · [[#Evidence r02|r02]] [[#Evidence r10|r10]] [[#Evidence s03|s03]] [[#Evidence s06|s06]] ^a-1f3696e2bde7
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-handoff-outcome|Explicit handoff outcome]] · definition · [[#Evidence r02|r02]] [[#Evidence r11|r11]] [[#Evidence s03|s03]] [[#Evidence s07|s07]] ^a-77983c79c380
- [[AI Engineer - Knowledge Graph/Graph/Entities/source-feeds|Source feeds]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/source-freshness-check|Source freshness check]] · recommendation · check = At point of use; preserve source/version, scope and separate read, effective and used timestamps. · [[#Evidence r08|r08]] [[#Evidence s04|s04]] ^a-a8e4a6225541
- [[AI Engineer - Knowledge Graph/Graph/Entities/at-most-once-effects|At-most-once effects]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/action-identity|Action identity]] · recommendation · scope = Use authorization once for the identified action. · [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-76fb60e931ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/at-most-once-effects|At-most-once effects]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/read-back-verification|Read-back verification]] · recommendation · [[#Evidence r09|r09]] [[#Evidence s05|s05]] [[#Evidence s11|s11]] ^a-82debabf11e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/at-most-once-effects|At-most-once effects]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fencing-token|Fencing token]] · recommendation · purpose = Reject stale writes from a paused or superseded worker. · [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-4f701361e6ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/at-most-once-effects|At-most-once effects]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/duplicate-external-write|Duplicate external write]] · recommendation · [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-d8ddcac5e6c2
- [[AI Engineer - Knowledge Graph/Graph/Entities/fan-out-budget|Fan-out budget]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-coordinator-dispatch|Bounded coordinator dispatch]] · recommendation · controls = Gates, bounded waits, session caps, and per-service refusals. · [[#Evidence r10|r10]] [[#Evidence s06|s06]] [[#Evidence s11|s11]] ^a-b93ac2ffcd58
- [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-coordinator-dispatch|Bounded coordinator dispatch]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/reserve-capacity-step|Reserve capacity before launch]] · recommendation · [[#Evidence r10|r10]] [[#Evidence s11|s11]] ^a-5ff83fd9080b
- [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-coordinator-dispatch|Bounded coordinator dispatch]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/launch-worker-step|Launch worker]] · recommendation · [[#Evidence r10|r10]] [[#Evidence s11|s11]] ^a-b88bb358e4f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/reserve-capacity-step|Reserve capacity before launch]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/launch-worker-step|Launch worker]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-coordinator-dispatch|Bounded coordinator dispatch]] · [[#Evidence r10|r10]] [[#Evidence s11|s11]] ^a-6f2ed7760fe8
- [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-handoff-outcome|Explicit handoff outcome]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/unknown-effect-outcome|Unknown effect outcome]] · recommendation · enum = completed, failed, cancelled, rejected, partial, stale, unknown · [[#Evidence r05|r05]] [[#Evidence r11|r11]] [[#Evidence s07|s07]] ^a-6305f20a566a
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-output-validation|Agent output validation]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-handoff-outcome|Explicit handoff outcome]] · recommendation · scope = Validate schema, evidence and freshness in code, and recompute verifiable values. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence s11|s11]] ^a-0e0f1d6be458
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-output-validation|Agent output validation]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/correlated-evidence|Correlated evidence]] · illustration · recalculation = 10/1,000 and 6/600 both equal 1%; matching summaries do not confirm the alleged improvement. · [[#Evidence r06|r06]] [[#Evidence r11|r11]] [[#Evidence s10|s10]] ^a-bf47243f1416
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcp-init-timeout-case|MCP Pacemaker initialization timeout]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/mcp-pacemaker|MCP Pacemaker]] · reported · timeout seconds = 30 · response = Separate initialization from the ordinary call timeout. · [[#Evidence r02|r02]] [[#Evidence r05|r05]] [[#Evidence s08|s08]] ^a-a266ea2f1d7a
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcp-crash-masking-case|MCP Pacemaker crash masking]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/mcp-pacemaker|MCP Pacemaker]] · reported · response = Record timeout as unknown while retaining the original crash cause. · [[#Evidence r05|r05]] [[#Evidence s08|s08]] ^a-5d6ddb357f5e
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-compensation|Explicit compensation]] · description · condition = Partial work needs an explicit compensation design; no automatic rollback or exactly-once delivery. · [[#Evidence r13|r13]] [[#Evidence s12|s12]] ^a-122a1dc8650c
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-agent-state|Shared agent state]] · description · scope = No truth guarantee or global clock; consistency and availability trade-offs remain. · [[#Evidence r13|r13]] [[#Evidence s12|s12]] ^a-9ba2fd11ebc1
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] · recommendation · condition = May be unnecessary for text drafts reviewed before action or workflows without a single orchestrator. · [[#Evidence r14|r14]] [[#Evidence s12|s12]] ^a-d0a2dd979cc9

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-d0f6b8cacae7|a-d0f6b8cacae7]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-d0f6b8cacae7|a-d0f6b8cacae7]] [[#^a-8c3caa8382ca|a-8c3caa8382ca]] [[#^a-ed3a50ff0c6b|a-ed3a50ff0c6b]] [[#^a-11417f94c809|a-11417f94c809]] [[#^a-1f3696e2bde7|a-1f3696e2bde7]] [[#^a-77983c79c380|a-77983c79c380]] [[#^a-a266ea2f1d7a|a-a266ea2f1d7a]]
- r03 · Raw 13–13 · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · [[#Evidence r03|evidence]] for [[#^a-8c3caa8382ca|a-8c3caa8382ca]]
- r04 · Raw 15–15 · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · [[#Evidence r04|evidence]] for [[#^a-67dcf7994649|a-67dcf7994649]]
- r05 · Raw 17–17 · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · [[#Evidence r05|evidence]] for [[#^a-67dcf7994649|a-67dcf7994649]] [[#^a-b1b91f539920|a-b1b91f539920]] [[#^a-6305f20a566a|a-6305f20a566a]] [[#^a-a266ea2f1d7a|a-a266ea2f1d7a]] [[#^a-5d6ddb357f5e|a-5d6ddb357f5e]]
- r06 · Raw 19–19 · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · [[#Evidence r06|evidence]] for [[#^a-309a249c4a6b|a-309a249c4a6b]] [[#^a-bf47243f1416|a-bf47243f1416]]
- r07 · Raw 24–24 · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · [[#Evidence r07|evidence]] for [[#^a-d0f6b8cacae7|a-d0f6b8cacae7]]
- r08 · Raw 28–28 · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · [[#Evidence r08|evidence]] for [[#^a-ed3a50ff0c6b|a-ed3a50ff0c6b]] [[#^a-a8e4a6225541|a-a8e4a6225541]]
- r09 · Raw 30–30 · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · [[#Evidence r09|evidence]] for [[#^a-b1b91f539920|a-b1b91f539920]] [[#^a-11417f94c809|a-11417f94c809]] [[#^a-76fb60e931ea|a-76fb60e931ea]] [[#^a-82debabf11e8|a-82debabf11e8]] [[#^a-4f701361e6ba|a-4f701361e6ba]] [[#^a-d8ddcac5e6c2|a-d8ddcac5e6c2]]
- r10 · Raw 32–32 · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · [[#Evidence r10|evidence]] for [[#^a-1f3696e2bde7|a-1f3696e2bde7]] [[#^a-b93ac2ffcd58|a-b93ac2ffcd58]] [[#^a-5ff83fd9080b|a-5ff83fd9080b]] [[#^a-b88bb358e4f3|a-b88bb358e4f3]] [[#^a-6f2ed7760fe8|a-6f2ed7760fe8]]
- r11 · Raw 34–34 · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · [[#Evidence r11|evidence]] for [[#^a-77983c79c380|a-77983c79c380]] [[#^a-6305f20a566a|a-6305f20a566a]] [[#^a-0e0f1d6be458|a-0e0f1d6be458]] [[#^a-bf47243f1416|a-bf47243f1416]]
- r12 · Raw 39–39 · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · [[#Evidence r12|evidence]] for [[#^a-0e0f1d6be458|a-0e0f1d6be458]]
- r13 · Raw 41–41 · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · [[#Evidence r13|evidence]] for [[#^a-122a1dc8650c|a-122a1dc8650c]] [[#^a-9ba2fd11ebc1|a-9ba2fd11ebc1]]
- r14 · Raw 43–43 · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · [[#Evidence r14|evidence]] for [[#^a-d0a2dd979cc9|a-d0a2dd979cc9]]
- r15 · Raw 46–46 · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · metadata · Canonical talk link.
- r16 · Raw 50–50 · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · [[#Evidence r16|evidence]] for [[#^a-d0f6b8cacae7|a-d0f6b8cacae7]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-d0f6b8cacae7|a-d0f6b8cacae7]] [[#^a-8c3caa8382ca|a-8c3caa8382ca]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-d0f6b8cacae7|a-d0f6b8cacae7]] [[#^a-67dcf7994649|a-67dcf7994649]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-ed3a50ff0c6b|a-ed3a50ff0c6b]] [[#^a-11417f94c809|a-11417f94c809]] [[#^a-1f3696e2bde7|a-1f3696e2bde7]] [[#^a-77983c79c380|a-77983c79c380]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-ed3a50ff0c6b|a-ed3a50ff0c6b]] [[#^a-a8e4a6225541|a-a8e4a6225541]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-11417f94c809|a-11417f94c809]] [[#^a-76fb60e931ea|a-76fb60e931ea]] [[#^a-82debabf11e8|a-82debabf11e8]] [[#^a-4f701361e6ba|a-4f701361e6ba]] [[#^a-d8ddcac5e6c2|a-d8ddcac5e6c2]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-1f3696e2bde7|a-1f3696e2bde7]] [[#^a-b93ac2ffcd58|a-b93ac2ffcd58]]
- s07 · Structured 32–32 · Key concepts and mechanisms · [[#Evidence s07|evidence]] for [[#^a-77983c79c380|a-77983c79c380]] [[#^a-6305f20a566a|a-6305f20a566a]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-a266ea2f1d7a|a-a266ea2f1d7a]] [[#^a-5d6ddb357f5e|a-5d6ddb357f5e]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-309a249c4a6b|a-309a249c4a6b]]
- s10 · Structured 38–38 · Evidence and examples · [[#Evidence s10|evidence]] for [[#^a-bf47243f1416|a-bf47243f1416]]
- s11 · Structured 42–42 · Practical implications · [[#Evidence s11|evidence]] for [[#^a-82debabf11e8|a-82debabf11e8]] [[#^a-b93ac2ffcd58|a-b93ac2ffcd58]] [[#^a-5ff83fd9080b|a-5ff83fd9080b]] [[#^a-b88bb358e4f3|a-b88bb358e4f3]] [[#^a-6f2ed7760fe8|a-6f2ed7760fe8]] [[#^a-0e0f1d6be458|a-0e0f1d6be458]]
- s12 · Structured 46–46 · Limitations and open questions · [[#Evidence s12|evidence]] for [[#^a-122a1dc8650c|a-122a1dc8650c]] [[#^a-9ba2fd11ebc1|a-9ba2fd11ebc1]] [[#^a-d0a2dd979cc9|a-d0a2dd979cc9]]
- s13 · Structured 50–50 · Knowledge graph · navigation · Existing topic-index links.
- s14 · Structured 51–51 · Knowledge graph · navigation · Existing topic-index links.

### Evidence r01

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Your Sub-Agents Are a Distributed System. Treat Them Like One. — Girish Konda, Microsoft** (`[http://www.youtube.com/watch?v=DxP5aW4VknQ](http://www.youtube.com/watch?v=DxP5aW4VknQ)`), published on **2026-11-10** by **AI Engineer** (23m 01s), focusing on coding agents, engineering setups, prompting/rules, harnesses/scaffolding, and how developers use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · High-Level Overview · lines 7–7

> **Girish Konda**, a principal software engineer at Microsoft (speaking in a personal capacity and sharing open-source work such as **MCP Pacemaker**, a supervised bridge for MCP servers), argues that multi-agent setups—where an orchestrator splits work across concurrent sub-agents reading shared state and calling real external systems (databases, APIs, CI, deployments)—are **distributed systems** [​[00:00](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=0)], [​[00:45](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=45)], [​[01:08](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=68)], [​[01:20](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=80)]. Treating a sub-agent handoff like a plain text-in / text-out function hides classic distributed systems failure modes, so Konda proposes a practical consistency framework he calls **SAFE** (**S**ource feeds, **A**t-most-once effects, **F**an-out budgets, **E**xplicit outcomes) enforced in code rather than relying on hope or prompts [​[01:40](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=100)], [​[10:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=619)], [​[18:54](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1134)], [​[22:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1339)].

### Evidence r03

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · lines 13–13

> - **Sub-agents as concurrent workers over shared state:** When an orchestrator fans out tasks to parallel sub-agents over shared memory/files/worktrees/issues/stores and external side-effecting tools, concurrency bugs emerge—even though sub-agents often look like simple string-in, string-out calls [​[00:45](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=45)], [​[01:40](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=100)].

### Evidence r04

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · lines 15–15

> - **Partial failures & fluent guesses:** Unlike a normal function that raises an exception on failure, a half-finished or hallucinating sub-agent can return fluent, normal-looking text with the same outward shape as success [​[01:57](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=117)], [​[03:44](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=224)], [​[03:54](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=234)]. Konda illustrates three sub-agents reaching the same "benign" conclusion on an alert via real telemetry lookup, title matching, or pure hallucination—where downstream steps only see the conclusion, not how much real work backed it [​[04:07](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=247)], [​[04:43](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=283)].

### Evidence r05

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · lines 17–17

> - **Timeouts, FLP/failure detectors & MCP Pacemaker lessons:** When a call times out, it is indistinguishable from the outside whether the worker is still running, crashed, or its reply was lost (tying back to FLP impossibility and Chandra–Toueg failure detectors) [​[04:56](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=296)], [​[05:11](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=311)]. In **MCP Pacemaker**, Konda ran into both sides: a slow first-run server download hitting a 30-second call timeout (fixed by giving `initialize` its own timeout) and a server crash getting masked when a later timeout overrode the exit code (fixed by recording timeouts as suspicion/unknown while preserving the real crash cause) [​[05:26](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=326)], [​[05:47](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=347)], [​[05:56](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=356)].

### Evidence r06

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 1. Coding Agents & Why Sub-Agent Handoffs Fail Like Distributed Systems · lines 19–19

> - **Dirty reads & fake quorums:** Drawing on SQL isolation critiques and weighted voting/quorum concepts, Konda warns that having three sub-agents read the same shared context where one agent wrote an unverified guess (e.g., claiming error rate fell 80%) is not independent quorum agreement—it is reading one unverified claim three times [​[07:32](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=452)], [​[08:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=499)], [​[08:35](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=515)], [​[08:53](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=533)].

### Evidence r07

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · lines 24–24

> Instead of assuming strong global consistency across agents, Konda uses **SAFE** for sub-agents touching real production systems [​[10:19](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=619)], [​[21:45](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1305)]:

### Evidence r08

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · lines 28–28

> - **S — Source feeds (provenance & freshness):** Treat facts as structured records carrying claim/revision, source/version, scope, and timestamps (when data was current, read, and used)—checking freshness where the fact is applied (e.g., rejecting a stale record past a freshness window) and separating observations (which have a source and read time) from inferences [​[11:36](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=696)], [​[12:04](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=724)], [​[12:25](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=745)], [​[13:00](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=780)].

### Evidence r09

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · lines 30–30

> - **A — At-most-once effects (idempotency, read-back & fencing tokens):** Because an unknown outcome on a side-effecting tool call (like creating a PR) can cause duplicate writes on retry (the classic 1984 RPC uncertainty problem), bind approvals/side-effect rights to a specific action identity, use them once, confirm via read-back rather than assuming "submitted" means done, and apply fencing-token-style discipline when work pauses and resumes so stale workers/sessions cannot overwrite newer ones [​[13:15](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=795)], [​[13:46](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=826)], [​[15:17](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=917)], [​[15:36](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=936)], [​[16:23](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=983)].

### Evidence r10

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · lines 32–32

> - **F — Fan-out budgets & backpressure:** Prevent thundering herds and lock contention—such as concurrent `npx` cold starts colliding on a shared package cache—using concurrency gates, bounded timeouts with explicit availability trade-offs (e.g., releasing a gate after 15 seconds rather than hanging forever), session caps with bounded waits, reserving capacity _before_ synchronous starts, and per-downstream budgets/refusals for sub-agents [​[16:46](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1006)], [​[17:34](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1054)], [​[18:10](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1090)], [​[18:22](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1102)], [​[18:31](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1111)].

### Evidence r11

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 2. Engineering Setups, Harnesses & The SAFE Consistency Model · lines 34–34

> - **E — Explicit outcomes & code-enforced checks:** End handoffs in explicit states (`completed`, `failed`, `cancelled`, `rejected`, `partial`, `stale`, `unknown`) rather than raw prose, and validate agent outputs in code as untrusted input (checking schemas, evidence, freshness, and recomputing math—such as catching a claimed "drop" from 10/1,000 to 6/600 that is actually `1%` in both cases) instead of letting the same model self-certify a check [​[06:16](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=376)], [​[06:33](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=393)], [​[18:40](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1120)], [​[18:54](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1134)], [​[19:29](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1169)].

### Evidence r12

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · lines 39–39

> - **Enforce boundaries in code, not just prompts or warnings:** Relying on prompts or letting a model write a warning paragraph underneath a rejected claim doesn't create a real system boundary [​[19:15](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1155)], [​[19:22](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1162)]. Similarly, in MCP, an "idempotent" hint is only a hint unless enforced, and text-only rate-limit messages may be ignored by orchestrator code [​[14:25](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=865)], [​[17:22](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1042)].

### Evidence r13

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · lines 41–41

> - **Trade-offs & scope limits (CAP / PACELC / Sagas):** Konda notes that SAFE does not make facts inherently true, guarantee exactly-once delivery across lost replies, automatically roll back partial work without explicit Saga-style compensation steps, or establish a single global clock across workers—and reflects CAP/PACELC trade-offs between availability, consistency, and latency [​[20:03](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1203)], [​[20:41](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1241)], [​[21:05](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1265)].

### Evidence r14

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · lines 43–43

> - **When to skip the overhead:** If a sub-agent is only drafting text for a human to read before any action happens, or if you have no single orchestrator point, heavy distributed-system machinery can be unnecessary overhead [​[21:25](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1285)], [​[21:36](https://www.youtube.com/watch?v=DxP5aW4VknQ&t=1296)].

### Evidence r16

[[AI Engineer - Raw/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · 3. Prompting, Rules & Where This Approach Fits (or Doesn't) · lines 50–50

> This video directly addresses multi-agent coordination, failure modes, harnesses, and how to engineer reliable agent workflows using distributed systems principles.

### Evidence s01

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Overview · lines 20–20

> A reliability model for multi-agent systems in which workers share state and call real services. It applies distributed-systems thinking to agent handoffs, retries, evidence, concurrency, and side effects.

### Evidence s02

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Central claim · lines 24–24

> A fluent sub-agent response is not proof of success. Treat multi-agent coordination as a distributed system and enforce provenance, idempotency, budgets, and explicit outcomes in code.

### Evidence s03

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Key concepts and mechanisms · lines 28–28

> - **SAFE:** Source feeds, At-most-once effects, Fan-out budgets, and Explicit outcomes.

### Evidence s04

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Provenance and freshness:** facts carry source, version, scope, and timestamps; observations remain distinct from inferences.

### Evidence s05

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Side-effect control:** action identities, read-back verification, and fencing prevent duplicate or stale writes.

### Evidence s06

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Bounded concurrency:** gates, reservations, caps, and downstream budgets avert thundering herds.

### Evidence s07

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Key concepts and mechanisms · lines 32–32

> - **Typed outcomes:** completed, failed, cancelled, rejected, partial, stale, and unknown replace optimistic prose.

### Evidence s08

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Evidence and examples · lines 36–36

> - MCP Pacemaker exposed separate initialization-timeout and crash-masking failures.

### Evidence s09

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Evidence and examples · lines 37–37

> - Multiple agents repeating an unverified claim is a fake quorum, not independent confirmation.

### Evidence s10

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Evidence and examples · lines 38–38

> - Recomputing a rate example catches an apparent improvement that is mathematically unchanged.

### Evidence s11

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Practical implications · lines 42–42

> Validate agents’ evidence and output schemas outside the model, reserve capacity before fan-out, and make every external effect idempotent and observable.

### Evidence s12

[[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Source note]] · Limitations and open questions · lines 46–46

> SAFE does not establish universal truth, exactly-once delivery, global time, or automatic compensation. It is unnecessary overhead for purely drafted, human-reviewed work.

<!-- kg-data
{
  "id": "konda-distributed-agents-2026",
  "raw": "Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft.md",
  "title": "Your Sub-Agents Are a Distributed System",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=DxP5aW4VknQ",
  "published": "2026-11-10",
  "entities": {
    "girish-konda": [
      "Girish Konda",
      "person",
      "Software engineer presenting SAFE and MCP Pacemaker in a personal capacity."
    ],
    "safe-agent-consistency": [
      "SAFE agent consistency framework",
      "method",
      "Konda's source feeds, at-most-once effects, fan-out budgets and explicit outcomes for agents acting on external systems."
    ],
    "source-feeds": [
      "Source feeds",
      "rule",
      "Carry the original source, date, scope, revision and applicability of observations."
    ],
    "at-most-once-effects": [
      "At-most-once effects",
      "rule",
      "Bind authorization to an action identity and use read-back to reduce duplicate or stale effects."
    ],
    "fan-out-budget": [
      "Fan-out budget",
      "rule",
      "Limit and reserve concurrency per service or workflow before dispatch."
    ],
    "explicit-handoff-outcome": [
      "Explicit handoff outcome",
      "rule",
      "Return a typed completion, failure, cancellation, rejection, partial, stale, or unknown result."
    ],
    "unknown-effect-outcome": [
      "Unknown effect outcome",
      "state",
      "The caller cannot determine whether the operation took effect."
    ],
    "mcp-pacemaker": [
      "MCP Pacemaker",
      "implementation",
      "Konda's supervised bridge for MCP servers."
    ],
    "shared-agent-state": [
      "Shared agent state",
      "state",
      "Files, issues, memory, worktrees, or stores concurrently visible to agents."
    ],
    "duplicate-external-write": [
      "Duplicate external write",
      "problem",
      "Reapplying a change following an ambiguous result creates an unintended second effect."
    ],
    "read-back-verification": [
      "Read-back verification",
      "activity",
      "Inspect persisted external state to determine whether an action took effect."
    ],
    "action-identity": [
      "Action identity",
      "artifact",
      "Identifier binding approval and at-most-once controls to one external action."
    ],
    "fencing-token": [
      "Fencing token",
      "artifact",
      "Version token used to reject writes from superseded workers."
    ],
    "correlated-evidence": [
      "Correlated evidence",
      "problem",
      "Apparently separate judgments inherit the same underlying assertion."
    ],
    "agent-output-validation": [
      "Agent output validation",
      "activity",
      "Enforce schema, provenance, freshness, and evidence checks on an agent result."
    ],
    "source-freshness-check": [
      "Source freshness check",
      "activity",
      "Check whether a source observation is fresh enough when used."
    ],
    "mcp-init-timeout-case": [
      "MCP Pacemaker initialization timeout",
      "event",
      "Case where first initialization exceeded a normal call timeout."
    ],
    "mcp-crash-masking-case": [
      "MCP Pacemaker crash masking",
      "event",
      "Case where a subsequent timeout obscured an earlier server crash."
    ],
    "bounded-coordinator-dispatch": [
      "Bounded coordinator dispatch",
      "process",
      "Reserve downstream capacity before launching worker calls and enforce the reserved budget."
    ],
    "reserve-capacity-step": [
      "Reserve capacity before launch",
      "step",
      "Claim a bounded downstream slot before dispatch."
    ],
    "launch-worker-step": [
      "Launch worker",
      "step",
      "Dispatch the worker after capacity is reserved."
    ],
    "explicit-compensation": [
      "Explicit compensation",
      "activity",
      "Repair or undo a partial effect by a separately designed follow-up action."
    ]
  },
  "claims": [
    [
      "girish-konda",
      "proposes",
      "safe-agent-consistency",
      "proposal",
      [
        "r01",
        "r02",
        "r07",
        "r16",
        "s01",
        "s02"
      ]
    ],
    [
      "multi-agent-orchestration",
      "uses",
      "shared-agent-state",
      "description",
      [
        "r02",
        "r03",
        "s01"
      ],
      {
        "condition": "Workers share stores or invoke external services."
      }
    ],
    [
      "agent-handoff",
      "has_outcome",
      "unknown-effect-outcome",
      "description",
      [
        "r04",
        "r05",
        "s02"
      ],
      {
        "condition": "Fluent output or timeout alone leaves success unestablished."
      }
    ],
    [
      "unknown-effect-outcome",
      "contributes_to",
      "duplicate-external-write",
      "description",
      [
        "r05",
        "r09"
      ],
      {
        "condition": "Caller retries a possibly completed side-effecting operation."
      }
    ],
    [
      "shared-agent-state",
      "contributes_to",
      "correlated-evidence",
      "description",
      [
        "r06",
        "s09"
      ],
      {
        "example": "Several workers repeat a single unverified claim."
      }
    ],
    [
      "safe-agent-consistency",
      "has_part",
      "source-feeds",
      "definition",
      [
        "r02",
        "r08",
        "s03",
        "s04"
      ]
    ],
    [
      "safe-agent-consistency",
      "has_part",
      "at-most-once-effects",
      "definition",
      [
        "r02",
        "r09",
        "s03",
        "s05"
      ]
    ],
    [
      "safe-agent-consistency",
      "has_part",
      "fan-out-budget",
      "definition",
      [
        "r02",
        "r10",
        "s03",
        "s06"
      ]
    ],
    [
      "safe-agent-consistency",
      "has_part",
      "explicit-handoff-outcome",
      "definition",
      [
        "r02",
        "r11",
        "s03",
        "s07"
      ]
    ],
    [
      "source-feeds",
      "requires",
      "source-freshness-check",
      "recommendation",
      [
        "r08",
        "s04"
      ],
      {
        "check": "At point of use; preserve source/version, scope and separate read, effective and used timestamps."
      }
    ],
    [
      "at-most-once-effects",
      "uses",
      "action-identity",
      "recommendation",
      [
        "r09",
        "s05"
      ],
      {
        "scope": "Use authorization once for the identified action."
      }
    ],
    [
      "at-most-once-effects",
      "uses",
      "read-back-verification",
      "recommendation",
      [
        "r09",
        "s05",
        "s11"
      ]
    ],
    [
      "at-most-once-effects",
      "uses",
      "fencing-token",
      "recommendation",
      [
        "r09",
        "s05"
      ],
      {
        "purpose": "Reject stale writes from a paused or superseded worker."
      }
    ],
    [
      "at-most-once-effects",
      "mitigates",
      "duplicate-external-write",
      "recommendation",
      [
        "r09",
        "s05"
      ]
    ],
    [
      "fan-out-budget",
      "supports",
      "bounded-coordinator-dispatch",
      "recommendation",
      [
        "r10",
        "s06",
        "s11"
      ],
      {
        "controls": "Gates, bounded waits, session caps, and per-service refusals."
      }
    ],
    [
      "bounded-coordinator-dispatch",
      "has_step",
      "reserve-capacity-step",
      "recommendation",
      [
        "r10",
        "s11"
      ]
    ],
    [
      "bounded-coordinator-dispatch",
      "has_step",
      "launch-worker-step",
      "recommendation",
      [
        "r10",
        "s11"
      ]
    ],
    [
      "reserve-capacity-step",
      "precedes",
      "launch-worker-step",
      "recommendation",
      [
        "r10",
        "s11"
      ],
      {
        "workflow": "bounded-coordinator-dispatch"
      }
    ],
    [
      "explicit-handoff-outcome",
      "uses",
      "unknown-effect-outcome",
      "recommendation",
      [
        "r05",
        "r11",
        "s07"
      ],
      {
        "enum": "completed, failed, cancelled, rejected, partial, stale, unknown"
      }
    ],
    [
      "agent-output-validation",
      "enforces",
      "explicit-handoff-outcome",
      "recommendation",
      [
        "r11",
        "r12",
        "s11"
      ],
      {
        "scope": "Validate schema, evidence and freshness in code, and recompute verifiable values."
      }
    ],
    [
      "agent-output-validation",
      "mitigates",
      "correlated-evidence",
      "illustration",
      [
        "r06",
        "r11",
        "s10"
      ],
      {
        "recalculation": "10/1,000 and 6/600 both equal 1%; matching summaries do not confirm the alleged improvement."
      }
    ],
    [
      "mcp-init-timeout-case",
      "observed_in",
      "mcp-pacemaker",
      "reported",
      [
        "r02",
        "r05",
        "s08"
      ],
      {
        "timeout_seconds": 30,
        "response": "Separate initialization from the ordinary call timeout."
      }
    ],
    [
      "mcp-crash-masking-case",
      "observed_in",
      "mcp-pacemaker",
      "reported",
      [
        "r05",
        "s08"
      ],
      {
        "response": "Record timeout as unknown while retaining the original crash cause."
      }
    ],
    [
      "safe-agent-consistency",
      "has_constraint",
      "explicit-compensation",
      "description",
      [
        "r13",
        "s12"
      ],
      {
        "condition": "Partial work needs an explicit compensation design; no automatic rollback or exactly-once delivery."
      }
    ],
    [
      "safe-agent-consistency",
      "has_constraint",
      "shared-agent-state",
      "description",
      [
        "r13",
        "s12"
      ],
      {
        "scope": "No truth guarantee or global clock; consistency and availability trade-offs remain."
      }
    ],
    [
      "safe-agent-consistency",
      "has_constraint",
      "multi-agent-orchestration",
      "recommendation",
      [
        "r14",
        "s12"
      ],
      {
        "condition": "May be unnecessary for text drafts reviewed before action or workflows without a single orchestrator."
      }
    ]
  ],
  "dispositions": {
    "r15": [
      "metadata",
      "Canonical talk link."
    ],
    "s13": [
      "navigation",
      "Existing topic-index links."
    ],
    "s14": [
      "navigation",
      "Existing topic-index links."
    ]
  },
  "raw_sha256": "8df58d6a5efec2246da7ae2d6a64cabe8b6ed906103ace2f2ffda1703c984fb1",
  "summary_sha256": "abb241acdabc9f9bfe3d24e378c0c92ade97a6fbe3ffe5e8794027ad1330dc6b"
}
-->
