---
type: kg-source
kg_id: schroeder-standard-agents-2026
document_key: "youtube:3Krz7Rdd4JI"
raw_sha256: ff5e303a3228ff15e34c3ce04a4ff6aeb0f2dda345b8172290eeac1763664327
summary_sha256: f45534d875c98fb6167b402a19ce42a3aef3e08b314684a1a6d31eaab7055fbd
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-harnesses", "topic/orchestration", "topic/evaluation"]
source_url: "https://www.youtube.com/watch?v=3Krz7Rdd4JI"
published: "2026-11-10"
---
# Every Company Is Building Agents That Can't Work Together

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Raw note]] · [[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Structured note]]

[Published source](https://www.youtube.com/watch?v=3Krz7Rdd4JI)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/justin-schroeder|Justin Schroeder]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-specification|Standard Agent Specification]] · proposal · purpose = Make code-defined agents portable, composable, and shareable across compatible hosts. · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r06|r06]] [[#Evidence r12|r12]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s11|s11]] ^a-7bed35924ddb
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-builder|Standard Agent Builder]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-specification|Standard Agent Specification]] · description · [[#Evidence r02|r02]] [[#Evidence r10|r10]] ^a-24dc1f71ff7a
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-specification|Standard Agent Specification]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] · description · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence s04|s04]] [[#Evidence s10|s10]] ^a-b4e193bdf789
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/typescript|TypeScript]] · description · purpose = Type checking and bundling for distribution. · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-b0ba2b92199a
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · [[#Evidence r04|r04]] [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-8a6869ab3344
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/authorized-toolset|Authorized toolset]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence s03|s03]] [[#Evidence s04|s04]] ^a-1fc3d0cd27db
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/model-pinning|Model pinning with fallbacks]] · description · purpose = Pair model capability and cost to the task instead of treating models as interchangeable. · [[#Evidence r08|r08]] [[#Evidence s09|s09]] ^a-e71a042534e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-thread|Standard Agent thread]] · description · [[#Evidence r09|r09]] [[#Evidence s04|s04]] ^a-5bfcd8482224
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-hook|Execution hook]] · description · [[#Evidence r09|r09]] [[#Evidence s04|s04]] ^a-82f10346023a
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-effect|Scheduled agent effect]] · description · [[#Evidence r09|r09]] [[#Evidence s04|s04]] ^a-0d9738bf8646
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-specification|Standard Agent Specification]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/standard-runtime-contract|Standard Agent runtime contract]] · description · boundary = Execution semantics remain independent of storage and hosting, such as Cloudflare Durable Objects. · [[#Evidence r06|r06]] [[#Evidence r09|r09]] [[#Evidence s01|s01]] [[#Evidence s06|s06]] ^a-ce838e8aa348
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-thread|Standard Agent thread]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/authorized-toolset|Authorized toolset]] · description · other scope = Messages, subagents, KV/file state, and optionally code sandboxing and endpoints. · [[#Evidence r09|r09]] ^a-0484ae9717a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-thread|Standard Agent thread]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-hook|Execution hook]] · description · behavior = Deterministic lifecycle events, including optional parent hooks. · [[#Evidence r09|r09]] ^a-5c87dfccf187
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-conversation-pair|Two-sided agent conversation]] **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/conversation-side-a|Conversation Side A]] · description · [[#Evidence r05|r05]] [[#Evidence s05|s05]] ^a-6253f97ecca3
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-conversation-pair|Two-sided agent conversation]] **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/conversation-side-b|Conversation Side B]] · description · participants = Agents, humans, or deterministic handlers; example is an asset worker with reviewer. · [[#Evidence r05|r05]] [[#Evidence s05|s05]] ^a-9de443d8a990
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-specification|Standard Agent Specification]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] · proposal · purpose = Enforce narrow authority and isolate evaluation, model choice, and repeatable behavior. · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence s02|s02]] [[#Evidence s03|s03]] ^a-348d0247e498
- [[AI Engineer - Knowledge Graph/Graph/Entities/battery-warranty-agent|Battery warranty agent]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] · illustration · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-50e7ab44b734
- [[AI Engineer - Knowledge Graph/Graph/Entities/battery-builder-demo|Battery warranty builder demonstration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/battery-warranty-procedure|Battery warranty procedure]] · illustration · [[#Evidence r04|r04]] [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-ede167101ef6
- [[AI Engineer - Knowledge Graph/Graph/Entities/battery-builder-demo|Battery warranty builder demonstration]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/battery-warranty-agent|Battery warranty agent]] · illustration · method = Coding agent generates definition, prompts, and scoped tools. · [[#Evidence r04|r04]] [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-857932446ffd
- [[AI Engineer - Knowledge Graph/Graph/Entities/battery-warranty-agent|Battery warranty agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/authorized-toolset|Authorized toolset]] · illustration · examples = Check battery, offer trade-in, report safety issue, ship replacement, escalate. · [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-8eeed2b8f061
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-builder|Standard Agent Builder]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-endpoint|Agent endpoint]] · description · [[#Evidence r10|r10]] [[#Evidence s08|s08]] ^a-836f97efeacf
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-builder|Standard Agent Builder]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · scope = Expose the agent itself while runtime semantics are covered elsewhere. · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence r10|r10]] [[#Evidence s01|s01]] [[#Evidence s08|s08]] ^a-88bb959a3184
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-builder|Standard Agent Builder]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/request-inspection|Request inspection]] · description · [[#Evidence r10|r10]] [[#Evidence s08|s08]] ^a-94b682823520
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-definition|Standard agent definition]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-rule|Runtime rule]] · recommendation · guidance = Encode process boundary, tools, chosen model, lifecycle and observable outcomes in code. · [[#Evidence s02|s02]] [[#Evidence s10|s10]] ^a-2c9006c09561
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-runtime-contract|Standard Agent runtime contract]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-interoperability-limit|Runtime interoperability limit]] · description · scope = Specific ecosystem; interoperability depends on adoption, and small automations may not warrant a runtime abstraction. · [[#Evidence s11|s11]] ^a-de8e70f09f9a
- [[AI Engineer - Knowledge Graph/Graph/Entities/battery-builder-demo|Battery warranty builder demonstration]] **has value** 321 seconds · reported · measurement = Time to generate in demo · approximate = True · [[#Evidence r10|r10]] ^a-4117aed30cca
- [[AI Engineer - Knowledge Graph/Graph/Entities/battery-builder-demo|Battery warranty builder demonstration]] **has value** 94 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/cache-hit-rate|Cache hit rate]] · scope = One thread example · [[#Evidence r10|r10]] [[#Evidence s08|s08]] ^a-f950734e8f39
- [[AI Engineer - Knowledge Graph/Graph/Entities/battery-builder-demo|Battery warranty builder demonstration]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/cache-hit-rate|Cache hit rate]] · reported · [[#Evidence r10|r10]] [[#Evidence s08|s08]] ^a-0a3d214a5794

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-7bed35924ddb|a-7bed35924ddb]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-7bed35924ddb|a-7bed35924ddb]] [[#^a-24dc1f71ff7a|a-24dc1f71ff7a]] [[#^a-b4e193bdf789|a-b4e193bdf789]] [[#^a-348d0247e498|a-348d0247e498]]
- r03 · Raw 13–13 · 1. Coding Agents, Domain-Scoped Agents & How to Use AI for Coding · [[#Evidence r03|evidence]] for [[#^a-1fc3d0cd27db|a-1fc3d0cd27db]] [[#^a-348d0247e498|a-348d0247e498]] [[#^a-50e7ab44b734|a-50e7ab44b734]] [[#^a-88bb959a3184|a-88bb959a3184]]
- r04 · Raw 15–15 · 1. Coding Agents, Domain-Scoped Agents & How to Use AI for Coding · [[#Evidence r04|evidence]] for [[#^a-8a6869ab3344|a-8a6869ab3344]] [[#^a-1fc3d0cd27db|a-1fc3d0cd27db]] [[#^a-50e7ab44b734|a-50e7ab44b734]] [[#^a-ede167101ef6|a-ede167101ef6]] [[#^a-857932446ffd|a-857932446ffd]]
- r05 · Raw 17–17 · 1. Coding Agents, Domain-Scoped Agents & How to Use AI for Coding · [[#Evidence r05|evidence]] for [[#^a-6253f97ecca3|a-6253f97ecca3]] [[#^a-9de443d8a990|a-9de443d8a990]]
- r06 · Raw 22–22 · 2. Engineering Setups, Runtimes & The Standard Agent Specification · [[#Evidence r06|evidence]] for [[#^a-7bed35924ddb|a-7bed35924ddb]] [[#^a-ce838e8aa348|a-ce838e8aa348]] [[#^a-88bb959a3184|a-88bb959a3184]]
- r07 · Raw 24–24 · 2. Engineering Setups, Runtimes & The Standard Agent Specification · [[#Evidence r07|evidence]] for [[#^a-b4e193bdf789|a-b4e193bdf789]] [[#^a-b0ba2b92199a|a-b0ba2b92199a]] [[#^a-8a6869ab3344|a-8a6869ab3344]]
- r08 · Raw 26–26 · 2. Engineering Setups, Runtimes & The Standard Agent Specification · [[#Evidence r08|evidence]] for [[#^a-e71a042534e6|a-e71a042534e6]]
- r09 · Raw 28–28 · 2. Engineering Setups, Runtimes & The Standard Agent Specification · [[#Evidence r09|evidence]] for [[#^a-5bfcd8482224|a-5bfcd8482224]] [[#^a-82f10346023a|a-82f10346023a]] [[#^a-0d9738bf8646|a-0d9738bf8646]] [[#^a-ce838e8aa348|a-ce838e8aa348]] [[#^a-0484ae9717a7|a-0484ae9717a7]] [[#^a-5c87dfccf187|a-5c87dfccf187]]
- r10 · Raw 33–33 · 3. Harnesses, Scaffolding & Demo Walkthrough · [[#Evidence r10|evidence]] for [[#^a-24dc1f71ff7a|a-24dc1f71ff7a]] [[#^a-50e7ab44b734|a-50e7ab44b734]] [[#^a-ede167101ef6|a-ede167101ef6]] [[#^a-857932446ffd|a-857932446ffd]] [[#^a-8eeed2b8f061|a-8eeed2b8f061]] [[#^a-836f97efeacf|a-836f97efeacf]] [[#^a-88bb959a3184|a-88bb959a3184]] [[#^a-94b682823520|a-94b682823520]] [[#^a-4117aed30cca|a-4117aed30cca]] [[#^a-f950734e8f39|a-f950734e8f39]] [[#^a-0a3d214a5794|a-0a3d214a5794]]
- r11 · Raw 36–36 · 3. Harnesses, Scaffolding & Demo Walkthrough · metadata · Canonical talk link.
- r12 · Raw 40–40 · 3. Harnesses, Scaffolding & Demo Walkthrough · [[#Evidence r12|evidence]] for [[#^a-7bed35924ddb|a-7bed35924ddb]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-7bed35924ddb|a-7bed35924ddb]] [[#^a-ce838e8aa348|a-ce838e8aa348]] [[#^a-88bb959a3184|a-88bb959a3184]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-7bed35924ddb|a-7bed35924ddb]] [[#^a-348d0247e498|a-348d0247e498]] [[#^a-2c9006c09561|a-2c9006c09561]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-1fc3d0cd27db|a-1fc3d0cd27db]] [[#^a-348d0247e498|a-348d0247e498]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-b4e193bdf789|a-b4e193bdf789]] [[#^a-b0ba2b92199a|a-b0ba2b92199a]] [[#^a-8a6869ab3344|a-8a6869ab3344]] [[#^a-1fc3d0cd27db|a-1fc3d0cd27db]] [[#^a-5bfcd8482224|a-5bfcd8482224]] [[#^a-82f10346023a|a-82f10346023a]] [[#^a-0d9738bf8646|a-0d9738bf8646]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-6253f97ecca3|a-6253f97ecca3]] [[#^a-9de443d8a990|a-9de443d8a990]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-ce838e8aa348|a-ce838e8aa348]]
- s07 · Structured 35–35 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-50e7ab44b734|a-50e7ab44b734]] [[#^a-ede167101ef6|a-ede167101ef6]] [[#^a-857932446ffd|a-857932446ffd]] [[#^a-8eeed2b8f061|a-8eeed2b8f061]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-836f97efeacf|a-836f97efeacf]] [[#^a-88bb959a3184|a-88bb959a3184]] [[#^a-94b682823520|a-94b682823520]] [[#^a-f950734e8f39|a-f950734e8f39]] [[#^a-0a3d214a5794|a-0a3d214a5794]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-e71a042534e6|a-e71a042534e6]]
- s10 · Structured 41–41 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-b4e193bdf789|a-b4e193bdf789]] [[#^a-2c9006c09561|a-2c9006c09561]]
- s11 · Structured 45–45 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-7bed35924ddb|a-7bed35924ddb]] [[#^a-de8e70f09f9a|a-de8e70f09f9a]]
- s12 · Structured 49–49 · Knowledge graph · navigation · Existing topical navigation.
- s13 · Structured 50–50 · Knowledge graph · navigation · Existing topical navigation.
- s14 · Structured 51–51 · Knowledge graph · navigation · Existing topical navigation.
- s15 · Structured 52–52 · Knowledge graph · navigation · Existing topical navigation.

### Evidence r01

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Every Company Is Building Agents That Can't Work Together — Justin Schroeder, Standard Agents** (`[http://www.youtube.com/watch?v=3Krz7Rdd4JI](http://www.youtube.com/watch?v=3Krz7Rdd4JI)`), published on **2026-11-10** by **AI Engineer** (34m 49s), focusing on coding agents, engineering setups, harnesses/scaffolding, and how developers use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · High-Level Overview · lines 7–7

> **Justin Schroeder** introduces **Standard Agents** (`standardagentspec.org`) and the **Standard Agent Specification**, arguing that while conventional wisdom says to expose business tools via MCP plus Markdown skill/`AGENTS.md` files to a single general agent, companies are still building dedicated, scoped agents for core business processes (such as HVAC warranty claims, crew scheduling, permits, financial aid, or billing disputes) [​[00:00](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=0)], [​[00:25](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=25)], [​[01:40](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=100)], [​[13:21](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=801)]. He defines agents as _deterministic software that harnesses non-deterministic model outputs_ and announces an open specification and **Standard Agent Builder** runtime so agents can be written in code, composed, packaged, and run across compatible hosts [​[13:37](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=817)], [​[28:56](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1736)].

### Evidence r03

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 1. Coding Agents, Domain-Scoped Agents & How to Use AI for Coding · lines 13–13

> - **Why dedicated agents vs. one giant general agent:** Giving an overly broad agent unrestricted tools creates liability ("if an agent can do anything, it might do anything") [​[04:20](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=260)]. Narrowing a multi-turn agent to a specific process (like a warranty claim) improves trust, repeatability, and **efficacy**—and allows targeted evaluation and model pairing (for example, using **DeepSeek V4.1 Flash** for a tightly scoped task like Gmail or warranty handling, or exposing specialized agents as tools/MCP servers to a larger model like **Opus 5.5**) [​[05:16](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=316)], [​[05:53](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=353)], [​[07:20](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=440)], [​[08:37](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=517)].

### Evidence r04

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 1. Coding Agents, Domain-Scoped Agents & How to Use AI for Coding · lines 15–15

> - **Using coding agents to author agents:** Rather than hand-writing every agent harness from scratch, Schroeder builds agents in code so coding agents (such as **Claude Code** using **Opus**) can read a process specification—like a PDF for a battery warranty workflow—and generate the agent definition, prompts, and scoped tools automatically [​[16:03](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=963)], [​[29:12](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1752)], [​[29:56](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1796)].

### Evidence r05

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 1. Coding Agents, Domain-Scoped Agents & How to Use AI for Coding · lines 17–17

> - **Pair-agent conversations & built-in QA:** Conversations in the spec have two sides (Side A and Side B), allowing AI-to-AI loops (such as an asset worker and asset reviewer catching issues like watermarks) alongside human-in-the-loop or deterministic handlers [​[19:31](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1171)], [​[21:02](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1262)], [​[22:35](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1355)].

### Evidence r06

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 2. Engineering Setups, Runtimes & The Standard Agent Specification · lines 22–22

> - **Why a harness/runtime standard is missing:** While standards exist around agents (such as MCP, skills, `AGENTS.md`, A2A, ACP, and payments), the agent **harness / runtime** itself often gets rebuilt differently in every codebase—complicating sharing, hosting portability, and composition [​[09:48](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=588)], [​[11:25](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=685)], [​[12:07](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=727)].

### Evidence r07

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 2. Engineering Setups, Runtimes & The Standard Agent Specification · lines 24–24

> - **TypeScript as the spec language:** Everything in the spec is defined in TypeScript (alongside **Rust / Rust-like** systems as the other key language class Schroeder highlights) so agents can be strongly typed, bundled/distributed cleanly (e.g., as packages), and executed rapidly without heavy build barriers [​[15:36](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=936)], [​[16:22](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=982)], [​[17:14](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1034)].

### Evidence r08

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 2. Engineering Setups, Runtimes & The Standard Agent Specification · lines 26–26

> - **Pinning models & leveraging "jaggedness":** Because models vary in strengths and cost across tasks, the spec lets agents define an explicit primary model (with fallback models) rather than swapping models blindly—taking advantage of model specialization (such as **Tencent Hunyuan3D** / `y3` for 3D zen gardens or **Typesafe AI's Jev** for decision/routing checks) [​[18:04](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1084)], [​[18:35](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1115)], [​[26:21](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1581)].

### Evidence r09

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 2. Engineering Setups, Runtimes & The Standard Agent Specification · lines 28–28

> - **Threads, sandboxes, hooks, effects & runtimes:** In the spec, each **thread** acts as an isolated working environment (with messages, tools, sub-agents, KV store, file/storage operations, optional sandboxed code execution/code mode, and optional endpoints), lifecycle **hooks** run deterministic events (and **parent hooks** let child sub-agents integrate), **effects** schedule future actions, and the **runtime contract** defines execution semantics independently of underlying storage (such as Cloudflare Durable Objects backing file reads) [​[23:24](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1404)], [​[24:12](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1452)], [​[25:04](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1504)], [​[27:27](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1647)], [​[28:02](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1682)].

### Evidence r10

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 3. Harnesses, Scaffolding & Demo Walkthrough · lines 33–33

> - **Standard Agent Builder & observability:** Schroeder demos generating a battery warranty agent in **Standard Agent Builder** (~5 minutes 21 seconds in real time), showing scoped tools (`check battery`, `offer trade-in`, `report safety issue`, `ship replacement`, `escalate to lead`), a dedicated model choice, an admin thread view with token/cache metrics (noting a 94% cache hit rate in the example) and full request inspection, plus HTTP/WebSocket endpoints and MCP exposure [​[28:56](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1736)], [​[30:44](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1844)], [​[31:12](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1872)], [​[31:42](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1902)], [​[32:38](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1958)].

### Evidence r12

[[AI Engineer - Raw/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · 3. Harnesses, Scaffolding & Demo Walkthrough · lines 40–40

> This video directly covers Justin Schroeder's presentation on standardizing agent harnesses and building composable, code-defined domain agents with the Standard Agent Specification.

### Evidence s01

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Overview · lines 20–20

> A proposal for composable, domain-scoped agents and a standard runtime contract, motivated by the fact that MCP and prompts do not standardize the agent harness itself.

### Evidence s02

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Central claim · lines 24–24

> Dedicated agents should be explicit, typed, composable software units with scoped tools, chosen models, and portable runtime semantics—not one broad, unrestricted general agent.

### Evidence s03

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Domain-scoped agents:** narrow authority improves safety, evaluation, repeatability, and model fit.

### Evidence s04

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Code-defined specifications:** TypeScript agent definitions package prompts, tools, models, threads, hooks, and effects.

### Evidence s05

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Conversation pairs:** Side A and Side B enable agent-to-agent, human-in-the-loop, and deterministic interactions.

### Evidence s06

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Runtime contract:** separate execution semantics from storage or hosting implementation.

### Evidence s07

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Evidence and examples · lines 35–35

> - A battery-warranty agent is generated from process documentation with scoped business tools.

### Evidence s08

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Evidence and examples · lines 36–36

> - The builder exposes agent endpoints and MCP access alongside thread inspection and token/cache metrics.

### Evidence s09

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Evidence and examples · lines 37–37

> - Model pinning and fallbacks are used to exploit task-specific model strengths.

### Evidence s10

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Practical implications · lines 41–41

> Define an agent’s process boundary, tools, model, lifecycle, and observable outcomes as code. Treat reusable agents as deployable products rather than ad hoc prompt bundles.

### Evidence s11

[[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Source note]] · Limitations and open questions · lines 45–45

> The proposal is a specific ecosystem and specification; adoption and interoperability remain the practical test. Not every small automation warrants its own runtime abstraction.

<!-- kg-data
{
  "id": "schroeder-standard-agents-2026",
  "raw": "Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents.md",
  "title": "Every Company Is Building Agents That Can't Work Together",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=3Krz7Rdd4JI",
  "published": "2026-11-10",
  "entities": {
    "standard-agent-specification": [
      "Standard Agent Specification",
      "artifact",
      "Open specification for code-defined portable agents, conversation threads, tools and runtimes."
    ],
    "standard-agent-builder": [
      "Standard Agent Builder",
      "implementation",
      "Runtime and builder presented as an implementation of the specification."
    ],
    "standard-agent-definition": [
      "Standard agent definition",
      "artifact",
      "Typed code packaging an agent, model, prompt, scoped tools, thread behavior and lifecycle."
    ],
    "typescript": [
      "TypeScript",
      "technology",
      "Programming language used to express definitions in the Standard Agent Specification."
    ],
    "model-pinning": [
      "Model pinning with fallbacks",
      "rule",
      "Choose a primary model for the known task and declare acceptable fallbacks."
    ],
    "standard-runtime-contract": [
      "Standard Agent runtime contract",
      "artifact",
      "The specified execution interface independent of a particular host or storage provider."
    ],
    "standard-agent-thread": [
      "Standard Agent thread",
      "environment",
      "Isolated working context with messages, tools, state, and optional runtime capabilities."
    ],
    "standard-conversation-pair": [
      "Two-sided agent conversation",
      "process",
      "Dialogue between two formal sides that may be agents, people, or deterministic handlers."
    ],
    "conversation-side-a": [
      "Conversation Side A",
      "role",
      "One participant role in a Standard Agent conversation."
    ],
    "conversation-side-b": [
      "Conversation Side B",
      "role",
      "The other participant role in a Standard Agent conversation."
    ],
    "scheduled-agent-effect": [
      "Scheduled agent effect",
      "artifact",
      "A declarative future action registered for execution by a runtime."
    ],
    "battery-warranty-agent": [
      "Battery warranty agent",
      "agent",
      "Illustrative agent generated from written warranty procedures."
    ],
    "battery-warranty-procedure": [
      "Battery warranty procedure",
      "artifact",
      "Process documentation used to generate a scoped agent definition."
    ],
    "battery-builder-demo": [
      "Battery warranty builder demonstration",
      "event",
      "Demonstration generating and viewing the scoped agent in Standard Agent Builder."
    ],
    "agent-endpoint": [
      "Agent endpoint",
      "artifact",
      "HTTP, WebSocket, or other callable interface for an agent."
    ],
    "model-context-protocol": [
      "Model Context Protocol",
      "technology",
      "Protocol connecting AI applications to external tools and context resources."
    ],
    "request-inspection": [
      "Request inspection",
      "activity",
      "Inspect request-level agent execution and token/cache metrics."
    ],
    "cache-hit-rate": [
      "Cache hit rate",
      "metric",
      "Fraction of requests or tokens with a cache hit under the stated measurement."
    ],
    "runtime-interoperability-limit": [
      "Runtime interoperability limit",
      "problem",
      "Portability depends on compatible runtimes and adoption of the same contract."
    ]
  },
  "claims": [
    [
      "justin-schroeder",
      "proposes",
      "standard-agent-specification",
      "proposal",
      [
        "r01",
        "r02",
        "r06",
        "r12",
        "s01",
        "s02",
        "s11"
      ],
      {
        "purpose": "Make code-defined agents portable, composable, and shareable across compatible hosts."
      }
    ],
    [
      "standard-agent-builder",
      "implements",
      "standard-agent-specification",
      "description",
      [
        "r02",
        "r10"
      ]
    ],
    [
      "standard-agent-specification",
      "has_part",
      "standard-agent-definition",
      "description",
      [
        "r02",
        "r07",
        "s04",
        "s10"
      ]
    ],
    [
      "standard-agent-definition",
      "uses",
      "typescript",
      "description",
      [
        "r07",
        "s04"
      ],
      {
        "purpose": "Type checking and bundling for distribution."
      }
    ],
    [
      "standard-agent-definition",
      "contains",
      "agent-prompt",
      "description",
      [
        "r04",
        "r07",
        "s04"
      ]
    ],
    [
      "standard-agent-definition",
      "contains",
      "authorized-toolset",
      "description",
      [
        "r03",
        "r04",
        "s03",
        "s04"
      ]
    ],
    [
      "standard-agent-definition",
      "contains",
      "model-pinning",
      "description",
      [
        "r08",
        "s09"
      ],
      {
        "purpose": "Pair model capability and cost to the task instead of treating models as interchangeable."
      }
    ],
    [
      "standard-agent-definition",
      "contains",
      "standard-agent-thread",
      "description",
      [
        "r09",
        "s04"
      ]
    ],
    [
      "standard-agent-definition",
      "contains",
      "execution-hook",
      "description",
      [
        "r09",
        "s04"
      ]
    ],
    [
      "standard-agent-definition",
      "contains",
      "scheduled-agent-effect",
      "description",
      [
        "r09",
        "s04"
      ]
    ],
    [
      "standard-agent-specification",
      "has_part",
      "standard-runtime-contract",
      "description",
      [
        "r06",
        "r09",
        "s01",
        "s06"
      ],
      {
        "boundary": "Execution semantics remain independent of storage and hosting, such as Cloudflare Durable Objects."
      }
    ],
    [
      "standard-agent-thread",
      "contains",
      "authorized-toolset",
      "description",
      [
        "r09"
      ],
      {
        "other_scope": "Messages, subagents, KV/file state, and optionally code sandboxing and endpoints."
      }
    ],
    [
      "standard-agent-thread",
      "uses",
      "execution-hook",
      "description",
      [
        "r09"
      ],
      {
        "behavior": "Deterministic lifecycle events, including optional parent hooks."
      }
    ],
    [
      "standard-conversation-pair",
      "has_role",
      "conversation-side-a",
      "description",
      [
        "r05",
        "s05"
      ]
    ],
    [
      "standard-conversation-pair",
      "has_role",
      "conversation-side-b",
      "description",
      [
        "r05",
        "s05"
      ],
      {
        "participants": "Agents, humans, or deterministic handlers; example is an asset worker with reviewer."
      }
    ],
    [
      "standard-agent-specification",
      "supports",
      "domain-specialist-agent",
      "proposal",
      [
        "r02",
        "r03",
        "s02",
        "s03"
      ],
      {
        "purpose": "Enforce narrow authority and isolate evaluation, model choice, and repeatable behavior."
      }
    ],
    [
      "battery-warranty-agent",
      "instance_of",
      "domain-specialist-agent",
      "illustration",
      [
        "r03",
        "r04",
        "r10",
        "s07"
      ]
    ],
    [
      "battery-builder-demo",
      "uses",
      "battery-warranty-procedure",
      "illustration",
      [
        "r04",
        "r10",
        "s07"
      ]
    ],
    [
      "battery-builder-demo",
      "produces",
      "battery-warranty-agent",
      "illustration",
      [
        "r04",
        "r10",
        "s07"
      ],
      {
        "method": "Coding agent generates definition, prompts, and scoped tools."
      }
    ],
    [
      "battery-warranty-agent",
      "uses",
      "authorized-toolset",
      "illustration",
      [
        "r10",
        "s07"
      ],
      {
        "examples": "Check battery, offer trade-in, report safety issue, ship replacement, escalate."
      }
    ],
    [
      "standard-agent-builder",
      "exposes",
      "agent-endpoint",
      "description",
      [
        "r10",
        "s08"
      ]
    ],
    [
      "standard-agent-builder",
      "uses",
      "model-context-protocol",
      "description",
      [
        "r03",
        "r06",
        "r10",
        "s01",
        "s08"
      ],
      {
        "scope": "Expose the agent itself while runtime semantics are covered elsewhere."
      }
    ],
    [
      "standard-agent-builder",
      "supports",
      "request-inspection",
      "description",
      [
        "r10",
        "s08"
      ]
    ],
    [
      "standard-agent-definition",
      "requires",
      "runtime-rule",
      "recommendation",
      [
        "s02",
        "s10"
      ],
      {
        "guidance": "Encode process boundary, tools, chosen model, lifecycle and observable outcomes in code."
      }
    ],
    [
      "standard-runtime-contract",
      "has_constraint",
      "runtime-interoperability-limit",
      "description",
      [
        "s11"
      ],
      {
        "scope": "Specific ecosystem; interoperability depends on adoption, and small automations may not warrant a runtime abstraction."
      }
    ],
    [
      "battery-builder-demo",
      "has_value",
      {
        "value": 321,
        "unit": "seconds",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "measurement": "Time to generate in demo",
        "approximate": true
      }
    ],
    [
      "battery-builder-demo",
      "has_value",
      {
        "value": 94,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r10",
        "s08"
      ],
      {
        "metric": "cache-hit-rate",
        "scope": "One thread example"
      }
    ],
    [
      "battery-builder-demo",
      "has_metric",
      "cache-hit-rate",
      "reported",
      [
        "r10",
        "s08"
      ]
    ]
  ],
  "dispositions": {
    "r11": [
      "metadata",
      "Canonical talk link."
    ],
    "s12": [
      "navigation",
      "Existing topical navigation."
    ],
    "s13": [
      "navigation",
      "Existing topical navigation."
    ],
    "s14": [
      "navigation",
      "Existing topical navigation."
    ],
    "s15": [
      "navigation",
      "Existing topical navigation."
    ]
  },
  "raw_sha256": "ff5e303a3228ff15e34c3ce04a4ff6aeb0f2dda345b8172290eeac1763664327",
  "summary_sha256": "f45534d875c98fb6167b402a19ce42a3aef3e08b314684a1a6d31eaab7055fbd"
}
-->
