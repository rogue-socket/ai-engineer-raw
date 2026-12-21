---
type: kg-source
kg_id: hallie-claude-code-practices-2026
document_key: "youtube:vlfCjWuv4es"
raw_sha256: 1221e23494b0506a0519cad9633183bb9812226e1d76e614c91819bab0fb09ad
summary_sha256: 853751a7e4b44ed851862f5d294fa46f2348a6837efed2f76b3f5c5066fb3407
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-harnesses", "topic/agent-safety", "topic/orchestration"]
source_url: "https://www.youtube.com/watch?v=vlfCjWuv4es"
published: "2026-11-12"
---
# Rethinking Claude Code Best Practices

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Raw note]] · [[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Structured note]]

[Published source](https://www.youtube.com/watch?v=vlfCjWuv4es)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/lydia-hallie|Lydia Hallie]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] · reported · scope = Describes Anthropic shifting from steering short runs to overseeing concurrent long sessions. · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r17|r17]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-1b4941148f3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/lydia-hallie|Lydia Hallie]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/opus-5-5|Claude Opus 5.5]] · reported · role = Daily coding model at time of talk. · [[#Evidence r02|r02]] ^a-0b1d9696fca2
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-5-2|Claude Fable 5.2]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] · reported · role = Planning or verification, per the speaker. · [[#Evidence r02|r02]] [[#Evidence r15|r15]] [[#Evidence s06|s06]] ^a-1f1c637da260
- [[AI Engineer - Knowledge Graph/Graph/Entities/lydia-hallie|Lydia Hallie]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/reversibility-based-delegation|Reversibility-based delegation]] · recommendation · [[#Evidence r04|r04]] [[#Evidence s03|s03]] ^a-f99dfd5ff5a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/reversibility-based-delegation|Reversibility-based delegation]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/reversible-agent-action|Reversible agent action]] · recommendation · exception = Destructive or sensitive actions need explicit rules. · [[#Evidence r04|r04]] [[#Evidence s03|s03]] ^a-b46a24c54590
- [[AI Engineer - Knowledge Graph/Graph/Entities/lydia-hallie|Lydia Hallie]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloud-session-adoption|Cloud session adoption trial]] · recommendation · [[#Evidence r05|r05]] [[#Evidence s10|s10]] ^a-2e5ec00e4a17
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloud-session-adoption|Cloud session adoption trial]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/continuous-integration|Continuous integration]] · recommendation · criterion = Choose a larger reversible task; configure setup, network and secrets; use run friction to decide what needs hardening. · [[#Evidence r05|r05]] [[#Evidence s10|s10]] ^a-1518c28965c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloud-session-adoption|Cloud session adoption trial]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-cloud-session|Claude cloud session]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r09|r09]] [[#Evidence s10|s10]] ^a-d89ba1690095
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode|Claude Code auto mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/action-risk-classifier|Action risk classifier]] · description · scope = Nontrivial actions beyond basic edits and reads; tune trusted contexts through settings at talk date. · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-63e386592b1c
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-permission-pipeline|Claude permission decision pipeline]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-deny-check|Apply deny rules]] · description · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-cb1131e2d91e
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-permission-pipeline|Claude permission decision pipeline]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-classify-action|Classify remaining action]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-36b64e21ac01
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-deny-check|Apply deny rules]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/hard-deny-rule|Hard deny rule]] · description · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-75f9c2db3dc4
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-deny-check|Apply deny rules]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-classify-action|Classify remaining action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/claude-permission-pipeline|Claude permission decision pipeline]] · condition = No deny rule blocked the action. · [[#Evidence r07|r07]] ^a-fefbdea09817
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-classify-action|Classify remaining action]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/action-risk-classifier|Action risk classifier]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-9901b9ff1473
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-local-command-sandbox|Claude local command sandbox]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · description · scope = Enforce local command process, file and network boundaries; some hooks, agent operations and MCP servers are outside that boundary. · [[#Evidence r08|r08]] [[#Evidence s04|s04]] [[#Evidence s11|s11]] ^a-7831d95f2c07
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-cloud-session|Claude cloud session]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · description · condition = Fresh remote checkout; restricted network, injected secrets, separate from local keys; survives closing laptop. · [[#Evidence r09|r09]] [[#Evidence s09|s09]] ^a-eabe2951a2ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-cloud-session|Claude cloud session]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/hard-deny-rule|Hard deny rule]] · recommendation · condition = Commits and connector messages can affect external systems even from a disposable VM. · [[#Evidence r09|r09]] [[#Evidence s11|s11]] ^a-eae895fb5a68
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-prompt-audit|Claude prompt audit]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-md|CLAUDE.md]] · recommendation · purpose = Keep hard-to-infer local dependencies and behavior; audit outdated skills and unnecessary urgency. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] ^a-04bfdec42228
- [[AI Engineer - Knowledge Graph/Graph/Entities/verification-hook|Verification hook]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-hook|Execution hook]] · definition · [[#Evidence r12|r12]] [[#Evidence s05|s05]] ^a-0f27c7706500
- [[AI Engineer - Knowledge Graph/Graph/Entities/verification-hook|Verification hook]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/integration-check|Integration check]] · recommendation · timing = Lint on file edits, relevant tests at completion, full suite at session end. · retry signal = Exit code 2 reported for triggering correction. · [[#Evidence r12|r12]] [[#Evidence s05|s05]] ^a-58eb33e04839
- [[AI Engineer - Knowledge Graph/Graph/Entities/ci-autofix|CI autofix]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/continuous-integration|Continuous integration]] · description · condition = Failing uniform PR checks; optional auto-merge on low-risk changes. · [[#Evidence r13|r13]] ^a-2a2bd83c9c4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/read-only-review|Read-only review]] · description · steps = Fresh-context verification followed by secondary findings validation. · [[#Evidence r13|r13]] ^a-5b5216cfdaa4
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] · description · condition = One or two reviewers in higher-risk changes according to speaker; automated-only for simple copy/docs. · [[#Evidence r13|r13]] ^a-504b031ccaf7
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code-projects|Claude Code Projects]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] · reported · status at talk = Beta · roles = Decompose, spawn workers, track results, compact and clear context. · [[#Evidence r14|r14]] [[#Evidence s06|s06]] ^a-55c079c4e9e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/coordinator-agent|Coordinator agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fable-5-2|Claude Fable 5.2]] · recommendation · scope = Fable family planning/judging example. · [[#Evidence r15|r15]] [[#Evidence s06|s06]] ^a-8c9432393e76
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/opus-5-5|Claude Opus 5.5]] · recommendation · scope = Example execution worker role in Claude Projects. · [[#Evidence r15|r15]] [[#Evidence s06|s06]] ^a-77748745009b
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-change-volume|Anthropic change volume comparison]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/lydia-hallie|Lydia Hallie]] · reported · [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-ee5ba61631a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode-study|Claude auto-mode reviewer comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode|Claude Code auto mode]] · reported · scope = Classifier usefulness and residual failures do not establish deterministic guarantees. · [[#Evidence r07|r07]] [[#Evidence s08|s08]] ^a-7d3e086aca44
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-change-volume|Anthropic change volume comparison]] **has value** 2500 changes/day · reported · period = May 2026 · approximate = True · [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-56acbd9cd72a
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-change-volume|Anthropic change volume comparison]] **has value** 30000 changes/day · reported · period = September 2026 · bound = More than · [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-d11db17002b2
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode-study|Claude auto-mode reviewer comparison]] **has value** 14 % blocked · reported · condition = Human reviewers · approximate = True · [[#Evidence r07|r07]] [[#Evidence s08|s08]] ^a-74fb32d05f1e
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode-study|Claude auto-mode reviewer comparison]] **has value** 89 % blocked · reported · condition = Auto-mode classifier · approximate = True · [[#Evidence r07|r07]] [[#Evidence s08|s08]] ^a-eaa880728bf5
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-prompt-audit|Claude prompt audit]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-instruction-audit|Agent instruction audit]] · description · [[#Evidence r10|r10]] [[#Evidence r11|r11]] ^a-c21d3e4904d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/lydia-hallie|Lydia Hallie]] **affiliated with** [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic|Anthropic]] · reported · [[#Evidence r02|r02]] ^a-fad92a8a41ba

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-1b4941148f3c|a-1b4941148f3c]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-1b4941148f3c|a-1b4941148f3c]] [[#^a-0b1d9696fca2|a-0b1d9696fca2]] [[#^a-1f1c637da260|a-1f1c637da260]] [[#^a-ee5ba61631a6|a-ee5ba61631a6]] [[#^a-56acbd9cd72a|a-56acbd9cd72a]] [[#^a-d11db17002b2|a-d11db17002b2]] [[#^a-fad92a8a41ba|a-fad92a8a41ba]]
- r03 · Raw 13–13 · 1. Claude Code & How to Use AI for Coding · [[#Evidence r03|evidence]] for [[#^a-1b4941148f3c|a-1b4941148f3c]]
- r04 · Raw 15–15 · 1. Claude Code & How to Use AI for Coding · [[#Evidence r04|evidence]] for [[#^a-f99dfd5ff5a4|a-f99dfd5ff5a4]] [[#^a-b46a24c54590|a-b46a24c54590]]
- r05 · Raw 17–17 · 1. Claude Code & How to Use AI for Coding · [[#Evidence r05|evidence]] for [[#^a-2e5ec00e4a17|a-2e5ec00e4a17]] [[#^a-1518c28965c3|a-1518c28965c3]] [[#^a-d89ba1690095|a-d89ba1690095]]
- r06 · Raw 22–22 · 2. Engineering Setups, Sandboxes & Cloud Sessions · [[#Evidence r06|evidence]] for [[#^a-63e386592b1c|a-63e386592b1c]] [[#^a-36b64e21ac01|a-36b64e21ac01]] [[#^a-9901b9ff1473|a-9901b9ff1473]]
- r07 · Raw 24–24 · 2. Engineering Setups, Sandboxes & Cloud Sessions · [[#Evidence r07|evidence]] for [[#^a-cb1131e2d91e|a-cb1131e2d91e]] [[#^a-36b64e21ac01|a-36b64e21ac01]] [[#^a-75f9c2db3dc4|a-75f9c2db3dc4]] [[#^a-fefbdea09817|a-fefbdea09817]] [[#^a-9901b9ff1473|a-9901b9ff1473]] [[#^a-7d3e086aca44|a-7d3e086aca44]] [[#^a-74fb32d05f1e|a-74fb32d05f1e]] [[#^a-eaa880728bf5|a-eaa880728bf5]]
- r08 · Raw 26–26 · 2. Engineering Setups, Sandboxes & Cloud Sessions · [[#Evidence r08|evidence]] for [[#^a-7831d95f2c07|a-7831d95f2c07]]
- r09 · Raw 28–28 · 2. Engineering Setups, Sandboxes & Cloud Sessions · [[#Evidence r09|evidence]] for [[#^a-d89ba1690095|a-d89ba1690095]] [[#^a-eabe2951a2ea|a-eabe2951a2ea]] [[#^a-eae895fb5a68|a-eae895fb5a68]]
- r10 · Raw 33–33 · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · [[#Evidence r10|evidence]] for [[#^a-04bfdec42228|a-04bfdec42228]] [[#^a-c21d3e4904d1|a-c21d3e4904d1]]
- r11 · Raw 35–35 · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · [[#Evidence r11|evidence]] for [[#^a-04bfdec42228|a-04bfdec42228]] [[#^a-c21d3e4904d1|a-c21d3e4904d1]]
- r12 · Raw 37–37 · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · [[#Evidence r12|evidence]] for [[#^a-0f27c7706500|a-0f27c7706500]] [[#^a-58eb33e04839|a-58eb33e04839]]
- r13 · Raw 39–39 · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · [[#Evidence r13|evidence]] for [[#^a-2a2bd83c9c4f|a-2a2bd83c9c4f]] [[#^a-5b5216cfdaa4|a-5b5216cfdaa4]] [[#^a-504b031ccaf7|a-504b031ccaf7]]
- r14 · Raw 44–44 · 4. Multi-Session Orchestration (`Claude Code Projects`) · [[#Evidence r14|evidence]] for [[#^a-55c079c4e9e6|a-55c079c4e9e6]]
- r15 · Raw 46–46 · 4. Multi-Session Orchestration (`Claude Code Projects`) · [[#Evidence r15|evidence]] for [[#^a-1f1c637da260|a-1f1c637da260]] [[#^a-8c9432393e76|a-8c9432393e76]] [[#^a-77748745009b|a-77748745009b]]
- r16 · Raw 49–49 · 4. Multi-Session Orchestration (`Claude Code Projects`) · metadata · Canonical talk link.
- r17 · Raw 53–53 · 4. Multi-Session Orchestration (`Claude Code Projects`) · [[#Evidence r17|evidence]] for [[#^a-1b4941148f3c|a-1b4941148f3c]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-1b4941148f3c|a-1b4941148f3c]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-1b4941148f3c|a-1b4941148f3c]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-f99dfd5ff5a4|a-f99dfd5ff5a4]] [[#^a-b46a24c54590|a-b46a24c54590]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-63e386592b1c|a-63e386592b1c]] [[#^a-cb1131e2d91e|a-cb1131e2d91e]] [[#^a-36b64e21ac01|a-36b64e21ac01]] [[#^a-75f9c2db3dc4|a-75f9c2db3dc4]] [[#^a-7831d95f2c07|a-7831d95f2c07]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-0f27c7706500|a-0f27c7706500]] [[#^a-58eb33e04839|a-58eb33e04839]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-1f1c637da260|a-1f1c637da260]] [[#^a-55c079c4e9e6|a-55c079c4e9e6]] [[#^a-8c9432393e76|a-8c9432393e76]] [[#^a-77748745009b|a-77748745009b]]
- s07 · Structured 35–35 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-ee5ba61631a6|a-ee5ba61631a6]] [[#^a-56acbd9cd72a|a-56acbd9cd72a]] [[#^a-d11db17002b2|a-d11db17002b2]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-7d3e086aca44|a-7d3e086aca44]] [[#^a-74fb32d05f1e|a-74fb32d05f1e]] [[#^a-eaa880728bf5|a-eaa880728bf5]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-eabe2951a2ea|a-eabe2951a2ea]]
- s10 · Structured 41–41 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-2e5ec00e4a17|a-2e5ec00e4a17]] [[#^a-1518c28965c3|a-1518c28965c3]] [[#^a-d89ba1690095|a-d89ba1690095]]
- s11 · Structured 45–45 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-7831d95f2c07|a-7831d95f2c07]] [[#^a-eae895fb5a68|a-eae895fb5a68]]
- s12 · Structured 49–49 · Knowledge graph · navigation · Topic index links.
- s13 · Structured 50–50 · Knowledge graph · navigation · Topic index links.
- s14 · Structured 51–51 · Knowledge graph · navigation · Topic index links.
- s15 · Structured 52–52 · Knowledge graph · navigation · Topic index links.
- s16 · Structured 53–53 · Knowledge graph · navigation · Topic index links.

### Evidence r01

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic** (`[http://www.youtube.com/watch?v=vlfCjWuv4es](http://www.youtube.com/watch?v=vlfCjWuv4es)`), published on **2026-11-12** by **AI Engineer** (17m 32s), focusing on Claude Code, coding agents, engineering setups, prompting, harnesses/scaffolding, and how developers can work with AI for coding.

### Evidence r02

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · High-Level Overview · lines 7–7

> **Lydia Hallie**, a member of the **Claude Code** team at Anthropic (recording from home after morning technical issues), explains how stronger models—highlighting **Opus 5.5** as her daily driver and **Fable 5.2** (which launched earlier that week, particularly strong at verifying its own output)—change how developers should run coding sessions [​[00:00](https://www.youtube.com/watch?v=vlfCjWuv4es&t=0)], [​[00:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=12)]. Instead of steering every step, approving commands manually, or running just one or two short sessions, Anthropic developers increasingly run dozens of longer sessions, orchestrate sessions across sessions, and rely on the model, harness, and environment to take over old human-in-the-loop duties—helping scale Anthropic from ~2,500 changes/day in May to over 30,000/day in September [​[01:16](https://www.youtube.com/watch?v=vlfCjWuv4es&t=76)], [​[01:46](https://www.youtube.com/watch?v=vlfCjWuv4es&t=106)], [​[02:19](https://www.youtube.com/watch?v=vlfCjWuv4es&t=139)].

### Evidence r03

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 1. Claude Code & How to Use AI for Coding · lines 13–13

> - **From hands-on steering to managing parallel sessions:** Earlier in the year (e.g., with **Opus 4.5**), sessions stopped sooner, needed frequent mid-session steering, and required manual approvals or `--dangerously-skip-permissions` [​[00:38](https://www.youtube.com/watch?v=vlfCjWuv4es&t=38)], [​[01:00](https://www.youtube.com/watch?v=vlfCjWuv4es&t=60)]. Now, better intent and codebase comprehension let developers run many concurrent, multi-hour sessions and act more like managers overseeing threads and outcomes [​[01:22](https://www.youtube.com/watch?v=vlfCjWuv4es&t=82)], [​[01:34](https://www.youtube.com/watch?v=vlfCjWuv4es&t=94)], [​[02:58](https://www.youtube.com/watch?v=vlfCjWuv4es&t=178)].

### Evidence r04

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 1. Claude Code & How to Use AI for Coding · lines 15–15

> - **Where to hand off tasks vs. keep rules:** Hallie suggests asking whether a mistake is reversible—if Claude writes wrong code you can revert, you can often leave judgment to the model, whereas destructive actions (like discarding uncommitted changes) or reading sensitive secrets into a transcript belong in explicit rules [​[06:32](https://www.youtube.com/watch?v=vlfCjWuv4es&t=392)], [​[06:41](https://www.youtube.com/watch?v=vlfCjWuv4es&t=401)].

### Evidence r05

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 1. Claude Code & How to Use AI for Coding · lines 17–17

> - **How to start adopting this workflow:** Pick a task noticeably larger than what you normally delegate to Claude, ensure CI catches what you care about, configure environment network access/secrets/setup scripts, run in the cloud, and watch where sessions get stuck or pull you back into the loop—those friction points show what to automate or harden next [​[17:04](https://www.youtube.com/watch?v=vlfCjWuv4es&t=1024)].

### Evidence r06

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 2. Engineering Setups, Sandboxes & Cloud Sessions · lines 22–22

> - **Auto mode & plain-English configuration:** Made the default permission mode in August, **auto mode** runs a separate classifier on non-trivial actions beyond basic file reads/edits—allowing routine commands like tests or dependency installs while blocking uncertain ones (such as pushing to a deploy repo outside the trusted project/repo by default) [​[04:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=252)], [​[04:38](https://www.youtube.com/watch?v=vlfCjWuv4es&t=278)]. You can tune auto mode in settings using plain English to specify trusted repos, buckets, domains, allow-lists, and hard prohibitions [​[04:54](https://www.youtube.com/watch?v=vlfCjWuv4es&t=294)].

### Evidence r07

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 2. Engineering Setups, Sandboxes & Cloud Sessions · lines 24–24

> - **Deny rules for hard guarantees:** In an August study comparing auto mode to human reviewers, only ~14% of humans caught a clearly dangerous command versus ~89% blocked by auto mode—meaning ~1 in 10 still got through [​[05:44](https://www.youtube.com/watch?v=vlfCjWuv4es&t=344)], [​[05:58](https://www.youtube.com/watch?v=vlfCjWuv4es&t=358)]. For strict guarantees (such as blocking Claude from reading a `.env` file), **deny rules** are evaluated _before_ the auto-mode classifier even sees the tool call [​[06:09](https://www.youtube.com/watch?v=vlfCjWuv4es&t=369)], [​[06:14](https://www.youtube.com/watch?v=vlfCjWuv4es&t=374)].

### Evidence r08

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 2. Engineering Setups, Sandboxes & Cloud Sessions · lines 26–26

> - **OS sandboxing for local commands:** Permissions only check the top-level command (like `npm test`), not what a dependency or helper script tries to access at runtime [​[07:19](https://www.youtube.com/watch?v=vlfCjWuv4es&t=439)], [​[08:36](https://www.youtube.com/watch?v=vlfCjWuv4es&t=516)]. Running local shell commands inside a **sandbox** lets the OS enforce file read/write boundaries, child-process restrictions, and approved network hosts—though Claude's own files, MCP servers, and hooks still run outside that local sandbox [​[08:18](https://www.youtube.com/watch?v=vlfCjWuv4es&t=498)], [​[09:13](https://www.youtube.com/watch?v=vlfCjWuv4es&t=553)].

### Evidence r09

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 2. Engineering Setups, Sandboxes & Cloud Sessions · lines 28–28

> - **Cloud sessions for long runs & isolation:** Cloud sessions run on a separate machine with a fresh repo checkout and continue even after you close your laptop—avoiding local `.env` files, SSH keys, or GitHub tokens in the workspace, restricting network access by default (e.g., to GitHub and package registries unless extra domains are added), and injecting API keys as network secrets without exposing them to the model [​[09:24](https://www.youtube.com/watch?v=vlfCjWuv4es&t=564)], [​[09:52](https://www.youtube.com/watch?v=vlfCjWuv4es&t=592)], [​[10:03](https://www.youtube.com/watch?v=vlfCjWuv4es&t=603)]. Because outputs like commits or connector messages leave the disposable VM, keep auto mode and repo-committed deny rules active [​[10:23](https://www.youtube.com/watch?v=vlfCjWuv4es&t=623)], [​[10:36](https://www.youtube.com/watch?v=vlfCjWuv4es&t=636)].

### Evidence r10

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · lines 33–33

> - **Trim all-caps urgency and obvious instructions from `CLAUDE.md`:** Heavy-handed instructions like `IMPORTANT!` or `NEVER DO THIS!` can actually cause modern models to go off track, make more tool calls, and produce worse results [​[03:21](https://www.youtube.com/watch?v=vlfCjWuv4es&t=201)], [​[03:26](https://www.youtube.com/watch?v=vlfCjWuv4es&t=206)]. Keep `CLAUDE.md` focused on things Claude cannot infer from the codebase itself (such as an unreferenced legacy service dependency) [​[03:38](https://www.youtube.com/watch?v=vlfCjWuv4es&t=218)].

### Evidence r11

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · lines 35–35

> - **Audit prompts with `/doctor`:** Hallie points to `/doctor` (referenced in the talk as `doctor prompt audit`) to check `CLAUDE.md` and skills for instructions that a newer model like Opus 5.5 no longer needs [​[03:54](https://www.youtube.com/watch?v=vlfCjWuv4es&t=234)].

### Evidence r12

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · lines 37–37

> - **Verification checkpoints & hooks (watch the exit code):** Long autonomous runs can take subtly different paths (for example, migrating an auth API in ways that leave old code behind, cover only new logins, or log users out) [​[11:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=672)], [​[11:21](https://www.youtube.com/watch?v=vlfCjWuv4es&t=681)]. While prompts can ask Claude to break work into testable chunks and report outputs, **hooks** guarantee checks run at specific lifecycle points (such as linting on file edits, running relevant tests on task completion, or running the full suite at session end) [​[12:09](https://www.youtube.com/watch?v=vlfCjWuv4es&t=729)], [​[12:24](https://www.youtube.com/watch?v=vlfCjWuv4es&t=744)], [​[12:42](https://www.youtube.com/watch?v=vlfCjWuv4es&t=762)]. Crucially, Hallie notes that hook scripts must exit with code `2`—not `1`—to send Claude back to fix a failure rather than letting the task be marked complete [​[13:06](https://www.youtube.com/watch?v=vlfCjWuv4es&t=786)].

### Evidence r13

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 3. Prompting, `CLAUDE.md` & Verification Scaffolding · lines 39–39

> - **CI autofix, auto-merge & tiered code review:** Once PRs are opened, CI runs uniform checks across all sessions, with **CI autofix** letting Claude fix failing checks and optional auto-merge for low-risk changes [​[14:04](https://www.youtube.com/watch?v=vlfCjWuv4es&t=844)], [​[14:13](https://www.youtube.com/watch?v=vlfCjWuv4es&t=853)]. At Anthropic, PRs go through a fresh-context Claude review (plus a secondary agent pass to double-check findings) before human review scaled by risk—from automated-only for simple docs/copy to one or two human reviewers for higher-risk changes [​[14:40](https://www.youtube.com/watch?v=vlfCjWuv4es&t=880)], [​[14:59](https://www.youtube.com/watch?v=vlfCjWuv4es&t=899)].

### Evidence r14

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 4. Multi-Session Orchestration (`Claude Code Projects`) · lines 44–44

> - **Orchestrator + worker threads:** Rather than juggling many parallel sessions manually and losing focus to context switching, **Claude Code Projects** (in beta) uses an orchestrator session to split work, spawn task threads/sessions, track results, and automatically manage context compaction/clearing [​[15:12](https://www.youtube.com/watch?v=vlfCjWuv4es&t=912)], [​[15:29](https://www.youtube.com/watch?v=vlfCjWuv4es&t=929)], [​[16:22](https://www.youtube.com/watch?v=vlfCjWuv4es&t=982)].

### Evidence r15

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 4. Multi-Session Orchestration (`Claude Code Projects`) · lines 46–46

> - **Splitting models by role:** Hallie recommends pairing a strong planning/judging model (like **Fable**) for the main orchestrator session with a strong execution model (like **Opus 5.5**) for worker threads [​[15:55](https://www.youtube.com/watch?v=vlfCjWuv4es&t=955)], [​[16:11](https://www.youtube.com/watch?v=vlfCjWuv4es&t=971)].

### Evidence r17

[[AI Engineer - Raw/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · 4. Multi-Session Orchestration (`Claude Code Projects`) · lines 53–53

> This video directly covers Lydia Hallie's talk on how Claude Code workflows, permissions, sandboxing, hooks, and multi-session orchestration evolve as coding models improve.

### Evidence s01

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Overview · lines 20–20

> A workflow shift from closely steering short coding sessions to supervising many longer, better-contained sessions that rely on permissions, sandboxes, CI, hooks, and risk-based review.

### Evidence s02

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Central claim · lines 24–24

> As models become more capable, move human effort from constant intervention to designing the environment, hard rules, verification checkpoints, and escalation boundaries.

### Evidence s03

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Reversibility-based delegation:** let agents make reversible mistakes; put destructive or sensitive actions behind explicit rules.

### Evidence s04

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Layered safety:** use auto-mode classification for routine actions, deny rules for hard boundaries, and OS sandboxing for runtime controls.

### Evidence s05

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Verification hooks:** run deterministic checks at lifecycle milestones and use the correct failure signal to require repair.

### Evidence s06

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Orchestrated sessions:** an orchestrator decomposes work and uses role-appropriate models for planning/judgment and execution.

### Evidence s07

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Evidence and examples · lines 35–35

> - Anthropic’s cited change volume grew from about 2,500/day in May to more than 30,000/day in September.

### Evidence s08

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Evidence and examples · lines 36–36

> - The auto-mode study illustrates why classifier approval is useful but insufficient for hard guarantees.

### Evidence s09

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Evidence and examples · lines 37–37

> - Cloud sessions isolate long-running work from local secrets and continue after the laptop closes.

### Evidence s10

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Practical implications · lines 41–41

> Start with a larger-than-usual but reversible task, ensure CI covers the outcome you care about, then use observed friction to decide what to automate, sandbox, or prohibit.

### Evidence s11

[[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Source note]] · Limitations and open questions · lines 45–45

> Permission systems and sandboxes have scope boundaries; MCP servers and hooks may sit outside a local sandbox. Risk policies must be verified against the actual deployment environment.

<!-- kg-data
{
  "id": "hallie-claude-code-practices-2026",
  "raw": "Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic.md",
  "title": "Rethinking Claude Code Best Practices",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=vlfCjWuv4es",
  "published": "2026-11-12",
  "entities": {
    "lydia-hallie": [
      "Lydia Hallie",
      "person",
      "Claude Code team member presenting its engineering practices."
    ],
    "anthropic": [
      "Anthropic",
      "organization",
      "Model and tool developer that publishes Claude Code and reported internal examples."
    ],
    "opus-5-5": [
      "Claude Opus 5.5",
      "model",
      "Opus model referenced in the Claude Code workflow discussion."
    ],
    "fable-5-2": [
      "Claude Fable 5.2",
      "model",
      "Fable model mentioned for planning and verification."
    ],
    "reversible-agent-action": [
      "Reversible agent action",
      "concept",
      "Action whose result can be restored or corrected when it is wrong."
    ],
    "reversibility-based-delegation": [
      "Reversibility-based delegation",
      "rule",
      "Set agent autonomy based on how safely erroneous effects can be reversed."
    ],
    "hard-deny-rule": [
      "Hard deny rule",
      "rule",
      "Deterministic rule blocking an operation before model judgment."
    ],
    "action-risk-classifier": [
      "Action risk classifier",
      "implementation",
      "Separate auto-mode classifier that reviews nontrivial tool actions."
    ],
    "claude-auto-mode": [
      "Claude Code auto mode",
      "implementation",
      "Permission mode using a classifier to gate uncertain tool actions."
    ],
    "claude-local-command-sandbox": [
      "Claude local command sandbox",
      "environment",
      "Operating-system enforcement for commands and their runtime effects."
    ],
    "claude-cloud-session": [
      "Claude cloud session",
      "environment",
      "Separate machine with fresh checkout and restricted access that continues remotely."
    ],
    "cloud-session-adoption": [
      "Cloud session adoption trial",
      "process",
      "Choose a larger reversible task, configure CI and isolation, and use run friction to harden the workflow."
    ],
    "claude-permission-pipeline": [
      "Claude permission decision pipeline",
      "process",
      "Apply deterministic prohibitions before classifying permitted candidate actions."
    ],
    "claude-deny-check": [
      "Apply deny rules",
      "step",
      "Test the candidate action against deterministic prohibitions."
    ],
    "claude-classify-action": [
      "Classify remaining action",
      "step",
      "Use auto mode on eligible actions after hard denials have been checked."
    ],
    "claude-md": [
      "CLAUDE.md",
      "artifact",
      "Repository instructions scoped to relevant knowledge and local constraints."
    ],
    "claude-prompt-audit": [
      "Claude prompt audit",
      "activity",
      "Check which existing instructions are still useful for the current model."
    ],
    "verification-hook": [
      "Verification hook",
      "rule",
      "Deterministic lifecycle trigger that runs a quality check and signals its result."
    ],
    "continuous-integration": [
      "Continuous integration",
      "process",
      "Consistent automated build, test and validation checks on code changes."
    ],
    "ci-autofix": [
      "CI autofix",
      "process",
      "Agent repairs changes based on failing automated checks."
    ],
    "risk-tiered-review": [
      "Risk-tiered review",
      "process",
      "Allocate verification and human review in proportion to change risk."
    ],
    "human-code-review": [
      "Human code review",
      "activity",
      "A person reviews a proposed code change for judgment or approval."
    ],
    "claude-code-projects": [
      "Claude Code Projects",
      "implementation",
      "Beta orchestration feature shown managing related sessions and worker threads."
    ],
    "anthropic-change-volume": [
      "Anthropic change volume comparison",
      "result",
      "Hallie's reported internal change counts for two months."
    ],
    "claude-auto-mode-study": [
      "Claude auto-mode reviewer comparison",
      "experiment",
      "Reported study comparing human and classifier blocking rates on clearly dangerous operations."
    ],
    "agent-instruction-audit": [
      "Agent instruction audit",
      "activity",
      "Evaluate whether guidance and scaffolding are still needed given changes in models, tools or code."
    ]
  },
  "claims": [
    [
      "lydia-hallie",
      "performs",
      "multi-agent-orchestration",
      "reported",
      [
        "r01",
        "r02",
        "r03",
        "r17",
        "s01",
        "s02"
      ],
      {
        "scope": "Describes Anthropic shifting from steering short runs to overseeing concurrent long sessions."
      }
    ],
    [
      "lydia-hallie",
      "uses",
      "opus-5-5",
      "reported",
      [
        "r02"
      ],
      {
        "role": "Daily coding model at time of talk."
      }
    ],
    [
      "fable-5-2",
      "supports",
      "risk-tiered-review",
      "reported",
      [
        "r02",
        "r15",
        "s06"
      ],
      {
        "role": "Planning or verification, per the speaker."
      }
    ],
    [
      "lydia-hallie",
      "proposes",
      "reversibility-based-delegation",
      "recommendation",
      [
        "r04",
        "s03"
      ]
    ],
    [
      "reversibility-based-delegation",
      "evaluates",
      "reversible-agent-action",
      "recommendation",
      [
        "r04",
        "s03"
      ],
      {
        "exception": "Destructive or sensitive actions need explicit rules."
      }
    ],
    [
      "lydia-hallie",
      "proposes",
      "cloud-session-adoption",
      "recommendation",
      [
        "r05",
        "s10"
      ]
    ],
    [
      "cloud-session-adoption",
      "uses",
      "continuous-integration",
      "recommendation",
      [
        "r05",
        "s10"
      ],
      {
        "criterion": "Choose a larger reversible task; configure setup, network and secrets; use run friction to decide what needs hardening."
      }
    ],
    [
      "cloud-session-adoption",
      "runs_in",
      "claude-cloud-session",
      "recommendation",
      [
        "r05",
        "r09",
        "s10"
      ]
    ],
    [
      "claude-auto-mode",
      "uses",
      "action-risk-classifier",
      "description",
      [
        "r06",
        "s04"
      ],
      {
        "scope": "Nontrivial actions beyond basic edits and reads; tune trusted contexts through settings at talk date."
      }
    ],
    [
      "claude-permission-pipeline",
      "has_step",
      "claude-deny-check",
      "description",
      [
        "r07",
        "s04"
      ]
    ],
    [
      "claude-permission-pipeline",
      "has_step",
      "claude-classify-action",
      "description",
      [
        "r06",
        "r07",
        "s04"
      ]
    ],
    [
      "claude-deny-check",
      "enforces",
      "hard-deny-rule",
      "description",
      [
        "r07",
        "s04"
      ]
    ],
    [
      "claude-deny-check",
      "branches_to",
      "claude-classify-action",
      "description",
      [
        "r07"
      ],
      {
        "workflow": "claude-permission-pipeline",
        "condition": "No deny rule blocked the action."
      }
    ],
    [
      "claude-classify-action",
      "uses",
      "action-risk-classifier",
      "description",
      [
        "r06",
        "r07"
      ]
    ],
    [
      "claude-local-command-sandbox",
      "instance_of",
      "sandbox",
      "description",
      [
        "r08",
        "s04",
        "s11"
      ],
      {
        "scope": "Enforce local command process, file and network boundaries; some hooks, agent operations and MCP servers are outside that boundary."
      }
    ],
    [
      "claude-cloud-session",
      "instance_of",
      "sandbox",
      "description",
      [
        "r09",
        "s09"
      ],
      {
        "condition": "Fresh remote checkout; restricted network, injected secrets, separate from local keys; survives closing laptop."
      }
    ],
    [
      "claude-cloud-session",
      "requires",
      "hard-deny-rule",
      "recommendation",
      [
        "r09",
        "s11"
      ],
      {
        "condition": "Commits and connector messages can affect external systems even from a disposable VM."
      }
    ],
    [
      "claude-prompt-audit",
      "evaluates",
      "claude-md",
      "recommendation",
      [
        "r10",
        "r11"
      ],
      {
        "purpose": "Keep hard-to-infer local dependencies and behavior; audit outdated skills and unnecessary urgency."
      }
    ],
    [
      "verification-hook",
      "subtype_of",
      "execution-hook",
      "definition",
      [
        "r12",
        "s05"
      ]
    ],
    [
      "verification-hook",
      "enforces",
      "integration-check",
      "recommendation",
      [
        "r12",
        "s05"
      ],
      {
        "timing": "Lint on file edits, relevant tests at completion, full suite at session end.",
        "retry_signal": "Exit code 2 reported for triggering correction."
      }
    ],
    [
      "ci-autofix",
      "uses",
      "continuous-integration",
      "description",
      [
        "r13"
      ],
      {
        "condition": "Failing uniform PR checks; optional auto-merge on low-risk changes."
      }
    ],
    [
      "risk-tiered-review",
      "invokes",
      "read-only-review",
      "description",
      [
        "r13"
      ],
      {
        "steps": "Fresh-context verification followed by secondary findings validation."
      }
    ],
    [
      "risk-tiered-review",
      "invokes",
      "human-code-review",
      "description",
      [
        "r13"
      ],
      {
        "condition": "One or two reviewers in higher-risk changes according to speaker; automated-only for simple copy/docs."
      }
    ],
    [
      "claude-code-projects",
      "implements",
      "multi-agent-orchestration",
      "reported",
      [
        "r14",
        "s06"
      ],
      {
        "status_at_talk": "Beta",
        "roles": "Decompose, spawn workers, track results, compact and clear context."
      }
    ],
    [
      "coordinator-agent",
      "uses",
      "fable-5-2",
      "recommendation",
      [
        "r15",
        "s06"
      ],
      {
        "scope": "Fable family planning/judging example."
      }
    ],
    [
      "domain-specialist-agent",
      "uses",
      "opus-5-5",
      "recommendation",
      [
        "r15",
        "s06"
      ],
      {
        "scope": "Example execution worker role in Claude Projects."
      }
    ],
    [
      "anthropic-change-volume",
      "reported_by",
      "lydia-hallie",
      "reported",
      [
        "r02",
        "s07"
      ]
    ],
    [
      "claude-auto-mode-study",
      "evaluates",
      "claude-auto-mode",
      "reported",
      [
        "r07",
        "s08"
      ],
      {
        "scope": "Classifier usefulness and residual failures do not establish deterministic guarantees."
      }
    ],
    [
      "anthropic-change-volume",
      "has_value",
      {
        "value": 2500,
        "unit": "changes/day",
        "datatype": "integer"
      },
      "reported",
      [
        "r02",
        "s07"
      ],
      {
        "period": "May 2026",
        "approximate": true
      }
    ],
    [
      "anthropic-change-volume",
      "has_value",
      {
        "value": 30000,
        "unit": "changes/day",
        "datatype": "integer"
      },
      "reported",
      [
        "r02",
        "s07"
      ],
      {
        "period": "September 2026",
        "bound": "More than"
      }
    ],
    [
      "claude-auto-mode-study",
      "has_value",
      {
        "value": 14,
        "unit": "% blocked",
        "datatype": "integer"
      },
      "reported",
      [
        "r07",
        "s08"
      ],
      {
        "condition": "Human reviewers",
        "approximate": true
      }
    ],
    [
      "claude-auto-mode-study",
      "has_value",
      {
        "value": 89,
        "unit": "% blocked",
        "datatype": "integer"
      },
      "reported",
      [
        "r07",
        "s08"
      ],
      {
        "condition": "Auto-mode classifier",
        "approximate": true
      }
    ],
    [
      "claude-prompt-audit",
      "instance_of",
      "agent-instruction-audit",
      "description",
      [
        "r10",
        "r11"
      ]
    ],
    [
      "lydia-hallie",
      "affiliated_with",
      "anthropic",
      "reported",
      [
        "r02"
      ]
    ]
  ],
  "dispositions": {
    "r16": [
      "metadata",
      "Canonical talk link."
    ],
    "s12": [
      "navigation",
      "Topic index links."
    ],
    "s13": [
      "navigation",
      "Topic index links."
    ],
    "s14": [
      "navigation",
      "Topic index links."
    ],
    "s15": [
      "navigation",
      "Topic index links."
    ],
    "s16": [
      "navigation",
      "Topic index links."
    ]
  },
  "raw_sha256": "1221e23494b0506a0519cad9633183bb9812226e1d76e614c91819bab0fb09ad",
  "summary_sha256": "853751a7e4b44ed851862f5d294fa46f2348a6837efed2f76b3f5c5066fb3407"
}
-->
