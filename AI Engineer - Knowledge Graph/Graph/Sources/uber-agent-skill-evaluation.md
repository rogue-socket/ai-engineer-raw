---
type: kg-source
kg_id: uber-agent-skill-evaluation
document_key: "uber.com/in/en/blog/optimizing-ubers-agent-skills"
raw_sha256: c066f32199c29a738f4869a519b1193ec9fce59e0680847463312d18304f7559
summary_sha256: 407ffdefd5ef157081b47c52b51156513c16fb6c3c6a42169236f77c1258c14a
source_kind: article
tags: ["kg/source", "source/article", "topic/agent-skills", "topic/evaluation", "topic/context-engineering"]
source_url: "https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/"
published: "2026-11-24"
---
# How Uber Evals 1 Million Agent Skill Invocations a Month

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Raw note]] · [[AI Engineer - Structured/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Structured note]]

[Published source](https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber|Uber]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] · reported · [[#Evidence r02|r02]] ^a-9278d3aa6a1f
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] · reported · [[#Evidence r03|r03]] [[#Evidence r27|r27]] [[#Evidence s01|s01]] ^a-7850fc64d160
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skills-format|Open Agent Skills format]] · definition · [[#Evidence r04|r04]] ^a-90f6e8794743
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · description · scope = Discovery metadata first, body upon invocation, and resources only when necessary. · [[#Evidence r05|r05]] ^a-609c5eb84e00
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git|Git]] · reported · purpose = Source of truth for version, owner, review and history. · [[#Evidence r06|r06]] ^a-3d8fa6e916d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skills-config-layers|Uber additive skill configuration]] · description · tiers = Domain team-owned with CI and peer approval; Core platform-reviewed and tested; Always-on shared basics for new employees. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-18f281769734
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-aifx|Uber aifx CLI]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skills-config-layers|Uber additive skill configuration]] · description · order = ['company', 'team or program', 'repository', 'working directory', 'user', 'local override'] · clients = ['Claude Code', 'Codex', 'OpenCode', 'Uber internal'] · [[#Evidence r08|r08]] ^a-0bd976a5384d
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-aifx|Uber aifx CLI]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] · description · [[#Evidence r08|r08]] ^a-5307c4fa0626
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-find-skills|Uber find-skills]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skills-discovery-graph|Uber skill discovery context graph]] · description · signals = ['run counts', 'evaluations', 'quality score', 'peer adoption'] · [[#Evidence r09|r09]] ^a-28a10168c1fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-telemetry|Uber skill usage telemetry]] · description · mechanism = OpenTelemetry hooks at session or tool events. · data policy = Retain skill, version and invoker class. No prompt text or file contents. · [[#Evidence r10|r10]] ^a-d65ad64e63c0
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-telemetry|Uber skill usage telemetry]] · description · dashboard = Authors see twelve usage and quality measures. · [[#Evidence r10|r10]] ^a-dc853eebbd36
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-spec|Uber spec.md skill intent]] · description · [[#Evidence r11|r11]] ^a-0c6af4e66c9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · description · scope = Recompile prompt and test cases when model or harness changes while preserving intended outputs and prohibited actions. · [[#Evidence r11|r11]] ^a-7be4e23aaaf6
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-smell-linter|Uber skill code-smell linter]] · description · checks = ['one objective per step', 'concrete action and outcome validation', 'specific recovery table'] · [[#Evidence r12|r12]] ^a-9dde368ce50f
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-trajectory-evaluation|Agent trajectory evaluation]] · description · [[#Evidence r13|r13]] ^a-f41b05512a9c
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-cleanroom|Uber clean-room skill testing]] · description · discovered = Hidden local paths, caches and OS-tool assumptions. · [[#Evidence r14|r14]] ^a-cc05d6df705b
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-sensitivity|Skill evaluation sensitivity]] · description · scope = Imperfect scores can be informative. Ground model judges in fresh author annotations. · [[#Evidence r15|r15]] ^a-bfdbf2b8e5c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-warehouse-skill-ablation|Uber warehouse skill ablation]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · reported · controls = Blind judge with variance band; can ablate parts or words as well as entire skills. · [[#Evidence r16|r16]] [[#Evidence r17|r17]] ^a-ec7eb3048c98
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-invocation-cost|Uber cost per skill invocation]] · description · [[#Evidence r18|r18]] ^a-9981af5b2f75
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-invocation-cost|Uber cost per skill invocation]] · description · calculation = Subtract pre-call from post-call session totals and aggregate daily; include skill loading, follow-on turns and nested calls. · [[#Evidence r18|r18]] ^a-fc6afca0b379
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-tracing-worker-change|Uber tracing worker cost comparison]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · reported · scope = Keep large tool results in cheaper worker context and return bounded summary. · [[#Evidence r19|r19]] ^a-e09a4bc3fa8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-search-script-load-case|Uber search skill preloading example]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · reported · scope = Run a necessary small script at skill load to avoid a model turn. · [[#Evidence r19|r19]] ^a-1876cf202278
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-background-polling-case|Uber background polling cost example]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] · reported · scope = Delegate poll and notification turns to background agent. · [[#Evidence r19|r19]] ^a-a6ef6052cbf3
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-gateway-code-mode|Uber gateway Code Mode]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/code-mode|Code mode for tool orchestration]] · reported · inspiration = Cloudflare Code Mode. · mechanism = Deterministic utility scripts call tools via a managed gateway and return slices of outputs. · [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-465b4ce42648
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-gateway-code-mode|Uber gateway Code Mode]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · reported · result = Avoid loading the full catalog for fixed query, message, code search and other deterministic workflows. · [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-df8cc0884aa8
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-mcp-install-policy|Uber skill-pack MCP install restriction]] · reported · [[#Evidence r21|r21]] ^a-a6d40213b7f0
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-log-papercut|Uber log-papercut skill]] · description · [[#Evidence r22|r22]] ^a-7d94b446fe59
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-log|Record structured friction]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-log-papercut|Uber log-papercut skill]] · description · [[#Evidence r22|r22]] ^a-111950798e3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] · description · [[#Evidence r23|r23]] ^a-6274a51d0f5b
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-approve|Approve and publish validated fix]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · description · scope = The article describes two human decision points and leaves approval as one role in the loop. · [[#Evidence r23|r23]] ^a-b68f1dfcca37
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-fawkes|Uber Fawkes]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · description · signals = Acceptance, comments and iteration by human reviewers. Rejected or blocked PRs re-enter evals. · [[#Evidence r24|r24]] ^a-57e7f0ab2968
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] · proposal · next = ['skill canaries and A/B testing', 'per-model compilation', 'trace indexing', 'proactive recommendations', 'unified task router'] · [[#Evidence r25|r25]] ^a-2c1934345914
- [[AI Engineer - Knowledge Graph/Graph/Entities/andrew-mager|Andrew Mager]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] · reported · [[#Evidence r02|r02]] ^a-59c373da4cc0
- [[AI Engineer - Knowledge Graph/Graph/Entities/jason-varbedain|Jason Varbedain]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] · reported · [[#Evidence r02|r02]] ^a-b3acabd0d3a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/uday-kiran-medisetty|Uday Kiran Medisetty]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] · reported · [[#Evidence r02|r02]] ^a-1dd86f770c6c
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-log|Record structured friction]] · description · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-5996c88093a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] · description · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-5eb477535ea7
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-repair|Apply targeted fix]] · description · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-7476d70175b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] · description · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-1913b4a42257
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-approve|Approve and publish validated fix]] · description · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-a554611b0314
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-log|Record structured friction]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-54a0230175df
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-repair|Apply targeted fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-715e298d7340
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-repair|Apply targeted fix]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-ea78e36686de
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-approve|Approve and publish validated fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · condition = Revised behavior satisfies evaluation and review. · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-15b92401cf83
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · condition = Evaluation or review exposes further issues. · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-87a5168c9136
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has value** 1 skills · reported · metric = catalog size · date = 2025-10 · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-dab1eba2f8c9
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has value** 5000 skills · reported · metric = catalog size · comparison = more than · window = a year later · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-eddb17b2d0a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has value** 1000000 invocations per month · reported · metric = volume · comparison = more than · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-df5f9f35cfa0
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has value** 100 tokens · reported · metric = approximate discovery metadata per skill · approximate = True · [[#Evidence r05|r05]] ^a-a202091a6ad8
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has value** 500 lines · reported · metric = skill body size guideline · comparison = under · [[#Evidence r05|r05]] ^a-1dc936714d8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has value** 100 skills · reported · metric = always-on set · approximate = True · [[#Evidence r07|r07]] ^a-857e1b315c2b
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] **has value** 5 percent of suite · reported · metric = golden cases · approximate = True · [[#Evidence r13|r13]] ^a-082dc2579ec2
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] **has value** 80 percent of suite · reported · metric = real prompts with trajectory rating · approximate = True · [[#Evidence r13|r13]] ^a-30b92549cc8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] **has value** 15 percent of suite · reported · metric = author-evaluated · approximate = True · [[#Evidence r13|r13]] ^a-1f7eb1a5f15b
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-warehouse-skill-ablation|Uber warehouse skill ablation]] **has value** 13 percent more · reported · metric = tool calls from baseline · baseline = No warehouse-query skill versus equipped runs. · [[#Evidence r17|r17]] ^a-6187340b6558
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-warehouse-skill-ablation|Uber warehouse skill ablation]] **has value** 6 times as many · reported · metric = baseline tool errors · baseline = No warehouse-query skill versus equipped runs. · [[#Evidence r17|r17]] ^a-38e1bff04846
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-warehouse-skill-ablation|Uber warehouse skill ablation]] **has value** 31 percent longer · reported · metric = baseline task duration · baseline = No warehouse-query skill versus equipped runs. · [[#Evidence r17|r17]] ^a-5d4ab82abc16
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-warehouse-skill-ablation|Uber warehouse skill ablation]] **has value** 87 percent of blind comparisons · reported · metric = losses by baseline · baseline = No warehouse-query skill versus equipped runs. · [[#Evidence r17|r17]] ^a-9b96bf6e7776
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-tracing-worker-change|Uber tracing worker cost comparison]] **has value** 46 percent reduction · reported · metric = cost per invocation · [[#Evidence r19|r19]] ^a-d505432f0f9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-search-script-load-case|Uber search skill preloading example]] **has value** 4 model turns · reported · metric = previous turns · [[#Evidence r19|r19]] ^a-6f5c7a44f7fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-search-script-load-case|Uber search skill preloading example]] **has value** 3 model turns · reported · metric = new turns · [[#Evidence r19|r19]] ^a-90729fe6192b
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-search-script-load-case|Uber search skill preloading example]] **has value** 32 percent reduction · reported · metric = mean cost · [[#Evidence r19|r19]] ^a-3e4ef890fb85
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-background-polling-case|Uber background polling cost example]] **has value** 20 sessions · reported · metric = highest-spend sessions inspected · [[#Evidence r19|r19]] ^a-185cb08569cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-background-polling-case|Uber background polling cost example]] **has value** 33.3 percent of spend · reported · metric = polling and notification share · approximate = True · original = about one third · [[#Evidence r19|r19]] ^a-a5fb55abc744
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-gateway-code-mode|Uber gateway Code Mode]] **has value** 50000 tokens · reported · metric = earlier MCP context overhead · scope = Example of 100+ installed tools in Uber's earlier setup. · bound = lower · [[#Evidence r20|r20]] ^a-c0d6c8f56ab8
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-gateway-code-mode|Uber gateway Code Mode]] **has value** 70000 tokens · reported · metric = earlier MCP context overhead · scope = Example of 100+ installed tools in Uber's earlier setup. · bound = upper · [[#Evidence r20|r20]] ^a-299245741332
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-resolution-results|Uber papercut resolution observations]] · reported · example defect types = ['shared temporary state', 'time-unit mismatch', 'incorrect defaults', 'unbounded retry'] · [[#Evidence r23|r23]] ^a-6cc2ea711ab3

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-9278d3aa6a1f|a-9278d3aa6a1f]] [[#^a-59c373da4cc0|a-59c373da4cc0]] [[#^a-b3acabd0d3a8|a-b3acabd0d3a8]] [[#^a-1dd86f770c6c|a-1dd86f770c6c]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-7850fc64d160|a-7850fc64d160]] [[#^a-dab1eba2f8c9|a-dab1eba2f8c9]] [[#^a-eddb17b2d0a4|a-eddb17b2d0a4]] [[#^a-df5f9f35cfa0|a-df5f9f35cfa0]]
- r04 · Raw 11–11 · 1. What a Skill Is & How It Loads · [[#Evidence r04|evidence]] for [[#^a-90f6e8794743|a-90f6e8794743]]
- r05 · Raw 13–13 · 1. What a Skill Is & How It Loads · [[#Evidence r05|evidence]] for [[#^a-609c5eb84e00|a-609c5eb84e00]] [[#^a-a202091a6ad8|a-a202091a6ad8]] [[#^a-1dc936714d8d|a-1dc936714d8d]]
- r06 · Raw 18–18 · 2. Engineering Setups: Distribution Across Every Agent · [[#Evidence r06|evidence]] for [[#^a-3d8fa6e916d5|a-3d8fa6e916d5]]
- r07 · Raw 20–20 · 2. Engineering Setups: Distribution Across Every Agent · [[#Evidence r07|evidence]] for [[#^a-18f281769734|a-18f281769734]] [[#^a-857e1b315c2b|a-857e1b315c2b]]
- r08 · Raw 22–22 · 2. Engineering Setups: Distribution Across Every Agent · [[#Evidence r08|evidence]] for [[#^a-18f281769734|a-18f281769734]] [[#^a-0bd976a5384d|a-0bd976a5384d]] [[#^a-5307c4fa0626|a-5307c4fa0626]]
- r09 · Raw 24–24 · 2. Engineering Setups: Distribution Across Every Agent · [[#Evidence r09|evidence]] for [[#^a-28a10168c1fe|a-28a10168c1fe]]
- r10 · Raw 26–26 · 2. Engineering Setups: Distribution Across Every Agent · [[#Evidence r10|evidence]] for [[#^a-d65ad64e63c0|a-d65ad64e63c0]] [[#^a-dc853eebbd36|a-dc853eebbd36]]
- r11 · Raw 31–31 · 3. Prompting & Skills: Spec-First Authoring and a Code-Smell Linter · [[#Evidence r11|evidence]] for [[#^a-0c6af4e66c9d|a-0c6af4e66c9d]] [[#^a-7be4e23aaaf6|a-7be4e23aaaf6]]
- r12 · Raw 33–33 · 3. Prompting & Skills: Spec-First Authoring and a Code-Smell Linter · [[#Evidence r12|evidence]] for [[#^a-9dde368ce50f|a-9dde368ce50f]]
- r13 · Raw 38–38 · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · [[#Evidence r13|evidence]] for [[#^a-f41b05512a9c|a-f41b05512a9c]] [[#^a-082dc2579ec2|a-082dc2579ec2]] [[#^a-30b92549cc8d|a-30b92549cc8d]] [[#^a-1f7eb1a5f15b|a-1f7eb1a5f15b]]
- r14 · Raw 40–40 · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · [[#Evidence r14|evidence]] for [[#^a-cc05d6df705b|a-cc05d6df705b]]
- r15 · Raw 42–42 · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · [[#Evidence r15|evidence]] for [[#^a-bfdbf2b8e5c3|a-bfdbf2b8e5c3]]
- r16 · Raw 44–44 · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · [[#Evidence r16|evidence]] for [[#^a-ec7eb3048c98|a-ec7eb3048c98]]
- r17 · Raw 46–46 · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · [[#Evidence r17|evidence]] for [[#^a-ec7eb3048c98|a-ec7eb3048c98]] [[#^a-6187340b6558|a-6187340b6558]] [[#^a-38e1bff04846|a-38e1bff04846]] [[#^a-5d4ab82abc16|a-5d4ab82abc16]] [[#^a-9b96bf6e7776|a-9b96bf6e7776]]
- r18 · Raw 51–51 · 5. Cost Engineering: Measuring and Reducing What a Skill Spends · [[#Evidence r18|evidence]] for [[#^a-9981af5b2f75|a-9981af5b2f75]] [[#^a-fc6afca0b379|a-fc6afca0b379]]
- r19 · Raw 53–53 · 5. Cost Engineering: Measuring and Reducing What a Skill Spends · [[#Evidence r19|evidence]] for [[#^a-e09a4bc3fa8d|a-e09a4bc3fa8d]] [[#^a-1876cf202278|a-1876cf202278]] [[#^a-a6ef6052cbf3|a-a6ef6052cbf3]] [[#^a-465b4ce42648|a-465b4ce42648]] [[#^a-d505432f0f9d|a-d505432f0f9d]] [[#^a-6f5c7a44f7fb|a-6f5c7a44f7fb]] [[#^a-90729fe6192b|a-90729fe6192b]] [[#^a-3e4ef890fb85|a-3e4ef890fb85]] [[#^a-185cb08569cb|a-185cb08569cb]] [[#^a-a5fb55abc744|a-a5fb55abc744]]
- r20 · Raw 58–58 · 6. Code Mode: Use Code Over LLMs When You Can · [[#Evidence r20|evidence]] for [[#^a-465b4ce42648|a-465b4ce42648]] [[#^a-df8cc0884aa8|a-df8cc0884aa8]] [[#^a-c0d6c8f56ab8|a-c0d6c8f56ab8]] [[#^a-299245741332|a-299245741332]]
- r21 · Raw 60–60 · 6. Code Mode: Use Code Over LLMs When You Can · [[#Evidence r21|evidence]] for [[#^a-465b4ce42648|a-465b4ce42648]] [[#^a-df8cc0884aa8|a-df8cc0884aa8]] [[#^a-a6d40213b7f0|a-a6d40213b7f0]]
- r22 · Raw 65–65 · 7. Continuous Improvement: Agents Filing Their Own Bugs · [[#Evidence r22|evidence]] for [[#^a-7d94b446fe59|a-7d94b446fe59]] [[#^a-111950798e3c|a-111950798e3c]] [[#^a-5996c88093a7|a-5996c88093a7]] [[#^a-5eb477535ea7|a-5eb477535ea7]] [[#^a-7476d70175b9|a-7476d70175b9]] [[#^a-1913b4a42257|a-1913b4a42257]] [[#^a-a554611b0314|a-a554611b0314]] [[#^a-54a0230175df|a-54a0230175df]] [[#^a-715e298d7340|a-715e298d7340]] [[#^a-ea78e36686de|a-ea78e36686de]] [[#^a-15b92401cf83|a-15b92401cf83]] [[#^a-87a5168c9136|a-87a5168c9136]]
- r23 · Raw 67–67 · 7. Continuous Improvement: Agents Filing Their Own Bugs · [[#Evidence r23|evidence]] for [[#^a-6274a51d0f5b|a-6274a51d0f5b]] [[#^a-b68f1dfcca37|a-b68f1dfcca37]] [[#^a-5996c88093a7|a-5996c88093a7]] [[#^a-5eb477535ea7|a-5eb477535ea7]] [[#^a-7476d70175b9|a-7476d70175b9]] [[#^a-1913b4a42257|a-1913b4a42257]] [[#^a-a554611b0314|a-a554611b0314]] [[#^a-54a0230175df|a-54a0230175df]] [[#^a-715e298d7340|a-715e298d7340]] [[#^a-ea78e36686de|a-ea78e36686de]] [[#^a-15b92401cf83|a-15b92401cf83]] [[#^a-87a5168c9136|a-87a5168c9136]] [[#^a-6cc2ea711ab3|a-6cc2ea711ab3]]
- r24 · Raw 69–69 · 7. Continuous Improvement: Agents Filing Their Own Bugs · [[#Evidence r24|evidence]] for [[#^a-57e7f0ab2968|a-57e7f0ab2968]]
- r25 · Raw 74–74 · 8. What's Next · [[#Evidence r25|evidence]] for [[#^a-2c1934345914|a-2c1934345914]]
- r26 · Raw 77–77 · 8. What's Next · metadata · Vault classification and direct source link.
- r27 · Raw 79–79 · 8. What's Next · [[#Evidence r27|evidence]] for [[#^a-7850fc64d160|a-7850fc64d160]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-7850fc64d160|a-7850fc64d160]] [[#^a-dab1eba2f8c9|a-dab1eba2f8c9]] [[#^a-eddb17b2d0a4|a-eddb17b2d0a4]] [[#^a-df5f9f35cfa0|a-df5f9f35cfa0]]
- s02 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 21–21 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 22–22 · Topics covered · navigation · Section labels and topic links.
- s07 · Structured 23–23 · Topics covered · navigation · Section labels and topic links.
- s08 · Structured 24–24 · Topics covered · navigation · Section labels and topic links.
- s09 · Structured 25–25 · Topics covered · navigation · Section labels and topic links.
- s10 · Structured 29–29 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber** (`[https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/](https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/)`), published on **2026-11-24** on Uber's Engineering blog, focusing on engineering setups, prompting/skills, harnesses/scaffolding, and verification/evaluation at enterprise scale.

### Evidence r03

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · High-Level Overview · lines 7–7

> Three Uber engineers—**Andrew Mager** (Staff Engineer, Frontier Tech Labs), **Jason Varbedain** (Sr Staff Engineer, Mobility Applied AI), and **Uday Kiran Medisetty** (VP, Distinguished Engineer)—detail how Uber scaled its internal "agent skills" marketplace from 1 skill (October 2025) to more than 5,000 in a year, with agents invoking skills over **1 million times a month**. The post covers how skills are packaged, distributed across every agent surface via a unified CLI (`aifx`), measured for cost and quality, systematically evaluated and ablated, and continuously improved through agents that file their own "papercut" bug reports.

### Evidence r04

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 1. What a Skill Is & How It Loads · lines 11–11

> - **A skill packages one workflow:** Defined as "the atomic unit of the enterprise," a skill is a directory with a `SKILL.md` (name, description, instructions) plus optional scripts/reference files, following the open **Agent Skills** specification (*"What Is a Skill"*).

### Evidence r05

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 1. What a Skill Is & How It Loads · lines 13–13

> - **Three-stage lazy loading keeps thousands of skills cheap:** The name+description (~100 tokens) is always loaded so the agent can decide relevance; the body (kept under 500 lines) loads only when the skill runs; scripts/references load only when the specific step needs them (*"What Is a Skill"*).

### Evidence r06

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 2. Engineering Setups: Distribution Across Every Agent · lines 18–18

> - **Git as the single source of truth:** Skills live in a Git repository because version control already gives each skill an owner, review, and history (*"Distributing Skills"*).

### Evidence r07

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 2. Engineering Setups: Distribution Across Every Agent · lines 20–20

> - **Three-tier marketplace (Domain / Core / Always-on):** Any team can publish to its own **Domain** area after one peer review + CI check; widely used skills graduate to **Core** (platform-team reviewed, tested, maintained); ~100 broadly useful skills are **Always-on** for every new employee from day one, covering PRs, code review, tool access, data analysis, and chat (*"Organizing the Madness: Always-On, Core, and Domain"*).

### Evidence r08

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 2. Engineering Setups: Distribution Across Every Agent · lines 22–22

> - **`aifx`: one CLI, one config, every agent:** Because Claude Code, Codex, OpenCode, and Uber's internal agent each define/install skills differently, `aifx` abstracts skill management, MCP calls, and observability across all of them (`aifx plugin add data-analyst`, `aifx skill add analyze`), merging six configuration layers (company → team/program → repository → working directory → user → local override) where later layers only add, never remove—so an engineer keeps the same skills switching between agents, and a repo can mandate plugins for everyone working in it (*"One Install for Every Agent"*).

### Evidence r09

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 2. Engineering Setups: Distribution Across Every Agent · lines 24–24

> - **Discovery via a context graph:** A `find-skills` skill locates and downloads the right skill for a given workflow, backed by run counts, evals, and a computed skill quality score, letting any employee ask "give me the skills my peers are using that I'm not" (*"Skill Discovery"*).

### Evidence r10

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 2. Engineering Setups: Distribution Across Every Agent · lines 26–26

> - **Usage telemetry via OpenTelemetry hooks:** Every session-start/tool-call event records the skill, its version, and whether the agent or the user invoked it—carrying no prompt text or file contents—feeding 12 computed measures per skill (users, retention, cost, latency, errors) shown to authors in **Skill Workshop** (*"Measuring Skill Usage"*).

### Evidence r11

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 3. Prompting & Skills: Spec-First Authoring and a Code-Smell Linter · lines 31–31

> - **Spec before `SKILL.md`:** A `spec.md` captures intent—goal, outputs, required/forbidden tool actions, target agents/models—independent of implementation, so **Skill Workshop** can compile (and recompile) the actual `SKILL.md` and its test prompts whenever a model or harness changes, keeping the skill's intent stable while the underlying prompt/harness churns (*"Skill Workshop"*).

### Evidence r12

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 3. Prompting & Skills: Spec-First Authoring and a Code-Smell Linter · lines 33–33

> - **A linter for skill "code smell":** Distilled from internal experience, research papers, and model prompting guides into pass/fail checks—e.g., numbered steps with one objective each and a soft-verification method, each step pairing a concrete command with a result check before proceeding, and a mandatory error-recovery table of failure→fix pairs ("try again" doesn't count) (*"Skill Code Smell Distilled Into a Linter"*).

### Evidence r13

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · lines 38–38

> - **Eval suite composition:** ~5% golden cases (fixed input/expected output with tool mocks), ~80% real prompts graded on **trajectory** (did the agent use the right skills/tools in the right order, independent of outcome), and ~15% judged directly by the skill's author (*"Evals"*).

### Evidence r14

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · lines 40–40

> - **Three clean-room test environments:** Evals run in Minion (background agent platform), AES (managed agent sandbox), and devpods (remote dev machines)—deliberately not the author's laptop, which surfaced hidden dependencies on local file paths, cached documents, or OS tooling ("it works on my machine," remotely falsified) (*"Evals"*).

### Evidence r15

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · lines 42–42

> - **Imperfect pass rates can be healthier than 100%:** With non-deterministic LLMs, evals passing 70–90% of runs can be more informative than ones passing 100%, since a perfect pass rate often means the eval isn't sensitive enough to catch meaningful answer changes; LLM-as-judge works best grounded in a human-annotated set that authors build and refresh (*"Evals"*).

### Evidence r16

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · lines 44–44

> - **Ablation testing ("less is sometimes more"):** Real prompts are replayed with and without a skill (or with only parts of it), and a blind judge picks the better answer, inside a noise band representing natural run-to-run variance. Skills mostly won when they gave the agent something it couldn't otherwise find or do easily (internal docs, warehouse query access)—and as models improve, extra words in a skill can start to *hurt* rather than help, so word-level ablation gets tested too (*"Less Is Sometimes More: Ablation"*).

### Evidence r17

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 4. Harnesses & Verification: Evals, Ablation, and Cost Control · lines 46–46

> - **Concrete efficiency delta:** In one ablation of a warehouse-query skill, sessions *without* the skill made 13% more tool calls, hit 6x more tool errors, took 31% longer, and lost 87% of blind comparisons to the skill-equipped run (*"Skill Efficiency"*).

### Evidence r18

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 5. Cost Engineering: Measuring and Reducing What a Skill Spends · lines 51–51

> - **Cost-per-invocation measurement:** Agents report a running session-cost total; subtracting the pre-call total from the post-call total isolates a given skill invocation's cost (including the model reading the skill, follow-on turns, and any nested tool calls), aggregated daily per skill (*"How We Measure the Cost of a Skill"*).

### Evidence r19

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 5. Cost Engineering: Measuring and Reducing What a Skill Spends · lines 53–53

> - **Four concrete cost-reduction levers:** (1) **Code over LLMs** for steps that never vary, via Code Mode (below); (2) **dispatch to a cheaper-model subagent worker**, keeping large tool results in the worker's context and returning only a bounded summary—cutting one tracing skill's cost per invocation by **46%**; (3) **run the script at skill-load time** when the result is small and always needed, collapsing a model turn (one search skill went 4→3 turns, mean cost down **32%**); (4) **move polling out of the main session**—notification/polling turns were ~⅓ of spend across the 20 highest-spend sessions, so PR-monitoring polling moved to a background agent on a cheaper model (*"The Levers We've Used to Reduce the Cost of a Skill"*).

### Evidence r20

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 6. Code Mode: Use Code Over LLMs When You Can · lines 58–58

> - **The MCP tool-loading tax:** A default MCP install loads every tool's full description into every call; with 100+ tools that alone cost 50,000–70,000 tokens before the user typed anything, for flows (run a query and read it, send a Slack message, search code, send email) where the agent only ever wanted the final result (*"Code Mode: Use Code Over LLMs When You Can"*).

### Evidence r21

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 6. Code Mode: Use Code Over LLMs When You Can · lines 60–60

> - **Moving deterministic flows into scripts:** Inspired by Cloudflare's Code Mode, Uber moved these flows into utility scripts that call tools through their internal gateway, avoiding tool-definition preloading and letting the agent read only the parts of a result it needed—improving success rate, latency, and cost on their most-used flows. These code-mode scripts became shared packages other skills depend on by name, and `.mcp.json` tool-server installs are now blocked inside skills/plugins entirely (*"Code Mode: Use Code Over LLMs When You Can"*).

### Evidence r22

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 7. Continuous Improvement: Agents Filing Their Own Bugs · lines 65–65

> - **"Papercuts":** An always-on `log-papercut` skill lets any agent file a structured report the moment it hits friction—a flag the help text lists but the tool rejects, a command that exits 0 on failure, a query that silently returns nothing—without being asked to. This also helps the *current* session, since the agent can look up how others worked around the same issue, not just future ones (*"Problem Discovery"*).

### Evidence r23

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 7. Continuous Improvement: Agents Filing Their Own Bugs · lines 67–67

> - **The papercut loop:** Reports are grouped, triaged, root-caused, fixed, evaluated, and approved, with humans acting at only two points in the loop; thousands of papercuts were filed in three months, with hundreds fixed. Concrete bugs caught this way: a PR skill writing commit messages to a shared temp file (corrupting concurrent sessions' PRs), a deployment skill passing epoch seconds where an API expected milliseconds, a config-lookup skill silently returning the wrong property for a missing key, and a PR skill looping on 404s waiting for CI checks on a repo with no CI (*"Problem Resolution"*).

### Evidence r24

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 7. Continuous Improvement: Agents Filing Their Own Bugs · lines 69–69

> - **Human signal as a backstop:** Independent of agent self-reporting, human reviewers on Uber's **Fawkes** automatic software-maintenance factory grade whether agent-opened PRs get accepted, commented on, or iterated—feeding rejected/blocked PRs back into the eval set across many domains and agent platforms (*"Human Signals"*).

### Evidence r25

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 8. What's Next · lines 74–74

> - Uber is moving toward **A/B testing skills** (including canarying changes to important ones), **per-model skill compiling** (since different model families respond better to different `SKILL.md` phrasing/length), **systematic trace collection and indexing** of skill runs, proactive **skill recommendations** to users, and a unified **task router** that sends any request to the right agent, skills, and context (*"What's Next?"*).

### Evidence r27

[[AI Engineer - Raw/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · 8. What's Next · lines 79–79

> This article directly covers Uber's enterprise-scale agent-skills platform: how skills are packaged, distributed across every coding/chat agent via `aifx`, evaluated and ablated for quality, measured and reduced for cost (including Code Mode), and continuously improved through agent-filed "papercut" bug reports.

### Evidence s01

[[AI Engineer - Structured/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|Source note]] · Overview · lines 14–14

> Three Uber engineers—**Andrew Mager** (Staff Engineer, Frontier Tech Labs), **Jason Varbedain** (Sr Staff Engineer, Mobility Applied AI), and **Uday Kiran Medisetty** (VP, Distinguished Engineer)—detail how Uber scaled its internal "agent skills" marketplace from 1 skill (October 2025) to more than 5,000 in a year, with agents invoking skills over **1 million times a month**. The post covers how skills are packaged, distributed across every agent surface via a unified CLI (`aifx`), measured for cost and quality, systematically evaluated and ablated, and continuously improved through agents that file their own "papercut" bug reports.

<!-- kg-data
{
  "id": "uber-agent-skill-evaluation",
  "raw": "How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber.md",
  "title": "How Uber Evals 1 Million Agent Skill Invocations a Month",
  "source_kind": "article",
  "url": "https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/",
  "published": "2026-11-24",
  "entities": {
    "uber": [
      "Uber",
      "organization",
      "Company operating an internal skills marketplace across assistant products."
    ],
    "uber-agent-skills-article": [
      "How Uber Evals 1 Million Agent Skill Invocations a Month",
      "artifact",
      "Uber engineering article about skills authoring, distribution, testing and operations."
    ],
    "uber-skill-marketplace": [
      "Uber agent skill marketplace",
      "system",
      "Multi-tier enterprise catalog of reviewed skills with versioning, discovery, installation and telemetry."
    ],
    "agent-skills-format": [
      "Open Agent Skills format",
      "artifact",
      "Portable skill directory and SKILL.md metadata and instruction format."
    ],
    "uber-aifx": [
      "Uber aifx CLI",
      "implementation",
      "Common CLI for skill distribution, MCP calls and observability across Uber's agent runtimes."
    ],
    "uber-skills-config-layers": [
      "Uber additive skill configuration",
      "rule",
      "Merge company, team/program, repository, working directory, user and local settings additively."
    ],
    "uber-skills-discovery-graph": [
      "Uber skill discovery context graph",
      "system",
      "Indexes workflow relationships and skill usage, evaluation, and quality signals for skill selection."
    ],
    "uber-find-skills": [
      "Uber find-skills",
      "implementation",
      "Discovers and installs skills matching a workflow and peer usage."
    ],
    "uber-skill-telemetry": [
      "Uber skill usage telemetry",
      "artifact",
      "Versioned operator and agent invocation records without prompt or file contents."
    ],
    "uber-skill-workshop": [
      "Uber Skill Workshop",
      "implementation",
      "Tool compiles skill implementations and evaluations from intent and shows per-skill usage measures."
    ],
    "uber-skill-spec": [
      "Uber spec.md skill intent",
      "artifact",
      "Independent statement of goal, expected outputs, action permissions and target model or agent."
    ],
    "uber-skill-smell-linter": [
      "Uber skill code-smell linter",
      "implementation",
      "Check imperative steps, expected outcomes, and concrete recovery instructions."
    ],
    "uber-skill-eval-suite": [
      "Uber skill evaluation suite",
      "method",
      "Assess deterministic golden checks, real-world trajectories and author judgment in several environments."
    ],
    "uber-skill-cleanroom": [
      "Uber clean-room skill testing",
      "environment",
      "Skill tests run in Minion, AES and devpods to detect hidden machine-specific dependencies."
    ],
    "uber-skill-eval-sensitivity": [
      "Skill evaluation sensitivity",
      "metric",
      "Ability of skill tests to expose meaningful variation and failure instead of always passing."
    ],
    "uber-warehouse-skill-ablation": [
      "Uber warehouse skill ablation",
      "experiment",
      "Blind baseline-versus-enabled comparison for a warehouse query skill."
    ],
    "uber-skill-invocation-cost": [
      "Uber cost per skill invocation",
      "metric",
      "Difference between session totals before and after a call, including nested work."
    ],
    "uber-tracing-worker-change": [
      "Uber tracing worker cost comparison",
      "experiment",
      "Move expensive trace processing to cheaper worker and return a bounded answer."
    ],
    "uber-search-script-load-case": [
      "Uber search skill preloading example",
      "experiment",
      "Precompute small necessary script result at load time and avoid one model turn."
    ],
    "uber-background-polling-case": [
      "Uber background polling cost example",
      "experiment",
      "Move recurring PR state polling out of a high-cost main agent session."
    ],
    "uber-gateway-code-mode": [
      "Uber gateway Code Mode",
      "implementation",
      "Shared deterministic utilities call a governed gateway and return needed output without exposing every tool definition."
    ],
    "uber-skill-mcp-install-policy": [
      "Uber skill-pack MCP install restriction",
      "rule",
      "Prohibit adjacent MCP server installs in skills and plugins; use shared gateway scripts instead."
    ],
    "uber-log-papercut": [
      "Uber log-papercut skill",
      "implementation",
      "Always-available tool for filing task friction and retrieving current workarounds."
    ],
    "uber-fawkes": [
      "Uber Fawkes",
      "implementation",
      "Automated maintenance factory supplying independent human review signals."
    ],
    "uber-papercut-feedback-loop": [
      "Uber papercut feedback loop",
      "process",
      "Use agent observations and human PR review to prioritize, fix and retest recurring skill friction."
    ],
    "uber-papercut-log": [
      "Record structured friction",
      "step",
      "Capture a surprising failure and look up existing workarounds."
    ],
    "uber-papercut-triage": [
      "Group and triage skill reports",
      "step",
      "Select an actionable cluster and find its root cause."
    ],
    "uber-papercut-repair": [
      "Apply targeted fix",
      "step",
      "Repair the skill or underlying utility where evidence supports a change."
    ],
    "uber-papercut-eval": [
      "Evaluate revised skill",
      "step",
      "Run tests and review behavior in known failing cases."
    ],
    "uber-papercut-approve": [
      "Approve and publish validated fix",
      "step",
      "Maintain approval for a tested improvement."
    ],
    "andrew-mager": [
      "Andrew Mager",
      "person",
      "Listed co-author of How Uber Evals 1 Million Agent Skill Invocations a Month."
    ],
    "jason-varbedain": [
      "Jason Varbedain",
      "person",
      "Listed co-author of How Uber Evals 1 Million Agent Skill Invocations a Month."
    ],
    "uday-kiran-medisetty": [
      "Uday Kiran Medisetty",
      "person",
      "Listed co-author of How Uber Evals 1 Million Agent Skill Invocations a Month."
    ],
    "uber-papercut-resolution-results": [
      "Uber papercut resolution observations",
      "result",
      "Thousands of reports and hundreds of fixes reported for the first three months."
    ]
  },
  "claims": [
    [
      "uber",
      "publishes",
      "uber-agent-skills-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "uber-agent-skills-article",
      "uses",
      "uber-skill-marketplace",
      "reported",
      [
        "r03",
        "r27",
        "s01"
      ]
    ],
    [
      "uber-skill-marketplace",
      "applies",
      "agent-skills-format",
      "definition",
      [
        "r04"
      ]
    ],
    [
      "uber-skill-marketplace",
      "applies",
      "agent-skill-progressive-disclosure",
      "description",
      [
        "r05"
      ],
      {
        "scope": "Discovery metadata first, body upon invocation, and resources only when necessary."
      }
    ],
    [
      "uber-skill-marketplace",
      "uses",
      "git",
      "reported",
      [
        "r06"
      ],
      {
        "purpose": "Source of truth for version, owner, review and history."
      }
    ],
    [
      "uber-skill-marketplace",
      "has_constraint",
      "uber-skills-config-layers",
      "description",
      [
        "r07",
        "r08"
      ],
      {
        "tiers": "Domain team-owned with CI and peer approval; Core platform-reviewed and tested; Always-on shared basics for new employees."
      }
    ],
    [
      "uber-aifx",
      "enforces",
      "uber-skills-config-layers",
      "description",
      [
        "r08"
      ],
      {
        "order": [
          "company",
          "team or program",
          "repository",
          "working directory",
          "user",
          "local override"
        ],
        "clients": [
          "Claude Code",
          "Codex",
          "OpenCode",
          "Uber internal"
        ]
      }
    ],
    [
      "uber-aifx",
      "supports",
      "uber-skill-marketplace",
      "description",
      [
        "r08"
      ]
    ],
    [
      "uber-find-skills",
      "uses",
      "uber-skills-discovery-graph",
      "description",
      [
        "r09"
      ],
      {
        "signals": [
          "run counts",
          "evaluations",
          "quality score",
          "peer adoption"
        ]
      }
    ],
    [
      "uber-skill-marketplace",
      "records",
      "uber-skill-telemetry",
      "description",
      [
        "r10"
      ],
      {
        "mechanism": "OpenTelemetry hooks at session or tool events.",
        "data_policy": "Retain skill, version and invoker class. No prompt text or file contents."
      }
    ],
    [
      "uber-skill-workshop",
      "consumes",
      "uber-skill-telemetry",
      "description",
      [
        "r10"
      ],
      {
        "dashboard": "Authors see twelve usage and quality measures."
      }
    ],
    [
      "uber-skill-workshop",
      "consumes",
      "uber-skill-spec",
      "description",
      [
        "r11"
      ]
    ],
    [
      "uber-skill-workshop",
      "produces",
      "agent-skill",
      "description",
      [
        "r11"
      ],
      {
        "scope": "Recompile prompt and test cases when model or harness changes while preserving intended outputs and prohibited actions."
      }
    ],
    [
      "uber-skill-workshop",
      "uses",
      "uber-skill-smell-linter",
      "description",
      [
        "r12"
      ],
      {
        "checks": [
          "one objective per step",
          "concrete action and outcome validation",
          "specific recovery table"
        ]
      }
    ],
    [
      "uber-skill-eval-suite",
      "uses",
      "agent-trajectory-evaluation",
      "description",
      [
        "r13"
      ]
    ],
    [
      "uber-skill-eval-suite",
      "runs_in",
      "uber-skill-cleanroom",
      "description",
      [
        "r14"
      ],
      {
        "discovered": "Hidden local paths, caches and OS-tool assumptions."
      }
    ],
    [
      "uber-skill-eval-suite",
      "has_metric",
      "uber-skill-eval-sensitivity",
      "description",
      [
        "r15"
      ],
      {
        "scope": "Imperfect scores can be informative. Ground model judges in fresh author annotations."
      }
    ],
    [
      "uber-warehouse-skill-ablation",
      "applies",
      "two-arm-skill-evaluation",
      "reported",
      [
        "r16",
        "r17"
      ],
      {
        "controls": "Blind judge with variance band; can ablate parts or words as well as entire skills."
      }
    ],
    [
      "uber-skill-workshop",
      "has_metric",
      "uber-skill-invocation-cost",
      "description",
      [
        "r18"
      ]
    ],
    [
      "uber-skill-workshop",
      "records",
      "uber-skill-invocation-cost",
      "description",
      [
        "r18"
      ],
      {
        "calculation": "Subtract pre-call from post-call session totals and aggregate daily; include skill loading, follow-on turns and nested calls."
      }
    ],
    [
      "uber-tracing-worker-change",
      "applies",
      "model-capability-routing",
      "reported",
      [
        "r19"
      ],
      {
        "scope": "Keep large tool results in cheaper worker context and return bounded summary."
      }
    ],
    [
      "uber-search-script-load-case",
      "applies",
      "agent-skill-progressive-disclosure",
      "reported",
      [
        "r19"
      ],
      {
        "scope": "Run a necessary small script at skill load to avoid a model turn."
      }
    ],
    [
      "uber-background-polling-case",
      "applies",
      "scheduled-agent-automation",
      "reported",
      [
        "r19"
      ],
      {
        "scope": "Delegate poll and notification turns to background agent."
      }
    ],
    [
      "uber-gateway-code-mode",
      "implements",
      "code-mode",
      "reported",
      [
        "r19",
        "r20",
        "r21"
      ],
      {
        "inspiration": "Cloudflare Code Mode.",
        "mechanism": "Deterministic utility scripts call tools via a managed gateway and return slices of outputs."
      }
    ],
    [
      "uber-gateway-code-mode",
      "optimizes",
      "agent-context-cost",
      "reported",
      [
        "r20",
        "r21"
      ],
      {
        "result": "Avoid loading the full catalog for fixed query, message, code search and other deterministic workflows."
      }
    ],
    [
      "uber-skill-marketplace",
      "enforces",
      "uber-skill-mcp-install-policy",
      "reported",
      [
        "r21"
      ]
    ],
    [
      "uber-papercut-feedback-loop",
      "uses",
      "uber-log-papercut",
      "description",
      [
        "r22"
      ]
    ],
    [
      "uber-papercut-log",
      "invokes",
      "uber-log-papercut",
      "description",
      [
        "r22"
      ]
    ],
    [
      "uber-papercut-eval",
      "applies",
      "uber-skill-eval-suite",
      "description",
      [
        "r23"
      ]
    ],
    [
      "uber-papercut-approve",
      "requires",
      "human-engineering-judgment",
      "description",
      [
        "r23"
      ],
      {
        "scope": "The article describes two human decision points and leaves approval as one role in the loop."
      }
    ],
    [
      "uber-fawkes",
      "supports",
      "uber-papercut-feedback-loop",
      "description",
      [
        "r24"
      ],
      {
        "signals": "Acceptance, comments and iteration by human reviewers. Rejected or blocked PRs re-enter evals."
      }
    ],
    [
      "uber-agent-skills-article",
      "proposes",
      "uber-skill-workshop",
      "proposal",
      [
        "r25"
      ],
      {
        "next": [
          "skill canaries and A/B testing",
          "per-model compilation",
          "trace indexing",
          "proactive recommendations",
          "unified task router"
        ]
      }
    ],
    [
      "andrew-mager",
      "author_of",
      "uber-agent-skills-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "jason-varbedain",
      "author_of",
      "uber-agent-skills-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "uday-kiran-medisetty",
      "author_of",
      "uber-agent-skills-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "uber-papercut-feedback-loop",
      "has_step",
      "uber-papercut-log",
      "description",
      [
        "r22",
        "r23"
      ]
    ],
    [
      "uber-papercut-feedback-loop",
      "has_step",
      "uber-papercut-triage",
      "description",
      [
        "r22",
        "r23"
      ]
    ],
    [
      "uber-papercut-feedback-loop",
      "has_step",
      "uber-papercut-repair",
      "description",
      [
        "r22",
        "r23"
      ]
    ],
    [
      "uber-papercut-feedback-loop",
      "has_step",
      "uber-papercut-eval",
      "description",
      [
        "r22",
        "r23"
      ]
    ],
    [
      "uber-papercut-feedback-loop",
      "has_step",
      "uber-papercut-approve",
      "description",
      [
        "r22",
        "r23"
      ]
    ],
    [
      "uber-papercut-log",
      "precedes",
      "uber-papercut-triage",
      "description",
      [
        "r22",
        "r23"
      ],
      {
        "workflow": "uber-papercut-feedback-loop"
      }
    ],
    [
      "uber-papercut-triage",
      "precedes",
      "uber-papercut-repair",
      "description",
      [
        "r22",
        "r23"
      ],
      {
        "workflow": "uber-papercut-feedback-loop"
      }
    ],
    [
      "uber-papercut-repair",
      "precedes",
      "uber-papercut-eval",
      "description",
      [
        "r22",
        "r23"
      ],
      {
        "workflow": "uber-papercut-feedback-loop"
      }
    ],
    [
      "uber-papercut-eval",
      "branches_to",
      "uber-papercut-approve",
      "description",
      [
        "r22",
        "r23"
      ],
      {
        "workflow": "uber-papercut-feedback-loop",
        "condition": "Revised behavior satisfies evaluation and review."
      }
    ],
    [
      "uber-papercut-eval",
      "branches_to",
      "uber-papercut-triage",
      "description",
      [
        "r22",
        "r23"
      ],
      {
        "workflow": "uber-papercut-feedback-loop",
        "condition": "Evaluation or review exposes further issues."
      }
    ],
    [
      "uber-skill-marketplace",
      "has_value",
      {
        "value": 1,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "metric": "catalog size",
        "date": "2025-10"
      }
    ],
    [
      "uber-skill-marketplace",
      "has_value",
      {
        "value": 5000,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "metric": "catalog size",
        "comparison": "more than",
        "window": "a year later"
      }
    ],
    [
      "uber-skill-marketplace",
      "has_value",
      {
        "value": 1000000,
        "unit": "invocations per month",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "metric": "volume",
        "comparison": "more than"
      }
    ],
    [
      "uber-skill-marketplace",
      "has_value",
      {
        "value": 100,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "approximate discovery metadata per skill",
        "approximate": true
      }
    ],
    [
      "uber-skill-marketplace",
      "has_value",
      {
        "value": 500,
        "unit": "lines",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "skill body size guideline",
        "comparison": "under"
      }
    ],
    [
      "uber-skill-marketplace",
      "has_value",
      {
        "value": 100,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "always-on set",
        "approximate": true
      }
    ],
    [
      "uber-skill-eval-suite",
      "has_value",
      {
        "value": 5,
        "unit": "percent of suite",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "golden cases",
        "approximate": true
      }
    ],
    [
      "uber-skill-eval-suite",
      "has_value",
      {
        "value": 80,
        "unit": "percent of suite",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "real prompts with trajectory rating",
        "approximate": true
      }
    ],
    [
      "uber-skill-eval-suite",
      "has_value",
      {
        "value": 15,
        "unit": "percent of suite",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "author-evaluated",
        "approximate": true
      }
    ],
    [
      "uber-warehouse-skill-ablation",
      "has_value",
      {
        "value": 13,
        "unit": "percent more",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "tool calls from baseline",
        "baseline": "No warehouse-query skill versus equipped runs."
      }
    ],
    [
      "uber-warehouse-skill-ablation",
      "has_value",
      {
        "value": 6,
        "unit": "times as many",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "baseline tool errors",
        "baseline": "No warehouse-query skill versus equipped runs."
      }
    ],
    [
      "uber-warehouse-skill-ablation",
      "has_value",
      {
        "value": 31,
        "unit": "percent longer",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "baseline task duration",
        "baseline": "No warehouse-query skill versus equipped runs."
      }
    ],
    [
      "uber-warehouse-skill-ablation",
      "has_value",
      {
        "value": 87,
        "unit": "percent of blind comparisons",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "losses by baseline",
        "baseline": "No warehouse-query skill versus equipped runs."
      }
    ],
    [
      "uber-tracing-worker-change",
      "has_value",
      {
        "value": 46,
        "unit": "percent reduction",
        "datatype": "integer"
      },
      "reported",
      [
        "r19"
      ],
      {
        "metric": "cost per invocation"
      }
    ],
    [
      "uber-search-script-load-case",
      "has_value",
      {
        "value": 4,
        "unit": "model turns",
        "datatype": "integer"
      },
      "reported",
      [
        "r19"
      ],
      {
        "metric": "previous turns"
      }
    ],
    [
      "uber-search-script-load-case",
      "has_value",
      {
        "value": 3,
        "unit": "model turns",
        "datatype": "integer"
      },
      "reported",
      [
        "r19"
      ],
      {
        "metric": "new turns"
      }
    ],
    [
      "uber-search-script-load-case",
      "has_value",
      {
        "value": 32,
        "unit": "percent reduction",
        "datatype": "integer"
      },
      "reported",
      [
        "r19"
      ],
      {
        "metric": "mean cost"
      }
    ],
    [
      "uber-background-polling-case",
      "has_value",
      {
        "value": 20,
        "unit": "sessions",
        "datatype": "integer"
      },
      "reported",
      [
        "r19"
      ],
      {
        "metric": "highest-spend sessions inspected"
      }
    ],
    [
      "uber-background-polling-case",
      "has_value",
      {
        "value": 33.3,
        "unit": "percent of spend",
        "datatype": "decimal"
      },
      "reported",
      [
        "r19"
      ],
      {
        "metric": "polling and notification share",
        "approximate": true,
        "original": "about one third"
      }
    ],
    [
      "uber-gateway-code-mode",
      "has_value",
      {
        "value": 50000,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "earlier MCP context overhead",
        "scope": "Example of 100+ installed tools in Uber's earlier setup.",
        "bound": "lower"
      }
    ],
    [
      "uber-gateway-code-mode",
      "has_value",
      {
        "value": 70000,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "earlier MCP context overhead",
        "scope": "Example of 100+ installed tools in Uber's earlier setup.",
        "bound": "upper"
      }
    ],
    [
      "uber-papercut-feedback-loop",
      "has_outcome",
      "uber-papercut-resolution-results",
      "reported",
      [
        "r23"
      ],
      {
        "example_defect_types": [
          "shared temporary state",
          "time-unit mismatch",
          "incorrect defaults",
          "unbounded retry"
        ]
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r26": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s02": [
      "navigation",
      "Section labels and topic links."
    ],
    "s03": [
      "navigation",
      "Section labels and topic links."
    ],
    "s04": [
      "navigation",
      "Section labels and topic links."
    ],
    "s05": [
      "navigation",
      "Section labels and topic links."
    ],
    "s06": [
      "navigation",
      "Section labels and topic links."
    ],
    "s07": [
      "navigation",
      "Section labels and topic links."
    ],
    "s08": [
      "navigation",
      "Section labels and topic links."
    ],
    "s09": [
      "navigation",
      "Section labels and topic links."
    ],
    "s10": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "c066f32199c29a738f4869a519b1193ec9fce59e0680847463312d18304f7559",
  "summary_sha256": "407ffdefd5ef157081b47c52b51156513c16fb6c3c6a42169236f77c1258c14a"
}
-->
