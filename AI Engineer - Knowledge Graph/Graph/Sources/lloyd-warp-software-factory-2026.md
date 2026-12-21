---
type: kg-source
kg_id: lloyd-warp-software-factory-2026
document_key: "youtube:nKjPBAw_N_0"
raw_sha256: 46be15d1a8cb3c757e9928b7020ad6ecd732b040053555b5196d6faf4d3daabc
summary_sha256: 4e3852290b5737eb9bcd6aed2dfad7dee51c86850555243aa7a6ebd199e00727
source_kind: talk
tags: ["kg/source", "source/talk", "topic/software-factories", "topic/evaluation", "topic/orchestration"]
source_url: "https://www.youtube.com/watch?v=nKjPBAw_N_0"
published: "2026-11-09"
---
# How to Build a Software Factory That Improves Itself

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Raw note]] · [[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Structured note]]

[Published source](https://www.youtube.com/watch?v=nKjPBAw_N_0)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/zach-lloyd|Zach Lloyd]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · recommendation · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r13|r13]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-ffba8f8b5d8b
- [[AI Engineer - Knowledge Graph/Graph/Entities/warp-factories|Warp Factories]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-as-code|Factory as code]] · reported · [[#Evidence r02|r02]] [[#Evidence r06|r06]] [[#Evidence s01|s01]] [[#Evidence s03|s03]] ^a-92f2e20d5449
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-as-code|Factory as code]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-config-repository|Factory configuration repository]] · recommendation · benefit = Review, audit, evaluate and revise agent infrastructure via pull requests. · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-af329f1ec6ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-config-repository|Factory configuration repository]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · description · other contents = Prompts, model settings, secret references, MCP servers, orchestration, benchmarks, automations and webhooks. · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-6e7dbca4c471
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/local-tool-configuration-drift|Local tool configuration drift]] · recommendation · reason = Manual prompting and configuration differences can bottleneck throughput, governability and cost visibility. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-44ab8db5e695
- [[AI Engineer - Knowledge Graph/Graph/Entities/warp-factories|Warp Factories]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · description · purpose = Limit credentials and access per run, preserve auditability and central controls. · [[#Evidence r04|r04]] [[#Evidence s05|s05]] ^a-5f4531a5cae0
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-as-code|Factory as code]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/enterprise-ai-optionality|Enterprise AI optionality]] · recommendation · scope = Own data and keep models, compute, inference and harness options open. · [[#Evidence r05|r05]] [[#Evidence s05|s05]] ^a-bab5e6b35098
- [[AI Engineer - Knowledge Graph/Graph/Entities/warp-factories|Warp Factories]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] · reported · entry points = Slack, issue trackers and GitHub comments; centralized traces and artifacts. · [[#Evidence r07|r07]] ^a-deaf23eeabe5
- [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/spec-adherence-check|Specification adherence check]] · recommendation · outcome = Verification evidence helps reviewers manage PR volume. · [[#Evidence r08|r08]] [[#Evidence s08|s08]] ^a-634eb20bb2d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-recording|Verification recording]] · recommendation · evidence = Computer-use verification from a user perspective. · [[#Evidence r08|r08]] [[#Evidence s08|s08]] ^a-9afef256db8b
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-online-scoring|Factory online scoring]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · recommendation · signals = Task-specific failure modes alongside DORA and spend metrics. · [[#Evidence r09|r09]] [[#Evidence s04|s04]] ^a-2396edd16e42
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-online-scoring|Factory online scoring]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] · illustration · example = Detect redundant tests. · [[#Evidence r09|r09]] ^a-6c3d967bafa3
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-trace-ingest|Capture production traces]] · recommendation · [[#Evidence r09|r09]] [[#Evidence s02|s02]] [[#Evidence s04|s04]] ^a-49f1fe051acf
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-score-traces|Score production attempts]] · recommendation · [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence s04|s04]] ^a-a1fdc0852ccb
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-propose-fix|Propose factory definition changes]] · recommendation · [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-f27d8cc5dae4
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-check-fix|Replay representative tasks]] · recommendation · [[#Evidence r10|r10]] [[#Evidence s10|s10]] ^a-3bc1ad4b9c13
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-trace-ingest|Capture production traces]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · description · [[#Evidence r09|r09]] ^a-5b979ce01957
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-trace-ingest|Capture production traces]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-score-traces|Score production attempts]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-40ce448bd782
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-score-traces|Score production attempts]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-online-scoring|Factory online scoring]] · description · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-ead038c40e79
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-score-traces|Score production attempts]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-propose-fix|Propose factory definition changes]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-6480d00b6038
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-propose-fix|Propose factory definition changes]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · illustration · example = Require reading matching repository skills before implementation. · [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-fe064d796036
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-check-fix|Replay representative tasks]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/task-replay-evaluation|Task replay evaluation]] · recommendation · [[#Evidence r10|r10]] [[#Evidence s04|s04]] [[#Evidence s10|s10]] ^a-e902c2e10306
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-propose-fix|Propose factory definition changes]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-check-fix|Replay representative tasks]] · inferred · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · reasoning = Reviewable proposed changes are compared on representative tasks; the source presents both practices. · [[#Evidence r06|r06]] [[#Evidence r10|r10]] [[#Evidence s10|s10]] ^a-a90a7af3a53f
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-replay-evaluation|Task replay evaluation]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/per-task-cost|Cost per task]] · recommendation · others = Task quality and speed; use trade-off curves for model routing and budgets. · [[#Evidence r10|r10]] [[#Evidence s04|s04]] ^a-4bb481370644
- [[AI Engineer - Knowledge Graph/Graph/Entities/product-engineer-role|Product engineer role]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · description · [[#Evidence r11|r11]] [[#Evidence s06|s06]] ^a-1efc3b43c946
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-engineer-role|Factory engineer role]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · description · [[#Evidence r11|r11]] [[#Evidence s06|s06]] ^a-ae9acb3cf6ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-as-code|Factory as code]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/per-task-cost|Cost per task]] · recommendation · scope = Vendor heuristics only; infrastructure investment often too high solo and suggested around ten engineers, depending on cost and complexity. · [[#Evidence r11|r11]] [[#Evidence s09|s09]] [[#Evidence s10|s10]] [[#Evidence s11|s11]] ^a-1e10ece7e23f

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-ffba8f8b5d8b|a-ffba8f8b5d8b]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-ffba8f8b5d8b|a-ffba8f8b5d8b]] [[#^a-92f2e20d5449|a-92f2e20d5449]]
- r03 · Raw 13–13 · 1. Why Move From Local Prompting to Cloud Software Factories? · [[#Evidence r03|evidence]] for [[#^a-44ab8db5e695|a-44ab8db5e695]]
- r04 · Raw 15–15 · 1. Why Move From Local Prompting to Cloud Software Factories? · [[#Evidence r04|evidence]] for [[#^a-44ab8db5e695|a-44ab8db5e695]] [[#^a-5f4531a5cae0|a-5f4531a5cae0]]
- r05 · Raw 17–17 · 1. Why Move From Local Prompting to Cloud Software Factories? · [[#Evidence r05|evidence]] for [[#^a-bab5e6b35098|a-bab5e6b35098]]
- r06 · Raw 22–22 · 2. Factory-as-Code, Entry Points & Verification · [[#Evidence r06|evidence]] for [[#^a-92f2e20d5449|a-92f2e20d5449]] [[#^a-af329f1ec6ec|a-af329f1ec6ec]] [[#^a-6e7dbca4c471|a-6e7dbca4c471]] [[#^a-a90a7af3a53f|a-a90a7af3a53f]]
- r07 · Raw 24–24 · 2. Factory-as-Code, Entry Points & Verification · [[#Evidence r07|evidence]] for [[#^a-deaf23eeabe5|a-deaf23eeabe5]]
- r08 · Raw 26–26 · 2. Factory-as-Code, Entry Points & Verification · [[#Evidence r08|evidence]] for [[#^a-634eb20bb2d6|a-634eb20bb2d6]] [[#^a-9afef256db8b|a-9afef256db8b]]
- r09 · Raw 31–31 · 3. Measurement, Self-Improvement Loops & Developer Roles · [[#Evidence r09|evidence]] for [[#^a-2396edd16e42|a-2396edd16e42]] [[#^a-6c3d967bafa3|a-6c3d967bafa3]] [[#^a-49f1fe051acf|a-49f1fe051acf]] [[#^a-a1fdc0852ccb|a-a1fdc0852ccb]] [[#^a-5b979ce01957|a-5b979ce01957]] [[#^a-40ce448bd782|a-40ce448bd782]] [[#^a-ead038c40e79|a-ead038c40e79]] [[#^a-6480d00b6038|a-6480d00b6038]]
- r10 · Raw 33–33 · 3. Measurement, Self-Improvement Loops & Developer Roles · [[#Evidence r10|evidence]] for [[#^a-a1fdc0852ccb|a-a1fdc0852ccb]] [[#^a-f27d8cc5dae4|a-f27d8cc5dae4]] [[#^a-3bc1ad4b9c13|a-3bc1ad4b9c13]] [[#^a-40ce448bd782|a-40ce448bd782]] [[#^a-ead038c40e79|a-ead038c40e79]] [[#^a-6480d00b6038|a-6480d00b6038]] [[#^a-fe064d796036|a-fe064d796036]] [[#^a-e902c2e10306|a-e902c2e10306]] [[#^a-a90a7af3a53f|a-a90a7af3a53f]] [[#^a-4bb481370644|a-4bb481370644]]
- r11 · Raw 35–35 · 3. Measurement, Self-Improvement Loops & Developer Roles · [[#Evidence r11|evidence]] for [[#^a-1efc3b43c946|a-1efc3b43c946]] [[#^a-ae9acb3cf6ec|a-ae9acb3cf6ec]] [[#^a-1e10ece7e23f|a-1e10ece7e23f]]
- r12 · Raw 38–38 · 3. Measurement, Self-Improvement Loops & Developer Roles · metadata · Source link.
- r13 · Raw 42–42 · 3. Measurement, Self-Improvement Loops & Developer Roles · [[#Evidence r13|evidence]] for [[#^a-ffba8f8b5d8b|a-ffba8f8b5d8b]]
- s01 · Structured 19–19 · Overview · [[#Evidence s01|evidence]] for [[#^a-ffba8f8b5d8b|a-ffba8f8b5d8b]] [[#^a-92f2e20d5449|a-92f2e20d5449]]
- s02 · Structured 23–23 · Central claim · [[#Evidence s02|evidence]] for [[#^a-ffba8f8b5d8b|a-ffba8f8b5d8b]] [[#^a-49f1fe051acf|a-49f1fe051acf]]
- s03 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-92f2e20d5449|a-92f2e20d5449]] [[#^a-af329f1ec6ec|a-af329f1ec6ec]] [[#^a-6e7dbca4c471|a-6e7dbca4c471]]
- s04 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-2396edd16e42|a-2396edd16e42]] [[#^a-49f1fe051acf|a-49f1fe051acf]] [[#^a-a1fdc0852ccb|a-a1fdc0852ccb]] [[#^a-e902c2e10306|a-e902c2e10306]] [[#^a-4bb481370644|a-4bb481370644]]
- s05 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-5f4531a5cae0|a-5f4531a5cae0]] [[#^a-bab5e6b35098|a-bab5e6b35098]]
- s06 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-1efc3b43c946|a-1efc3b43c946]] [[#^a-ae9acb3cf6ec|a-ae9acb3cf6ec]]
- s07 · Structured 34–34 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-f27d8cc5dae4|a-f27d8cc5dae4]] [[#^a-fe064d796036|a-fe064d796036]]
- s08 · Structured 35–35 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-634eb20bb2d6|a-634eb20bb2d6]] [[#^a-9afef256db8b|a-9afef256db8b]]
- s09 · Structured 36–36 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-1e10ece7e23f|a-1e10ece7e23f]]
- s10 · Structured 40–40 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-3bc1ad4b9c13|a-3bc1ad4b9c13]] [[#^a-e902c2e10306|a-e902c2e10306]] [[#^a-a90a7af3a53f|a-a90a7af3a53f]] [[#^a-1e10ece7e23f|a-1e10ece7e23f]]
- s11 · Structured 44–44 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-1e10ece7e23f|a-1e10ece7e23f]]
- s12 · Structured 48–48 · Knowledge graph · navigation · Existing topical navigation.
- s13 · Structured 49–49 · Knowledge graph · navigation · Existing topical navigation.

### Evidence r01

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp** (`[http://www.youtube.com/watch?v=nKjPBAw_N_0](http://www.youtube.com/watch?v=nKjPBAw_N_0)`), published on **2026-11-09** by **AI Engineer** (22m 01s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

### Evidence r02

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · High-Level Overview · lines 7–7

> **Zach Lloyd** (founder and CEO of **Warp**, formerly principal engineer leading Google Docs engineering) explains how organizations move beyond ad-hoc, interactive laptop prompting toward **cloud-based, governed software factories** treated as **infrastructure** rather than just standalone tools or "AI teammates" [​[00:28](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=28)], [​[01:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=84)], [​[02:58](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=178)], [​[04:06](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=246)]. Using **Warp Factories** examples, he walks through defining workflows/agents in code, capturing traces and online evaluations ("scores"), running custom benchmarks on real tasks, and closing the loop so agents can propose improvements to the factory itself [​[04:25](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=265)], [​[06:27](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=387)], [​[12:14](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=734)], [​[13:23](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=803)].

### Evidence r03

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 1. Why Move From Local Prompting to Cloud Software Factories? · lines 13–13

> - **Limits of interactive local agents:** Many teams rely on engineers interactively prompting coding agents (such as Claude Code or Codex) on their laptops—which bottlenecks throughput on human-in-the-loop prompting, makes costs harder to control, and creates governance/audit gaps when everyone configures different MCPs, skills, and tools locally [​[01:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=84)], [​[02:08](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=128)], [​[02:41](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=161)].

### Evidence r04

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 1. Why Move From Local Prompting to Cloud Software Factories? · lines 15–15

> - **Security & sandboxing:** A compromised or misbehaving local agent can access everything under the signed-in user's local permissions; moving agents into **sandboxes in the cloud** improves security, auditability, and centralized control [​[02:28](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=148)], [​[02:58](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=178)].

### Evidence r05

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 1. Why Move From Local Prompting to Cloud Software Factories? · lines 17–17

> - **AI sovereignty & optionality:** Enterprises increasingly care about owning input/output data, running on their own compute/inference infrastructure, and keeping workflows **open** to different models (open-weight or frontier) and harnesses as the landscape shifts [​[04:25](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=265)], [​[05:21](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=321)], [​[05:48](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=348)].

### Evidence r06

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 2. Factory-as-Code, Entry Points & Verification · lines 22–22

> - **Defining the factory in version-controlled code:** Orchestrator logic, agent definitions (prompts, models, secrets, MCPs), skills, automations, webhooks, and benchmarks should live in a version-controlled repository so changes can be tested, audited, and even updated by agents via PRs [​[04:25](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=265)], [​[10:53](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=653)], [​[11:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=664)], [​[11:27](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=687)], [​[14:09](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=849)].

### Evidence r07

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 2. Factory-as-Code, Entry Points & Verification · lines 24–24

> - **Meeting engineers in existing tools:** Product engineers kick off work through familiar surfaces—such as **Slack**, task trackers (**Linear** or **Jira**), or **GitHub PR comments**—while all runs, artifacts, and traces flow into a centralized system [​[09:49](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=589)], [​[10:13](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=613)].

### Evidence r08

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 2. Factory-as-Code, Entry Points & Verification · lines 26–26

> - **Spec adherence & computer-use verification:** To prevent PR piles from overwhelming reviewers, Lloyd recommends **spec-driven development** (verifying adherence to a spec) and **computer-use verification** where agents generate concrete evidence that a change works from a user perspective [​[18:15](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1095)], [​[18:26](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1106)], [​[18:32](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1112)].

### Evidence r09

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 3. Measurement, Self-Improvement Loops & Developer Roles · lines 31–31

> - **Online evals ("scores") over generic benchmarks:** Public benchmarks don't reflect your specific codebase or workflows. Recording agent traces enables automated scoring (e.g., LLM-as-a-judge scorers detecting failure modes like writing redundant tests) alongside team/DORA/spend metrics [​[06:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=364)], [​[06:27](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=387)], [​[08:39](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=519)], [​[12:14](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=734)], [​[12:48](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=768)].

### Evidence r10

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 3. Measurement, Self-Improvement Loops & Developer Roles · lines 33–33

> - **Closing the self-improvement loop & task-replay benchmarks:** Aggregating recurring failure patterns lets agents propose PRs to improve the factory definition (such as enforcing reading matching repo skills before implementation), while replaying curated past tasks across models produces cost-vs.-quality curves (e.g., comparing speed/cost vs. accuracy across models on your own tasks) to guide model routing and budget planning [​[13:23](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=803)], [​[13:56](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=836)], [​[16:09](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=969)], [​[16:32](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=992)], [​[19:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1144)].

### Evidence r11

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 3. Measurement, Self-Improvement Loops & Developer Roles · lines 35–35

> - **Product engineers vs. factory engineers:** Engineering splits into **product engineering** (shipping features/fixes through the factory) and **factory engineering** (refining skills, context, model mix, scorers, and harnesses)—with Lloyd noting that heavy factory infrastructure is often overkill for a solo developer on a basic subscription, but becomes high-leverage once a team reaches roughly 10+ engineers [​[07:05](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=425)], [​[07:22](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=442)], [​[21:42](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1302)].

### Evidence r13

[[AI Engineer - Raw/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · 3. Measurement, Self-Improvement Loops & Developer Roles · lines 42–42

> This video directly covers Zach Lloyd's infrastructure approach to software factories, including sandboxed cloud execution, factory-as-code definitions, trace-driven scoring and benchmarking, and self-improving agent loops.

### Evidence s01

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Overview · lines 19–19

> Warp presents a cloud-based software factory as governed infrastructure, with version-controlled workflows, traces, evaluations, and feedback that improves the factory itself.

### Evidence s02

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Central claim · lines 23–23

> Treat the factory as code and measure it on real work so recurring failures can inform changes to agents, models, and workflows.

### Evidence s03

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Key concepts and mechanisms · lines 27–27

> - Define agents, orchestration, integrations, automations, and benchmarks in version-controlled code.

### Evidence s04

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Key concepts and mechanisms · lines 28–28

> - Capture traces and score production runs; replay curated tasks to compare model cost and quality.

### Evidence s05

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Key concepts and mechanisms · lines 29–29

> - Use sandboxed environments and centralized governance; preserve model and infrastructure optionality.

### Evidence s06

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Key concepts and mechanisms · lines 30–30

> - Separate product engineering from factory engineering as scale warrants.

### Evidence s07

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Evidence and examples · lines 34–34

> - Agents can propose factory changes in PRs based on recurring failure patterns.

### Evidence s08

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Evidence and examples · lines 35–35

> - Spec adherence and computer-use evidence help reviewers assess real behavior.

### Evidence s09

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Evidence and examples · lines 36–36

> - Lloyd suggests substantial factory infrastructure becomes more useful at team scale, while often being excessive for a solo developer.

### Evidence s10

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Practical implications · lines 40–40

> Start with representative tasks, observable outcomes, and a reviewable improvement loop. Evaluate gains against operating cost and organizational complexity.

### Evidence s11

[[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Source note]] · Limitations and open questions · lines 44–44

> The source presents a vendor's architecture and an approximate team-size heuristic; outcomes and suitable infrastructure depend on the organization.

<!-- kg-data
{
  "id": "lloyd-warp-software-factory-2026",
  "raw": "How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp.md",
  "title": "How to Build a Software Factory That Improves Itself",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=nKjPBAw_N_0",
  "published": "2026-11-09",
  "entities": {
    "zach-lloyd": [
      "Zach Lloyd",
      "person",
      "Warp founder presenting governed software factories and trace-driven iterations."
    ],
    "warp-factories": [
      "Warp Factories",
      "implementation",
      "Warp's cloud-based implementation of versioned agent workflows discussed by Lloyd."
    ],
    "factory-as-code": [
      "Factory as code",
      "method",
      "Manage agent definitions, workflow orchestration, integrations and evaluations in version-controlled code."
    ],
    "factory-config-repository": [
      "Factory configuration repository",
      "artifact",
      "Versioned source of agent definitions, references to credentials, hooks, tools, integrations and benchmark definitions."
    ],
    "factory-online-scoring": [
      "Factory online scoring",
      "process",
      "Capture and evaluate real agent runs as operational evidence."
    ],
    "task-replay-evaluation": [
      "Task replay evaluation",
      "experiment",
      "Rerun curated real tasks with alternative models, tools or workflows to compare outcomes and cost."
    ],
    "factory-trace-ingest": [
      "Capture production traces",
      "step",
      "Record agent trajectories and outcome metrics from real work."
    ],
    "factory-score-traces": [
      "Score production attempts",
      "step",
      "Evaluate traced attempts and aggregate recurring failures."
    ],
    "factory-propose-fix": [
      "Propose factory definition changes",
      "step",
      "Submit a reviewable change targeting recurring failure or cost evidence."
    ],
    "factory-check-fix": [
      "Replay representative tasks",
      "step",
      "Compare revised factory behavior, quality and cost against representative cases."
    ],
    "spec-adherence-check": [
      "Specification adherence check",
      "activity",
      "Verify a change against defined intended behavior."
    ],
    "product-engineer-role": [
      "Product engineer role",
      "role",
      "Engineer focused on product changes and features delivered through the workflow."
    ],
    "factory-engineer-role": [
      "Factory engineer role",
      "role",
      "Engineer responsible for improving the agent infrastructure, context, scorers and model mix."
    ],
    "enterprise-ai-optionality": [
      "Enterprise AI optionality",
      "concept",
      "Control input and output data and retain choice of model, provider or infrastructure."
    ],
    "local-tool-configuration-drift": [
      "Local tool configuration drift",
      "problem",
      "Agents operate with different local tools, settings, audit coverage and data access."
    ]
  },
  "claims": [
    [
      "zach-lloyd",
      "proposes",
      "agentic-software-factory",
      "recommendation",
      [
        "r01",
        "r02",
        "r13",
        "s01",
        "s02"
      ]
    ],
    [
      "warp-factories",
      "implements",
      "factory-as-code",
      "reported",
      [
        "r02",
        "r06",
        "s01",
        "s03"
      ]
    ],
    [
      "factory-as-code",
      "uses",
      "factory-config-repository",
      "recommendation",
      [
        "r06",
        "s03"
      ],
      {
        "benefit": "Review, audit, evaluate and revise agent infrastructure via pull requests."
      }
    ],
    [
      "factory-config-repository",
      "contains",
      "agent-skill",
      "description",
      [
        "r06",
        "s03"
      ],
      {
        "other_contents": "Prompts, model settings, secret references, MCP servers, orchestration, benchmarks, automations and webhooks."
      }
    ],
    [
      "agentic-software-factory",
      "addresses",
      "local-tool-configuration-drift",
      "recommendation",
      [
        "r03",
        "r04"
      ],
      {
        "reason": "Manual prompting and configuration differences can bottleneck throughput, governability and cost visibility."
      }
    ],
    [
      "warp-factories",
      "runs_in",
      "sandbox",
      "description",
      [
        "r04",
        "s05"
      ],
      {
        "purpose": "Limit credentials and access per run, preserve auditability and central controls."
      }
    ],
    [
      "factory-as-code",
      "supports",
      "enterprise-ai-optionality",
      "recommendation",
      [
        "r05",
        "s05"
      ],
      {
        "scope": "Own data and keep models, compute, inference and harness options open."
      }
    ],
    [
      "warp-factories",
      "supports",
      "agent-handoff",
      "reported",
      [
        "r07"
      ],
      {
        "entry_points": "Slack, issue trackers and GitHub comments; centralized traces and artifacts."
      }
    ],
    [
      "human-code-review",
      "uses",
      "spec-adherence-check",
      "recommendation",
      [
        "r08",
        "s08"
      ],
      {
        "outcome": "Verification evidence helps reviewers manage PR volume."
      }
    ],
    [
      "human-code-review",
      "uses",
      "verification-recording",
      "recommendation",
      [
        "r08",
        "s08"
      ],
      {
        "evidence": "Computer-use verification from a user perspective."
      }
    ],
    [
      "factory-online-scoring",
      "consumes",
      "execution-trace",
      "recommendation",
      [
        "r09",
        "s04"
      ],
      {
        "signals": "Task-specific failure modes alongside DORA and spend metrics."
      }
    ],
    [
      "factory-online-scoring",
      "uses",
      "llm-judge",
      "illustration",
      [
        "r09"
      ],
      {
        "example": "Detect redundant tests."
      }
    ],
    [
      "factory-improvement-loop",
      "has_step",
      "factory-trace-ingest",
      "recommendation",
      [
        "r09",
        "s02",
        "s04"
      ]
    ],
    [
      "factory-improvement-loop",
      "has_step",
      "factory-score-traces",
      "recommendation",
      [
        "r09",
        "r10",
        "s04"
      ]
    ],
    [
      "factory-improvement-loop",
      "has_step",
      "factory-propose-fix",
      "recommendation",
      [
        "r10",
        "s07"
      ]
    ],
    [
      "factory-improvement-loop",
      "has_step",
      "factory-check-fix",
      "recommendation",
      [
        "r10",
        "s10"
      ]
    ],
    [
      "factory-trace-ingest",
      "produces",
      "execution-trace",
      "description",
      [
        "r09"
      ]
    ],
    [
      "factory-trace-ingest",
      "precedes",
      "factory-score-traces",
      "description",
      [
        "r09",
        "r10"
      ],
      {
        "workflow": "factory-improvement-loop"
      }
    ],
    [
      "factory-score-traces",
      "invokes",
      "factory-online-scoring",
      "description",
      [
        "r09",
        "r10"
      ]
    ],
    [
      "factory-score-traces",
      "precedes",
      "factory-propose-fix",
      "description",
      [
        "r09",
        "r10"
      ],
      {
        "workflow": "factory-improvement-loop"
      }
    ],
    [
      "factory-propose-fix",
      "produces",
      "github-pull-request",
      "illustration",
      [
        "r10",
        "s07"
      ],
      {
        "example": "Require reading matching repository skills before implementation."
      }
    ],
    [
      "factory-check-fix",
      "invokes",
      "task-replay-evaluation",
      "recommendation",
      [
        "r10",
        "s04",
        "s10"
      ]
    ],
    [
      "factory-propose-fix",
      "precedes",
      "factory-check-fix",
      "inferred",
      [
        "r06",
        "r10",
        "s10"
      ],
      {
        "workflow": "factory-improvement-loop",
        "reasoning": "Reviewable proposed changes are compared on representative tasks; the source presents both practices."
      }
    ],
    [
      "task-replay-evaluation",
      "has_metric",
      "per-task-cost",
      "recommendation",
      [
        "r10",
        "s04"
      ],
      {
        "others": "Task quality and speed; use trade-off curves for model routing and budgets."
      }
    ],
    [
      "product-engineer-role",
      "uses",
      "agentic-software-factory",
      "description",
      [
        "r11",
        "s06"
      ]
    ],
    [
      "factory-engineer-role",
      "performs",
      "factory-improvement-loop",
      "description",
      [
        "r11",
        "s06"
      ]
    ],
    [
      "factory-as-code",
      "has_constraint",
      "per-task-cost",
      "recommendation",
      [
        "r11",
        "s09",
        "s10",
        "s11"
      ],
      {
        "scope": "Vendor heuristics only; infrastructure investment often too high solo and suggested around ten engineers, depending on cost and complexity."
      }
    ]
  ],
  "dispositions": {
    "r12": [
      "metadata",
      "Source link."
    ],
    "s12": [
      "navigation",
      "Existing topical navigation."
    ],
    "s13": [
      "navigation",
      "Existing topical navigation."
    ]
  },
  "raw_sha256": "46be15d1a8cb3c757e9928b7020ad6ecd732b040053555b5196d6faf4d3daabc",
  "summary_sha256": "4e3852290b5737eb9bcd6aed2dfad7dee51c86850555243aa7a6ebd199e00727"
}
-->
