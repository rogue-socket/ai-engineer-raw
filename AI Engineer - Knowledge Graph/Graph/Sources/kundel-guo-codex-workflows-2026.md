---
type: kg-source
kg_id: kundel-guo-codex-workflows-2026
document_key: "youtube:IPh9YsWvDQk"
raw_sha256: 65e28b26c17ca0147366c5cc32c267547acac090ce54b8ad7e189cf1c02d5c7f
summary_sha256: ccc8d90247e64dcd7ce1930e3d83b79630f71cca6336b252f91662d2edb670a4
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-harnesses", "topic/orchestration"]
source_url: "https://www.youtube.com/watch?v=IPh9YsWvDQk"
published: "2026-11-17"
---
# New Ways of Working with Codex

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Raw note]] · [[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Structured note]]

[Published source](https://www.youtube.com/watch?v=IPh9YsWvDQk)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/dominik-kundel|Dominik Kundel]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] · reported · scope = Talk describes Codex workflows and product snapshot from roughly July to November 2026. · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r25|r25]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-abe3e4296046
- [[AI Engineer - Knowledge Graph/Graph/Entities/charlie-guo|Charlie Guo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-voice|Codex voice mode]] · reported · operations = Inspect reviews and Slack messages, open or pin threads, and direct app actions. · [[#Evidence r02|r02]] [[#Evidence r20|r20]] ^a-1c668568cc2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-local-cli|Codex CLI]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence s03|s03]] ^a-d7f8780f35bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-cloud-v2|Codex Cloud v2]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime|Agent runtime]] · description · workload = Long tasks; supports multiple GitHub repositories in the described environment. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence s05|s05]] ^a-70da25620be9
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-cloud-v2|Codex Cloud v2]] · reported · [[#Evidence r02|r02]] [[#Evidence r08|r08]] [[#Evidence s03|s03]] [[#Evidence s05|s05]] ^a-912405b47c1f
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-dots|Codex dots]] · reported · examples = PR or merge-conflict checks, schedule conflicts, and forwarded Slack tasks; chat/voice/messaging expansion was forward-looking. · [[#Evidence r03|r03]] [[#Evidence r21|r21]] ^a-8f8ea41ca7b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-agents-api|Codex Agents API]] · reported · status at talk = Beta · capabilities = Embedding sandboxes, plugins, and tools. · [[#Evidence r03|r03]] [[#Evidence r25|r25]] ^a-410cfc75b7a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-context|Repository context]] · reported · other context = Repositories, Slack, Google Drive and tools; enables less repetitive prompting. · [[#Evidence r04|r04]] [[#Evidence s04|s04]] ^a-8089980b3882
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-launch-workflow|Codex launch workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/launch-prepare-pr|Prepare launch documentation PR]] · illustration · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-3290081da08f
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-launch-workflow|Codex launch workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/launch-monitor-slack|Monitor launch updates]] · illustration · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-c477fbe462cf
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-launch-workflow|Codex launch workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/launch-deploy|Deploy the launch change]] · illustration · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-83534593d770
- [[AI Engineer - Knowledge Graph/Graph/Entities/launch-prepare-pr|Prepare launch documentation PR]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · illustration · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-05f839804631
- [[AI Engineer - Knowledge Graph/Graph/Entities/launch-prepare-pr|Prepare launch documentation PR]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/launch-monitor-slack|Monitor launch updates]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/codex-launch-workflow|Codex launch workflow example]] · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-ce2f36d25a69
- [[AI Engineer - Knowledge Graph/Graph/Entities/launch-monitor-slack|Monitor launch updates]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/launch-deploy|Deploy the launch change]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/codex-launch-workflow|Codex launch workflow example]] · condition = Handle last-minute updates and a preview check-in before deployment. · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-a0bef4d785bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/dominik-kundel|Dominik Kundel]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-instruction-audit|Agent instruction audit]] · recommendation · scope = Re-test scaffolding when model capability improves; reinstate rules where actual failures persist. · [[#Evidence r06|r06]] ^a-1d7ddd26c2f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/ad-hoc-agent-host|Ad hoc agent host]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/ad-hoc-host-maintenance|Ad hoc host maintenance burden]] · description · issue = Long tasks put pressure on maintenance, scaling, and available disk. · [[#Evidence r07|r07]] ^a-25659e108ccf
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-cloud-v2|Codex Cloud v2]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/snapshot-environment|Environment snapshot]] · reported · operations = Background updates, restricted private access, workload identities and scoped secrets. · [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-6ed141081824
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-cloud-v2|Codex Cloud v2]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-context|Repository context]] · reported · condition = One or several GitHub repositories, including cross-platform work. · [[#Evidence r08|r08]] [[#Evidence s05|s05]] ^a-d571733f1774
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-remote-control|Codex remote session control]] · reported · [[#Evidence r10|r10]] [[#Evidence s03|s03]] [[#Evidence s05|s05]] ^a-a582604e9ab6
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-local-cli|Codex CLI]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-voice|Codex voice mode]] · reported · [[#Evidence r10|r10]] [[#Evidence r20|r20]] ^a-d00ec2616f74
- [[AI Engineer - Knowledge Graph/Graph/Entities/daybreak|Daybreak]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/application-security-review|Application security review]] · reported · scope = Application security access mentioned at the workshop. · [[#Evidence r11|r11]] ^a-7730ccaf36a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-agent-rules|Repository agent rules]] · recommendation · artifact = AGENTS.md and linters for repository-specific standards. · [[#Evidence r12|r12]] [[#Evidence s10|s10]] ^a-216f9dd7392e
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-plugin|Agent plugin]] · reported · scope = External context and custom views or composer integrations. · [[#Evidence r12|r12]] [[#Evidence s04|s04]] ^a-f9ae6f3764db
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-plugin|Agent plugin]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · role = MCP servers alongside skills and resources. · [[#Evidence r12|r12]] ^a-f8a5a7b4e3ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/appshot|Appshot]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/application-context|Application context]] · reported · capture = Screenshot and accessibility-tree text/data, including offscreen content. · scope = Application context complements repository context. · [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence s08|s08]] ^a-932be2042799
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-computer-use|Agent computer use]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/application-context|Application context]] · reported · scope = Computer interaction provides observable application behavior, including simulator workflows. · [[#Evidence r13|r13]] [[#Evidence r15|r15]] [[#Evidence s08|s08]] ^a-416c59a70711
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-computer-history|Codex computer history]] · reported · controls = Pause, clear recent history, or exclude apps and sites. · [[#Evidence r13|r13]] [[#Evidence r16|r16]] [[#Evidence s04|s04]] ^a-f26ac54ba4c8
- [[AI Engineer - Knowledge Graph/Graph/Entities/chatgpt-space|ChatGPT Space]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] · reported · artifact = Living plan or runbook; human and agent editing, mentions and visualizations. · [[#Evidence r17|r17]] [[#Evidence s09|s09]] ^a-9ffe242cc030
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-ultra-fast|Codex ultra fast]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/feedback-cycle-time|Feedback cycle time]] · reported · condition = Interactive hot-reload creative loops; compiler-heavy and slow test jobs remain constrained by validation. · scope = Status and model names at the workshop. · [[#Evidence r18|r18]] [[#Evidence s10|s10]] [[#Evidence s11|s11]] ^a-48d18002c312
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-code-review-tab|Codex Code Review tab]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · reported · operation = Launch a subagent review from the pull request view. · [[#Evidence r19|r19]] ^a-7dc58b22255e
- [[AI Engineer - Knowledge Graph/Graph/Entities/chatgpt-sites|ChatGPT Sites]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-plugin|Agent plugin]] · reported · other components = D1 and R2, sign-in, remixing, and plugin integrations. · [[#Evidence r19|r19]] ^a-82dc5168abea
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-effort-routing|Model and effort routing]] · recommendation · guidance = Avoid maximum effort by default; delegate hard work or routine work to models suited for each role. · [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence s06|s06]] ^a-39c24b5f281d
- [[AI Engineer - Knowledge Graph/Graph/Entities/model-effort-routing|Model and effort routing]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] · illustration · example = Pair independent web/mobile specialists coordinating shared changes. · [[#Evidence r24|r24]] [[#Evidence s06|s06]] ^a-69c9ff4488b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] · reported · interfaces = Paired agents and independently opened chats or threads. · [[#Evidence r02|r02]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s06|s06]] ^a-8e5597f21fa7
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-ultra-fast|Codex ultra fast]] **has value** 8 × speed · reported · baseline = Default speed for cited models · cost = 6× the standard cost · scope = As described at workshop date · [[#Evidence r18|r18]] [[#Evidence s11|s11]] ^a-c5bccf68eebe
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-chrome-extension|Codex Chrome extension]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/application-context|Application context]] · reported · scope = Browser integration described as preserving a user’s existing tabs. · [[#Evidence r13|r13]] [[#Evidence r15|r15]] [[#Evidence s08|s08]] ^a-96702a9c7d1c

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-abe3e4296046|a-abe3e4296046]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-abe3e4296046|a-abe3e4296046]] [[#^a-1c668568cc2e|a-1c668568cc2e]] [[#^a-d7f8780f35bb|a-d7f8780f35bb]] [[#^a-912405b47c1f|a-912405b47c1f]] [[#^a-8e5597f21fa7|a-8e5597f21fa7]]
- r03 · Raw 11–11 · 1. Codex Harness, Coding Agents & How to Use AI for Coding · [[#Evidence r03|evidence]] for [[#^a-d7f8780f35bb|a-d7f8780f35bb]] [[#^a-8f8ea41ca7b1|a-8f8ea41ca7b1]] [[#^a-410cfc75b7a9|a-410cfc75b7a9]]
- r04 · Raw 13–13 · 1. Codex Harness, Coding Agents & How to Use AI for Coding · [[#Evidence r04|evidence]] for [[#^a-8089980b3882|a-8089980b3882]]
- r05 · Raw 15–15 · 1. Codex Harness, Coding Agents & How to Use AI for Coding · [[#Evidence r05|evidence]] for [[#^a-3290081da08f|a-3290081da08f]] [[#^a-c477fbe462cf|a-c477fbe462cf]] [[#^a-83534593d770|a-83534593d770]] [[#^a-05f839804631|a-05f839804631]] [[#^a-ce2f36d25a69|a-ce2f36d25a69]] [[#^a-a0bef4d785bc|a-a0bef4d785bc]]
- r06 · Raw 17–17 · 1. Codex Harness, Coding Agents & How to Use AI for Coding · [[#Evidence r06|evidence]] for [[#^a-1d7ddd26c2f9|a-1d7ddd26c2f9]]
- r07 · Raw 22–22 · 2. Engineering Setups, Local/Cloud VMs & Environments · [[#Evidence r07|evidence]] for [[#^a-70da25620be9|a-70da25620be9]] [[#^a-25659e108ccf|a-25659e108ccf]]
- r08 · Raw 24–24 · 2. Engineering Setups, Local/Cloud VMs & Environments · [[#Evidence r08|evidence]] for [[#^a-70da25620be9|a-70da25620be9]] [[#^a-912405b47c1f|a-912405b47c1f]] [[#^a-d571733f1774|a-d571733f1774]]
- r09 · Raw 26–26 · 2. Engineering Setups, Local/Cloud VMs & Environments · [[#Evidence r09|evidence]] for [[#^a-6ed141081824|a-6ed141081824]]
- r10 · Raw 28–28 · 2. Engineering Setups, Local/Cloud VMs & Environments · [[#Evidence r10|evidence]] for [[#^a-a582604e9ab6|a-a582604e9ab6]] [[#^a-d00ec2616f74|a-d00ec2616f74]]
- r11 · Raw 30–30 · 2. Engineering Setups, Local/Cloud VMs & Environments · [[#Evidence r11|evidence]] for [[#^a-7730ccaf36a6|a-7730ccaf36a6]]
- r12 · Raw 35–35 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r12|evidence]] for [[#^a-216f9dd7392e|a-216f9dd7392e]] [[#^a-f9ae6f3764db|a-f9ae6f3764db]] [[#^a-f8a5a7b4e3ae|a-f8a5a7b4e3ae]]
- r13 · Raw 37–37 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r13|evidence]] for [[#^a-932be2042799|a-932be2042799]] [[#^a-416c59a70711|a-416c59a70711]] [[#^a-f26ac54ba4c8|a-f26ac54ba4c8]] [[#^a-96702a9c7d1c|a-96702a9c7d1c]]
- r14 · Raw 39–39 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r14|evidence]] for [[#^a-932be2042799|a-932be2042799]]
- r15 · Raw 41–41 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r15|evidence]] for [[#^a-416c59a70711|a-416c59a70711]] [[#^a-96702a9c7d1c|a-96702a9c7d1c]]
- r16 · Raw 43–43 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r16|evidence]] for [[#^a-f26ac54ba4c8|a-f26ac54ba4c8]]
- r17 · Raw 45–45 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r17|evidence]] for [[#^a-9ffe242cc030|a-9ffe242cc030]]
- r18 · Raw 47–47 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r18|evidence]] for [[#^a-48d18002c312|a-48d18002c312]] [[#^a-c5bccf68eebe|a-c5bccf68eebe]]
- r19 · Raw 49–49 · 3. Harnesses, Scaffolding, Context & Iteration Loops · [[#Evidence r19|evidence]] for [[#^a-7dc58b22255e|a-7dc58b22255e]] [[#^a-82dc5168abea|a-82dc5168abea]]
- r20 · Raw 54–54 · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · [[#Evidence r20|evidence]] for [[#^a-1c668568cc2e|a-1c668568cc2e]] [[#^a-d00ec2616f74|a-d00ec2616f74]]
- r21 · Raw 56–56 · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · [[#Evidence r21|evidence]] for [[#^a-8f8ea41ca7b1|a-8f8ea41ca7b1]]
- r22 · Raw 58–58 · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · [[#Evidence r22|evidence]] for [[#^a-39c24b5f281d|a-39c24b5f281d]]
- r23 · Raw 60–60 · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · [[#Evidence r23|evidence]] for [[#^a-39c24b5f281d|a-39c24b5f281d]]
- r24 · Raw 62–62 · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · [[#Evidence r24|evidence]] for [[#^a-39c24b5f281d|a-39c24b5f281d]] [[#^a-69c9ff4488b9|a-69c9ff4488b9]] [[#^a-8e5597f21fa7|a-8e5597f21fa7]]
- r25 · Raw 64–64 · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · [[#Evidence r25|evidence]] for [[#^a-abe3e4296046|a-abe3e4296046]] [[#^a-410cfc75b7a9|a-410cfc75b7a9]] [[#^a-8e5597f21fa7|a-8e5597f21fa7]]
- s01 · Structured 22–22 · Overview · [[#Evidence s01|evidence]] for [[#^a-abe3e4296046|a-abe3e4296046]] [[#^a-8e5597f21fa7|a-8e5597f21fa7]]
- s02 · Structured 26–26 · Central claim · [[#Evidence s02|evidence]] for [[#^a-abe3e4296046|a-abe3e4296046]] [[#^a-8e5597f21fa7|a-8e5597f21fa7]]
- s03 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-d7f8780f35bb|a-d7f8780f35bb]] [[#^a-912405b47c1f|a-912405b47c1f]] [[#^a-a582604e9ab6|a-a582604e9ab6]]
- s04 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-8089980b3882|a-8089980b3882]] [[#^a-f9ae6f3764db|a-f9ae6f3764db]] [[#^a-f26ac54ba4c8|a-f26ac54ba4c8]]
- s05 · Structured 32–32 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-70da25620be9|a-70da25620be9]] [[#^a-912405b47c1f|a-912405b47c1f]] [[#^a-6ed141081824|a-6ed141081824]] [[#^a-d571733f1774|a-d571733f1774]] [[#^a-a582604e9ab6|a-a582604e9ab6]]
- s06 · Structured 33–33 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-39c24b5f281d|a-39c24b5f281d]] [[#^a-69c9ff4488b9|a-69c9ff4488b9]] [[#^a-8e5597f21fa7|a-8e5597f21fa7]]
- s07 · Structured 37–37 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-3290081da08f|a-3290081da08f]] [[#^a-c477fbe462cf|a-c477fbe462cf]] [[#^a-83534593d770|a-83534593d770]] [[#^a-05f839804631|a-05f839804631]] [[#^a-ce2f36d25a69|a-ce2f36d25a69]] [[#^a-a0bef4d785bc|a-a0bef4d785bc]]
- s08 · Structured 38–38 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-932be2042799|a-932be2042799]] [[#^a-416c59a70711|a-416c59a70711]] [[#^a-96702a9c7d1c|a-96702a9c7d1c]]
- s09 · Structured 39–39 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-9ffe242cc030|a-9ffe242cc030]]
- s10 · Structured 43–43 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-216f9dd7392e|a-216f9dd7392e]] [[#^a-48d18002c312|a-48d18002c312]]
- s11 · Structured 47–47 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-48d18002c312|a-48d18002c312]] [[#^a-c5bccf68eebe|a-c5bccf68eebe]]
- s12 · Structured 51–51 · Knowledge graph · navigation · Existing topic references.
- s13 · Structured 52–52 · Knowledge graph · navigation · Existing topic references.
- s14 · Structured 53–53 · Knowledge graph · navigation · Existing topic references.
- s15 · Structured 54–54 · Knowledge graph · navigation · Existing topic references.

### Evidence r01

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI** (`[http://www.youtube.com/watch?v=IPh9YsWvDQk](http://www.youtube.com/watch?v=IPh9YsWvDQk)`), published on **2026-11-17** by **AI Engineer** (58m 03s), focusing on coding agents, engineering setups, prompting, harnesses/scaffolding, and how developers can work with AI for coding.

### Evidence r02

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · High-Level Overview · lines 7–7

> OpenAI developer experience engineers **Charlie Guo** and **Dominik Kundel** share updates shipped over roughly four to five months (around July to November 2026) around the **Codex harness** [​[00:12](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=12)], [​[02:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=140)], [​[02:52](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=172)]. Rather than treating Codex strictly as a single local CLI or one-shot code generator, they frame it as a multi-surface harness spanning local machines, cloud VMs, Slack, ChatGPT, and external tools—emphasizing **richer context**, **fast iterative loops**, **long-running/remote execution**, **easier shipping/review**, and **multi-agent delegation** [​[00:28](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=28)], [​[03:11](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=191)].

### Evidence r03

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 1. Codex Harness, Coding Agents & How to Use AI for Coding · lines 11–11

> - **Not just a CLI—a shared harness across surfaces:** Guo and Kundel push back against rumors that Codex is "dead," explaining that the open-source **Codex harness** now powers multiple surfaces—including ChatGPT Work, the CLI, `@chatgpt` in Slack, **dots**, and the **Agents API** (in beta) [​[00:43](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=43)], [​[02:15](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=135)], [​[06:38](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=398)], [​[51:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3070)].

### Evidence r04

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 1. Codex Harness, Coding Agents & How to Use AI for Coding · lines 13–13

> - **From rigid context engineering to "vague prompting":** Kundel notes that while context engineering has been a major focus, better context gathering across repos, Slack, Google Drive, and tools lets developers converse more naturally—like working with a teammate who already has context—rather than spelling out every detail [​[04:19](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=259)], [​[07:31](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=451)].

### Evidence r05

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 1. Codex Harness, Coding Agents & How to Use AI for Coding · lines 15–15

> - **Shepherding multi-step launches & workflows:** He shares an example of having Codex prep a documentation PR, watch Slack for last-minute launch changes, and deploy around midnight without him having to sit and watch it—even replying to a preview check-in along the way [​[08:21](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=501)].

### Evidence r06

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 1. Codex Harness, Coding Agents & How to Use AI for Coding · lines 17–17

> - **Don't get overly attached to old habits when models improve:** Kundel advises periodically questioning existing workflows when new models drop—trying things without old crutches first and only bringing scaffolding/rules back where real issues still happen [​[56:58](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3418)].

### Evidence r07

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 2. Engineering Setups, Local/Cloud VMs & Environments · lines 22–22

> - **Moving beyond ad-hoc dev boxes:** As agent tasks scale from hours toward days, relying on Mac Minis under desks, spare laptops, or random VPS instances creates maintenance, scaling, and disk headaches [​[28:34](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1714)], [​[28:56](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1736)].

### Evidence r08

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 2. Engineering Setups, Local/Cloud VMs & Environments · lines 24–24

> - **Codex Cloud v2 & multi-repo environments:** Revamped at Dev Day, Codex Cloud lets you spin up environments directly from the composer across **one or multiple GitHub repositories** (for example, pairing a web app repo and a mobile/iOS repo so the agent can reference mobile features while building web features) [​[30:25](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1825)], [​[31:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1880)], [​[32:52](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1972)].

### Evidence r09

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 2. Engineering Setups, Local/Cloud VMs & Environments · lines 26–26

> - **Snapshotting, continuous updates & private network access:** Cloud environments use snapshotting and background updates so tasks start quickly and stay closer to `main`, with support for secrets, **OIDC**, and **Tailscale** to reach internal/private HTTP services without exposing them publicly [​[34:22](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2062)], [​[35:15](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2115)], [​[35:45](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2145)].

### Evidence r10

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 2. Engineering Setups, Local/Cloud VMs & Environments · lines 28–28

> - **Remote control & CLI/app server setups:** Developers can connect devices or run `codex remote control start` on a remote/dev box via the CLI to control sessions from a phone, use the updated CLI **agents view** (left arrow to switch running sessions), or run **voice mode** in the CLI as well as the desktop app [​[30:38](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1838)], [​[36:22](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2182)], [​[55:40](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3340)].

### Evidence r11

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 2. Engineering Setups, Local/Cloud VMs & Environments · lines 30–30

> - **Security & Daybreak access:** They highlight **Daybreak** (including **Daybreak Blue** for individuals using a hardware key like a YubiKey) for application security [​[56:35](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3395)].

### Evidence r12

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 35–35

> - **Repo rules + Plugins (MCPs, skills & UI extensions):** Put repo-specific coding standards in the repo (such as `AGENTS.md` and linters), while using **plugins**—bundles of MCP servers, skills, and resources—to connect external context across surfaces [​[05:30](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=330)], [​[06:04](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=364)]. **Plugin extensions** can even add custom views or composer mentions/autocomplete (like a design system or Figma components) [​[09:54](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=594)], [​[12:26](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=746)].

### Evidence r13

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 37–37

> - **Appshots, computer use, Chrome extension & computer history:**

### Evidence r14

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 39–39

>     - **Appshots** (double Command on Mac / double Alt on Windows) capture both a screenshot and accessibility-tree text/data beyond the visible viewport [​[13:04](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=784)].

### Evidence r15

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 41–41

>     - **Computer use** (background Mac OS cursor/app interaction) and the **Chrome extension** (cross-platform browser context without hijacking your tabs) pull context or test apps like iOS simulators [​[14:34](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=874)], [​[15:05](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=905)].

### Evidence r16

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 43–43

>     - **Computer history** (Mac OS setting with pause, recent-history clear, and app/site exclusions) tracks event streams to learn habits and surface past context [​[15:40](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=940)], [​[17:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1030)].

### Evidence r17

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 45–45

> - **ChatGPT Space for living plans & docs:** Instead of bouncing plans between PRs and Google Docs, Codex can write a collaborative page in **ChatGPT Space** where humans and agents co-edit, tag assistants/teammates, embed HTML visualizations, and keep runbooks/docs updated [​[18:34](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1114)], [​[19:13](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1153)], [​[20:09](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1209)].

### Evidence r18

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 47–47

> - **Ultra fast vs. validation bottlenecks:** Introduced in October at Dev Day for **GPT-6 Soul**, **GPT-6.1 Soul**, and **GPT-6 Astra** (8x faster at 6x cost), **ultra fast** shines for rapid UI/creative iteration on a **hot-reloading dev server** with reasoning dialed down (e.g., `light`), using **annotations** and the **annotations API**—but won't speed up workflows bottlenecked by slow compilers or heavy end-to-end test/build suites [​[21:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1280)], [​[23:35](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1415)], [​[27:42](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1662)].

### Evidence r19

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 3. Harnesses, Scaffolding, Context & Iteration Loops · lines 49–49

> - **Shipping & PR code review:** **Sites** include D1 database, R2 storage, sign-in with ChatGPT, remixing, and plugins—used internally for tools like **Cut Room** (automating video cuts via DaVinci Resolve and skills) and interactive data views—while the **Code Review** tab pulls GitHub PRs and lets you launch a sub-agent review with one click [​[37:19](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2239)], [​[39:02](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2342)], [​[43:46](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2626)].

### Evidence r20

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · lines 54–54

> - **Voice as a control plane:** Beyond dictating single prompts, Guo uses voice mode in Codex to inspect PR reviews, check Slack messages, open new threads, pin items, and drive computer/app actions across chats [​[45:27](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2727)], [​[47:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2840)].

### Evidence r21

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · lines 56–56

> - **Dots as safety nets, Slack delegates & everywhere assistants:** Kundel describes **dots** as a newer agent paradigm suited to catching PR bugs or merge conflicts, spotting schedule/commute conflicts, handling forwarded Slack to-dos/delegation, and eventually working across chat, voice calls, iMessage, and RCS [​[49:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2950)], [​[49:42](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2982)], [​[50:27](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3027)], [​[50:52](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3052)].

### Evidence r22

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · lines 58–58

> - **Multi-agent patterns & reasoning effort:**

### Evidence r23

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · lines 60–60

>     - **Don't max out reasoning by default:** Start around `high` (or dial down from `extra high` on newer models) to avoid overthinking and diminishing returns [​[51:55](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3115)].

### Evidence r24

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · lines 62–62

>     - **Tiered sub-agents & paired agents:** Use a skill/prompt to run a main model (like `Soul` on `medium`) while delegating tough problems to `Astra` sub-agents on `high` or tedious tasks to `Luna` sub-agents on `high`, or spin up **paired sub-agents** (such as web + mobile) that coordinate on shared changes [​[52:48](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3168)], [​[53:51](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3231)].

### Evidence r25

[[AI Engineer - Raw/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · 4. Delegation, Sub-Agents, Dots & Reasoning Effort · lines 64–64

>     - **Independent threads & Agents API:** Agents can also spin up independent chats/threads, while the beta **Agents API** lets you embed the Codex harness (sandboxes, plugins, tools) into your own products at scale [​[55:17](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3317)], [​[57:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3430)].

### Evidence s01

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Overview · lines 22–22

> A broad tour of Codex as a multi-surface agent harness spanning local work, cloud environments, Slack, ChatGPT, external context, shipping, review, and multi-agent delegation.

### Evidence s02

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Central claim · lines 26–26

> The useful unit is not a single CLI prompt: it is a context-rich harness that lets people delegate longer-running work, choose the right surface, and retain a fast human feedback loop.

### Evidence s03

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Shared harness, multiple surfaces:** local CLI, cloud, Slack, ChatGPT, remote control, and APIs use a common agent model.

### Evidence s04

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Context as infrastructure:** repos, tools, plugins, app context, computer history, and team artifacts reduce repeated prompting.

### Evidence s05

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Key concepts and mechanisms · lines 32–32

> - **Cloud execution:** multi-repo environments, snapshots, background updates, private-network access, and remote control support long tasks.

### Evidence s06

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Key concepts and mechanisms · lines 33–33

> - **Delegation:** separate independent threads, tier models by task, and coordinate paired specialists.

### Evidence s07

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Evidence and examples · lines 37–37

> - A launch workflow can prepare a documentation PR, monitor Slack for changes, and deploy after a check-in.

### Evidence s08

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Evidence and examples · lines 38–38

> - Appshots combine screenshot and accessibility context; computer use and a Chrome extension contribute testable application context.

### Evidence s09

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Evidence and examples · lines 39–39

> - ChatGPT Spaces serve as shared, living plans and runbooks rather than static handoffs.

### Evidence s10

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Practical implications · lines 43–43

> Choose the fastest feedback surface for the task, keep repository-specific rules close to code, and use plugins for external context. Optimize the end-to-end loop instead of model speed alone.

### Evidence s11

[[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Source note]] · Limitations and open questions · lines 47–47

> Product names, models, and feature availability evolve quickly. Validate current behavior and security posture before adopting any cited capability.

<!-- kg-data
{
  "id": "kundel-guo-codex-workflows-2026",
  "raw": "New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI.md",
  "title": "New Ways of Working with Codex",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=IPh9YsWvDQk",
  "published": "2026-11-17",
  "entities": {
    "dominik-kundel": [
      "Dominik Kundel",
      "person",
      "OpenAI developer experience engineer presenting Codex workflow examples."
    ],
    "charlie-guo": [
      "Charlie Guo",
      "person",
      "OpenAI developer experience engineer presenting Codex workflow examples."
    ],
    "codex-local-cli": [
      "Codex CLI",
      "implementation",
      "Local terminal interface powered by the Codex harness."
    ],
    "codex-cloud-v2": [
      "Codex Cloud v2",
      "environment",
      "Cloud execution setup with multi-repository environments, snapshots and background updates."
    ],
    "repository-context": [
      "Repository context",
      "artifact",
      "Source code, project rules, version state, and other materials available in a repository."
    ],
    "codex-launch-workflow": [
      "Codex launch workflow example",
      "process",
      "Prepare a documentation pull request, monitor launch changes, then deploy around the planned time."
    ],
    "launch-prepare-pr": [
      "Prepare launch documentation PR",
      "step",
      "Write and prepare a documentation change for review."
    ],
    "launch-monitor-slack": [
      "Monitor launch updates",
      "step",
      "Monitor team messages and handle last-minute changes."
    ],
    "launch-deploy": [
      "Deploy the launch change",
      "step",
      "Execute the deployment around the intended time following coordination."
    ],
    "codex-remote-control": [
      "Codex remote session control",
      "implementation",
      "Interface for managing a running Codex session from another connected device."
    ],
    "agent-plugin": [
      "Agent plugin",
      "artifact",
      "Distributable bundle of external connections, skills, resources, and optional UI integration."
    ],
    "repository-agent-rules": [
      "Repository agent rules",
      "artifact",
      "Repository-local guidance enforced or loaded as part of agent work."
    ],
    "appshot": [
      "Appshot",
      "artifact",
      "Captured application context combining a screen image and accessibility information."
    ],
    "codex-computer-history": [
      "Codex computer history",
      "implementation",
      "Described macOS feature capturing app events to surface relevant context subject to user controls."
    ],
    "agent-computer-use": [
      "Agent computer use",
      "activity",
      "An agent observes and interacts with an application or computer UI to obtain or verify context."
    ],
    "codex-chrome-extension": [
      "Codex Chrome extension",
      "implementation",
      "Browser integration described as a source of application context without commandeering existing tabs."
    ],
    "chatgpt-space": [
      "ChatGPT Space",
      "system",
      "Collaborative workspace for editable plans, runbooks, and artifacts shared with agents."
    ],
    "codex-ultra-fast": [
      "Codex ultra fast",
      "implementation",
      "Higher-cost faster response setting discussed for live iteration at the workshop."
    ],
    "feedback-cycle-time": [
      "Feedback cycle time",
      "metric",
      "Elapsed time between making a proposed change and getting evidence that guides the next change."
    ],
    "codex-code-review-tab": [
      "Codex Code Review tab",
      "implementation",
      "Interface for retrieving and reviewing GitHub pull requests."
    ],
    "chatgpt-sites": [
      "ChatGPT Sites",
      "system",
      "Website building and hosting surface discussed in the talk."
    ],
    "codex-dots": [
      "Codex dots",
      "implementation",
      "Assistant surface described for catching follow-ups and forwarding tasks."
    ],
    "codex-agents-api": [
      "Codex Agents API",
      "implementation",
      "Beta API described as embedding Codex sandbox, plugins, and tools in another product."
    ],
    "model-effort-routing": [
      "Model and effort routing",
      "method",
      "Choose models and reasoning settings based on task type and difficulty."
    ],
    "codex-voice": [
      "Codex voice mode",
      "implementation",
      "Voice interaction for issuing requests and navigating sessions."
    ],
    "daybreak": [
      "Daybreak",
      "implementation",
      "Application-security offering mentioned in the event."
    ],
    "snapshot-environment": [
      "Environment snapshot",
      "artifact",
      "Reusable state from which a fresh task environment can start."
    ],
    "ad-hoc-agent-host": [
      "Ad hoc agent host",
      "environment",
      "Locally improvised long-running infrastructure on spare machines or individual VPS instances."
    ],
    "github-pull-request": [
      "GitHub pull request",
      "artifact",
      "Reviewable proposal to merge a set of code changes in GitHub."
    ],
    "application-context": [
      "Application context",
      "artifact",
      "Evidence of what is visible or actionable in a user application."
    ],
    "application-security-review": [
      "Application security review",
      "task",
      "Assess an application for security flaws or unsafe conditions."
    ],
    "ad-hoc-host-maintenance": [
      "Ad hoc host maintenance burden",
      "problem",
      "Maintenance, scaling and disk burdens of improvised hosts used for long sessions."
    ]
  },
  "claims": [
    [
      "dominik-kundel",
      "performs",
      "multi-agent-orchestration",
      "reported",
      [
        "r01",
        "r02",
        "r25",
        "s01",
        "s02"
      ],
      {
        "scope": "Talk describes Codex workflows and product snapshot from roughly July to November 2026."
      }
    ],
    [
      "charlie-guo",
      "uses",
      "codex-voice",
      "reported",
      [
        "r02",
        "r20"
      ],
      {
        "operations": "Inspect reviews and Slack messages, open or pin threads, and direct app actions."
      }
    ],
    [
      "codex-local-cli",
      "uses",
      "codex-harness",
      "reported",
      [
        "r02",
        "r03",
        "s03"
      ]
    ],
    [
      "codex-cloud-v2",
      "instance_of",
      "agent-runtime",
      "description",
      [
        "r07",
        "r08",
        "s05"
      ],
      {
        "workload": "Long tasks; supports multiple GitHub repositories in the described environment."
      }
    ],
    [
      "codex-harness",
      "runs_in",
      "codex-cloud-v2",
      "reported",
      [
        "r02",
        "r08",
        "s03",
        "s05"
      ]
    ],
    [
      "codex-harness",
      "exposes",
      "codex-dots",
      "reported",
      [
        "r03",
        "r21"
      ],
      {
        "examples": "PR or merge-conflict checks, schedule conflicts, and forwarded Slack tasks; chat/voice/messaging expansion was forward-looking."
      }
    ],
    [
      "codex-harness",
      "exposes",
      "codex-agents-api",
      "reported",
      [
        "r03",
        "r25"
      ],
      {
        "status_at_talk": "Beta",
        "capabilities": "Embedding sandboxes, plugins, and tools."
      }
    ],
    [
      "codex-harness",
      "uses",
      "repository-context",
      "reported",
      [
        "r04",
        "s04"
      ],
      {
        "other_context": "Repositories, Slack, Google Drive and tools; enables less repetitive prompting."
      }
    ],
    [
      "codex-launch-workflow",
      "has_step",
      "launch-prepare-pr",
      "illustration",
      [
        "r05",
        "s07"
      ]
    ],
    [
      "codex-launch-workflow",
      "has_step",
      "launch-monitor-slack",
      "illustration",
      [
        "r05",
        "s07"
      ]
    ],
    [
      "codex-launch-workflow",
      "has_step",
      "launch-deploy",
      "illustration",
      [
        "r05",
        "s07"
      ]
    ],
    [
      "launch-prepare-pr",
      "produces",
      "github-pull-request",
      "illustration",
      [
        "r05",
        "s07"
      ]
    ],
    [
      "launch-prepare-pr",
      "precedes",
      "launch-monitor-slack",
      "illustration",
      [
        "r05",
        "s07"
      ],
      {
        "workflow": "codex-launch-workflow"
      }
    ],
    [
      "launch-monitor-slack",
      "precedes",
      "launch-deploy",
      "illustration",
      [
        "r05",
        "s07"
      ],
      {
        "workflow": "codex-launch-workflow",
        "condition": "Handle last-minute updates and a preview check-in before deployment."
      }
    ],
    [
      "dominik-kundel",
      "proposes",
      "agent-instruction-audit",
      "recommendation",
      [
        "r06"
      ],
      {
        "scope": "Re-test scaffolding when model capability improves; reinstate rules where actual failures persist."
      }
    ],
    [
      "ad-hoc-agent-host",
      "contributes_to",
      "ad-hoc-host-maintenance",
      "description",
      [
        "r07"
      ],
      {
        "issue": "Long tasks put pressure on maintenance, scaling, and available disk."
      }
    ],
    [
      "codex-cloud-v2",
      "uses",
      "snapshot-environment",
      "reported",
      [
        "r09",
        "s05"
      ],
      {
        "operations": "Background updates, restricted private access, workload identities and scoped secrets."
      }
    ],
    [
      "codex-cloud-v2",
      "supports",
      "repository-context",
      "reported",
      [
        "r08",
        "s05"
      ],
      {
        "condition": "One or several GitHub repositories, including cross-platform work."
      }
    ],
    [
      "codex-harness",
      "exposes",
      "codex-remote-control",
      "reported",
      [
        "r10",
        "s03",
        "s05"
      ]
    ],
    [
      "codex-local-cli",
      "exposes",
      "codex-voice",
      "reported",
      [
        "r10",
        "r20"
      ]
    ],
    [
      "daybreak",
      "addresses",
      "application-security-review",
      "reported",
      [
        "r11"
      ],
      {
        "scope": "Application security access mentioned at the workshop."
      }
    ],
    [
      "codex-harness",
      "uses",
      "repository-agent-rules",
      "recommendation",
      [
        "r12",
        "s10"
      ],
      {
        "artifact": "AGENTS.md and linters for repository-specific standards."
      }
    ],
    [
      "codex-harness",
      "uses",
      "agent-plugin",
      "reported",
      [
        "r12",
        "s04"
      ],
      {
        "scope": "External context and custom views or composer integrations."
      }
    ],
    [
      "agent-plugin",
      "contains",
      "model-context-protocol",
      "description",
      [
        "r12"
      ],
      {
        "role": "MCP servers alongside skills and resources."
      }
    ],
    [
      "appshot",
      "instance_of",
      "application-context",
      "reported",
      [
        "r13",
        "r14",
        "s08"
      ],
      {
        "capture": "Screenshot and accessibility-tree text/data, including offscreen content.",
        "scope": "Application context complements repository context."
      }
    ],
    [
      "agent-computer-use",
      "produces",
      "application-context",
      "reported",
      [
        "r13",
        "r15",
        "s08"
      ],
      {
        "scope": "Computer interaction provides observable application behavior, including simulator workflows."
      }
    ],
    [
      "codex-harness",
      "uses",
      "codex-computer-history",
      "reported",
      [
        "r13",
        "r16",
        "s04"
      ],
      {
        "controls": "Pause, clear recent history, or exclude apps and sites."
      }
    ],
    [
      "chatgpt-space",
      "supports",
      "agent-handoff",
      "reported",
      [
        "r17",
        "s09"
      ],
      {
        "artifact": "Living plan or runbook; human and agent editing, mentions and visualizations."
      }
    ],
    [
      "codex-ultra-fast",
      "mitigates",
      "feedback-cycle-time",
      "reported",
      [
        "r18",
        "s10",
        "s11"
      ],
      {
        "condition": "Interactive hot-reload creative loops; compiler-heavy and slow test jobs remain constrained by validation.",
        "scope": "Status and model names at the workshop."
      }
    ],
    [
      "codex-code-review-tab",
      "evaluates",
      "github-pull-request",
      "reported",
      [
        "r19"
      ],
      {
        "operation": "Launch a subagent review from the pull request view."
      }
    ],
    [
      "chatgpt-sites",
      "uses",
      "agent-plugin",
      "reported",
      [
        "r19"
      ],
      {
        "other_components": "D1 and R2, sign-in, remixing, and plugin integrations."
      }
    ],
    [
      "codex-harness",
      "applies",
      "model-effort-routing",
      "recommendation",
      [
        "r22",
        "r23",
        "r24",
        "s06"
      ],
      {
        "guidance": "Avoid maximum effort by default; delegate hard work or routine work to models suited for each role."
      }
    ],
    [
      "model-effort-routing",
      "supports",
      "domain-specialist-agent",
      "illustration",
      [
        "r24",
        "s06"
      ],
      {
        "example": "Pair independent web/mobile specialists coordinating shared changes."
      }
    ],
    [
      "codex-harness",
      "supports",
      "multi-agent-orchestration",
      "reported",
      [
        "r02",
        "r24",
        "r25",
        "s01",
        "s02",
        "s06"
      ],
      {
        "interfaces": "Paired agents and independently opened chats or threads."
      }
    ],
    [
      "codex-ultra-fast",
      "has_value",
      {
        "value": 8,
        "unit": "× speed",
        "datatype": "integer"
      },
      "reported",
      [
        "r18",
        "s11"
      ],
      {
        "baseline": "Default speed for cited models",
        "cost": "6× the standard cost",
        "scope": "As described at workshop date"
      }
    ],
    [
      "codex-chrome-extension",
      "produces",
      "application-context",
      "reported",
      [
        "r13",
        "r15",
        "s08"
      ],
      {
        "scope": "Browser integration described as preserving a user’s existing tabs."
      }
    ]
  ],
  "dispositions": {
    "s12": [
      "navigation",
      "Existing topic references."
    ],
    "s13": [
      "navigation",
      "Existing topic references."
    ],
    "s14": [
      "navigation",
      "Existing topic references."
    ],
    "s15": [
      "navigation",
      "Existing topic references."
    ]
  },
  "raw_sha256": "65e28b26c17ca0147366c5cc32c267547acac090ce54b8ad7e189cf1c02d5c7f",
  "summary_sha256": "ccc8d90247e64dcd7ce1930e3d83b79630f71cca6336b252f91662d2edb670a4"
}
-->
