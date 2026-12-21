---
type: kg-source
kg_id: osmani-new-software-lifecycle
document_key: "addyosmani.com/blog/new-sdlc-vibe-coding"
raw_sha256: ddff6d49ed639e9b85565e2daf93d0d1567efca793285522d1ecda68c417c8a6
summary_sha256: 1d115ccfc6caab549059ffc7ad4ad68514926bcc351457744a06a10f88db5b67
source_kind: article
tags: ["kg/source", "source/article", "topic/software-design", "topic/context-engineering", "topic/evaluation"]
source_url: "https://addyosmani.com/blog/new-sdlc-vibe-coding/"
published: "2026-06-16"
---
# The New Software Lifecycle

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Raw note]] · [[AI Engineer - Structured/The New Software Lifecycle — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/new-sdlc-vibe-coding/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] · reported · [[#Evidence r02|r02]] ^a-3857dea62ffe
- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/new-sdlc-whitepaper|The New SDLC With Vibe Coding]] · reported · [[#Evidence r02|r02]] ^a-92f0cbff4ff4
- [[AI Engineer - Knowledge Graph/Graph/Entities/shubham-saboo|Shubham Saboo]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/new-sdlc-whitepaper|The New SDLC With Vibe Coding]] · reported · [[#Evidence r02|r02]] ^a-a88025d9900f
- [[AI Engineer - Knowledge Graph/Graph/Entities/sokratis-kartakis|Sokratis Kartakis]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/new-sdlc-whitepaper|The New SDLC With Vibe Coding]] · reported · [[#Evidence r02|r02]] ^a-240b4cd5ee75
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/new-sdlc-whitepaper|The New SDLC With Vibe Coding]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r28|r28]] [[#Evidence s01|s01]] ^a-57ef85187b79
- [[AI Engineer - Knowledge Graph/Graph/Entities/new-sdlc-whitepaper|The New SDLC With Vibe Coding]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/harness-model-split|Harness contribution framing]] · proposal · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r28|r28]] [[#Evidence s01|s01]] ^a-dbc7d902577e
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · other components = ['instructions', 'sandbox', 'orchestration', 'hooks', 'observability'] · [[#Evidence r04|r04]] ^a-823ea6ba0b69
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-harness-rank-case|Fixed-model harness leaderboard comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/terminal-bench-2|Terminal-Bench 2.0]] · reported · design = Hold the model fixed and change the harness. · [[#Evidence r05|r05]] ^a-fb10a33db4b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/langchain-harness-score-case|LangChain fixed-model harness experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/terminal-bench-2|Terminal-Bench 2.0]] · reported · design = Hold the model fixed and change the system prompt, tools, and middleware. · [[#Evidence r05|r05]] ^a-1bbebcb63a2b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/harness-configuration-failure|Agent harness configuration failure]] · recommendation · action = Check the harness when debugging before attributing failure to model capability. · [[#Evidence r06|r06]] ^a-534962bb1582
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/static-agent-context|Static agent context]] · definition · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-6b6f889dbfc2
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-agent-context|Dynamic agent context]] · definition · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-2f054df2be39
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · description · scope = Too much always-loaded context raises spend and can obscure signal. Too little can omit required rules. · [[#Evidence r03|r03]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r28|r28]] [[#Evidence s01|s01]] ^a-d5491e0a4c2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]] · recommendation · practice = Version and review the division between static and dynamic context. · [[#Evidence r08|r08]] ^a-1262d632c540
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-agent-context|Dynamic agent context]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · description · [[#Evidence r09|r09]] ^a-53ad42436bfd
- [[AI Engineer - Knowledge Graph/Graph/Entities/software-delivery-lifecycle|Software delivery lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · scope = Deterministic input and output correctness. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r28|r28]] ^a-e89288d0a73a
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-output-evaluation|Agent output evaluation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-rubric|Agent evaluation rubric]] · recommendation · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-c8118ebdda02
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-trajectory-evaluation|Agent trajectory evaluation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-rubric|Agent evaluation rubric]] · recommendation · scope = Check decisions and tools, including whether the agent skipped necessary verification. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-932a285a1da2
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-specification-bottleneck|Specification quality bottleneck]] · description · scope = Requirements, architecture and verification compress less than implementation. · [[#Evidence r13|r13]] [[#Evidence r26|r26]] [[#Evidence r28|r28]] ^a-db1a3c81f9e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/software-delivery-lifecycle|Software delivery lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-requirements-work|Agent-assisted requirements work]] · description · outputs = ['specification', 'early working prototype'] · [[#Evidence r14|r14]] ^a-fe5be3b0dfe4
- [[AI Engineer - Knowledge Graph/Graph/Entities/software-delivery-lifecycle|Software delivery lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-architecture-decision|Architecture trade-off decision]] · description · [[#Evidence r15|r15]] ^a-9f1998d8737a
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-architecture-decision|Architecture trade-off decision]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · example = Business context needed for consistency and availability trade-offs. · [[#Evidence r15|r15]] ^a-e166d1bf13ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ai-implementation-surveys|AI implementation productivity surveys cited by Osmani]] · reported · [[#Evidence r16|r16]] ^a-4c787039bc36
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/metr-experienced-developer-study|METR experienced-developer productivity study]] · reported · [[#Evidence r16|r16]] ^a-516eced5554d
- [[AI Engineer - Knowledge Graph/Graph/Entities/software-delivery-lifecycle|Software delivery lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · recommendation · [[#Evidence r17|r17]] ^a-e4ada6574c83
- [[AI Engineer - Knowledge Graph/Graph/Entities/software-delivery-lifecycle|Software delivery lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-assisted-maintenance|Agent-assisted maintenance]] · description · [[#Evidence r18|r18]] ^a-ba5a286bf073
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-feature-last-mile|Agent-built feature last mile]] · description · scope = 80/20 framing is a heuristic for early progress and remaining integration or context work. · [[#Evidence r19|r19]] ^a-e7f78da5f6f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-total-cost-of-ownership|Agentic software total cost of ownership]] · recommendation · [[#Evidence r20|r20]] [[#Evidence r28|r28]] ^a-dd100e981ebf
- [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-total-cost-of-ownership|Agentic software total cost of ownership]] · recommendation · routing = Stronger reasoning for difficult tasks and cheaper models for suitable routine checks. · [[#Evidence r21|r21]] ^a-12a549c82ae7
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-engineering-cost-illustration|Illustrative cost crossover]] · illustration · [[#Evidence r21|r21]] ^a-22855d1a5280
- [[AI Engineer - Knowledge Graph/Graph/Entities/google-agents-cli|Google Agents CLI]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] · description · [[#Evidence r22|r22]] [[#Evidence r28|r28]] ^a-f1042f1975d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-deploy|Deploy evaluated agent]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/google-agent-engine|Google Agent Engine]] · illustration · [[#Evidence r22|r22]] ^a-f05d12789e03
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · illustration · scope = Tool connections. · [[#Evidence r22|r22]] ^a-7c6dd7deda5a
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-to-agent-protocol|Agent2Agent protocol]] · illustration · scope = Agent-to-agent handoff. · [[#Evidence r22|r22]] ^a-22286bbbb64e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-compiler-experiment|Anthropic multi-agent C compiler experiment]] · reported · scope = People set direction and reviewed. Agents wrote the compiler. · [[#Evidence r23|r23]] ^a-9404d9f8fd74
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-collaboration-conductor|Conductor collaboration mode]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-requirements-work|Agent-assisted requirements work]] · recommendation · scope = Useful for exploring unfamiliar code in real time. · [[#Evidence r24|r24]] ^a-effa7ed8e239
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-collaboration-orchestrator|Orchestrator collaboration mode]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-assisted-maintenance|Agent-assisted maintenance]] · recommendation · examples = Well-specified migrations or test generation. · [[#Evidence r24|r24]] ^a-6229629100a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-new-lifecycle-article|The New Software Lifecycle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-coding-adoption-report|Early-2026 coding-agent adoption figures]] · reported · [[#Evidence r25|r25]] ^a-4c2fdbf2967a
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-metadata-load|Expose listed skill metadata]] · description · [[#Evidence r09|r09]] ^a-8c3a8d52cf83
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-body-load|Load matched skill instructions]] · description · [[#Evidence r09|r09]] ^a-3136768d51f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-reference-load|Retrieve supporting references]] · description · [[#Evidence r09|r09]] ^a-b539d04474d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/skill-metadata-load|Expose listed skill metadata]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-body-load|Load matched skill instructions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · condition = A task matches the skill. · [[#Evidence r09|r09]] ^a-7734bf0f5e40
- [[AI Engineer - Knowledge Graph/Graph/Entities/skill-body-load|Load matched skill instructions]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-reference-load|Retrieve supporting references]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · condition = The execution needs supporting material. · [[#Evidence r09|r09]] ^a-f49a0267ece6
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-run|Run benchmark]] · description · [[#Evidence r17|r17]] ^a-2327268a8080
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-cluster|Cluster agent failures]] · description · [[#Evidence r17|r17]] ^a-8d123271ad49
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-run|Run benchmark]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-cluster|Cluster agent failures]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[#Evidence r17|r17]] ^a-5b08eb7449ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-repair|Revise the prompt or tool]] · description · [[#Evidence r17|r17]] ^a-fa752dbc9bf2
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-cluster|Cluster agent failures]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-repair|Revise the prompt or tool]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[#Evidence r17|r17]] ^a-c6c00d0901e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-regression|Check evaluation regressions]] · description · [[#Evidence r17|r17]] ^a-6ff53f8071d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-repair|Revise the prompt or tool]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-regression|Check evaluation regressions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[#Evidence r17|r17]] ^a-d0b13681d63c
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-monitor|Monitor live behavior]] · description · [[#Evidence r17|r17]] ^a-756cc8e767a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-regression|Check evaluation regressions]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-monitor|Monitor live behavior]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[#Evidence r17|r17]] ^a-70dfa0c529fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-monitor|Monitor live behavior]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-run|Run benchmark]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · condition = Production produces a new failure case. · [[#Evidence r17|r17]] ^a-d2f1ac1469f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-scaffold|Scaffold requested agent]] · description · [[#Evidence r22|r22]] ^a-de275e81af7c
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-evaluate|Generate and run evaluations]] · description · [[#Evidence r22|r22]] ^a-ebf59b04ebfc
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-scaffold|Scaffold requested agent]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-evaluate|Generate and run evaluations]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] · [[#Evidence r22|r22]] ^a-f33fcf155d73
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-deploy|Deploy evaluated agent]] · description · [[#Evidence r22|r22]] ^a-4c430b3cf0d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-evaluate|Generate and run evaluations]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-deploy|Deploy evaluated agent]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] · [[#Evidence r22|r22]] ^a-917889660df3
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-model-split|Harness contribution framing]] **has value** 10 percent · illustration · metric = model contribution · scope = Whitepaper characterization. · approximate = True · [[#Evidence r04|r04]] ^a-d45554df64bf
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-model-split|Harness contribution framing]] **has value** 90 percent · illustration · metric = harness contribution · scope = Whitepaper characterization. · approximate = True · [[#Evidence r04|r04]] ^a-2bde00de43de
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-harness-rank-case|Fixed-model harness leaderboard comparison]] **has value** 30 leaderboard rank · reported · metric = pre-change rank · comparison = outside top · [[#Evidence r05|r05]] ^a-aa71f11f16ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-harness-rank-case|Fixed-model harness leaderboard comparison]] **has value** 5 leaderboard rank · reported · metric = post-change rank · comparison = inside top · [[#Evidence r05|r05]] ^a-9500057221e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/langchain-harness-score-case|LangChain fixed-model harness experiment]] **has value** 13.7 benchmark points · reported · metric = score increase · scope = Prompt, tools and middleware changed. Model held fixed. · [[#Evidence r05|r05]] ^a-e79d6d13032a
- [[AI Engineer - Knowledge Graph/Graph/Entities/ai-implementation-surveys|AI implementation productivity surveys cited by Osmani]] **has value** 25 percent · reported · metric = reported productivity gain · bound = lower · scope = Cited surveys. · [[#Evidence r16|r16]] ^a-5891d65d7185
- [[AI Engineer - Knowledge Graph/Graph/Entities/ai-implementation-surveys|AI implementation productivity surveys cited by Osmani]] **has value** 39 percent · reported · metric = reported productivity gain · bound = upper · scope = Cited surveys. · [[#Evidence r16|r16]] ^a-133054f8a42c
- [[AI Engineer - Knowledge Graph/Graph/Entities/metr-experienced-developer-study|METR experienced-developer productivity study]] **has value** 19 percent · reported · metric = reported slowdown · scope = Experienced developers on some tasks, including review and fixes. · [[#Evidence r16|r16]] ^a-2e37bee3bbe9
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-engineering-cost-illustration|Illustrative cost crossover]] **has value** 3 times per-feature cost · illustration · metric = illustrative relative cost · bound = lower · scope = Illustrative crossover scenario. · [[#Evidence r21|r21]] ^a-f608105f0d04
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-engineering-cost-illustration|Illustrative cost crossover]] **has value** 10 times per-feature cost · illustration · metric = illustrative relative cost · bound = upper · scope = Illustrative crossover scenario. · [[#Evidence r21|r21]] ^a-36e9b5bf5526
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-compiler-experiment|Anthropic multi-agent C compiler experiment]] **has value** 2 weeks · reported · metric = development time · scope = Anthropic multi-agent C compiler experiment. · [[#Evidence r23|r23]] ^a-726160d98e71
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-coding-adoption-report|Early-2026 coding-agent adoption figures]] **has value** 85 percent · reported · metric = professional developers using coding agents regularly · scope = Early-2026 figures reported by Osmani. The vault passage does not state the underlying sampling methods. · [[#Evidence r25|r25]] ^a-21e04b0969a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-coding-adoption-report|Early-2026 coding-agent adoption figures]] **has value** 51 percent · reported · metric = professional developers using coding agents daily · scope = Early-2026 figures reported by Osmani. The vault passage does not state the underlying sampling methods. · [[#Evidence r25|r25]] ^a-4af086e0c88b
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-coding-adoption-report|Early-2026 coding-agent adoption figures]] **has value** 41 percent · reported · metric = new code reported as AI-generated · scope = Early-2026 figures reported by Osmani. The vault passage does not state the underlying sampling methods. · approximate = True · [[#Evidence r25|r25]] ^a-8320409244a7

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category and canonical article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-3857dea62ffe|a-3857dea62ffe]] [[#^a-92f0cbff4ff4|a-92f0cbff4ff4]] [[#^a-a88025d9900f|a-a88025d9900f]] [[#^a-240b4cd5ee75|a-240b4cd5ee75]] [[#^a-57ef85187b79|a-57ef85187b79]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-57ef85187b79|a-57ef85187b79]] [[#^a-dbc7d902577e|a-dbc7d902577e]] [[#^a-d5491e0a4c2e|a-d5491e0a4c2e]]
- r04 · Raw 11–11 · 1. An Agent Is a Model Plus a Harness (Mostly Harness) · [[#Evidence r04|evidence]] for [[#^a-dbc7d902577e|a-dbc7d902577e]] [[#^a-823ea6ba0b69|a-823ea6ba0b69]] [[#^a-d45554df64bf|a-d45554df64bf]] [[#^a-2bde00de43de|a-2bde00de43de]]
- r05 · Raw 13–13 · 1. An Agent Is a Model Plus a Harness (Mostly Harness) · [[#Evidence r05|evidence]] for [[#^a-fb10a33db4b0|a-fb10a33db4b0]] [[#^a-1bbebcb63a2b|a-1bbebcb63a2b]] [[#^a-aa71f11f16ed|a-aa71f11f16ed]] [[#^a-9500057221e5|a-9500057221e5]] [[#^a-e79d6d13032a|a-e79d6d13032a]]
- r06 · Raw 15–15 · 1. An Agent Is a Model Plus a Harness (Mostly Harness) · [[#Evidence r06|evidence]] for [[#^a-534962bb1582|a-534962bb1582]]
- r07 · Raw 20–20 · 2. Context Engineering Is the Line Item That Decides Your Bill · [[#Evidence r07|evidence]] for [[#^a-6b6f889dbfc2|a-6b6f889dbfc2]] [[#^a-2f054df2be39|a-2f054df2be39]] [[#^a-d5491e0a4c2e|a-d5491e0a4c2e]]
- r08 · Raw 22–22 · 2. Context Engineering Is the Line Item That Decides Your Bill · [[#Evidence r08|evidence]] for [[#^a-6b6f889dbfc2|a-6b6f889dbfc2]] [[#^a-2f054df2be39|a-2f054df2be39]] [[#^a-d5491e0a4c2e|a-d5491e0a4c2e]] [[#^a-1262d632c540|a-1262d632c540]]
- r09 · Raw 24–24 · 2. Context Engineering Is the Line Item That Decides Your Bill · [[#Evidence r09|evidence]] for [[#^a-53ad42436bfd|a-53ad42436bfd]] [[#^a-8c3a8d52cf83|a-8c3a8d52cf83]] [[#^a-3136768d51f3|a-3136768d51f3]] [[#^a-b539d04474d6|a-b539d04474d6]] [[#^a-7734bf0f5e40|a-7734bf0f5e40]] [[#^a-f49a0267ece6|a-f49a0267ece6]]
- r10 · Raw 29–29 · 3. Verification Is the Line Between Vibe Coding and Engineering · [[#Evidence r10|evidence]] for [[#^a-e89288d0a73a|a-e89288d0a73a]]
- r11 · Raw 31–31 · 3. Verification Is the Line Between Vibe Coding and Engineering · [[#Evidence r11|evidence]] for [[#^a-e89288d0a73a|a-e89288d0a73a]] [[#^a-c8118ebdda02|a-c8118ebdda02]] [[#^a-932a285a1da2|a-932a285a1da2]]
- r12 · Raw 33–33 · 3. Verification Is the Line Between Vibe Coding and Engineering · [[#Evidence r12|evidence]] for [[#^a-c8118ebdda02|a-c8118ebdda02]] [[#^a-932a285a1da2|a-932a285a1da2]]
- r13 · Raw 38–38 · 4. How Each SDLC Phase Actually Changes (Unevenly) · [[#Evidence r13|evidence]] for [[#^a-db1a3c81f9e8|a-db1a3c81f9e8]]
- r14 · Raw 40–40 · 4. How Each SDLC Phase Actually Changes (Unevenly) · [[#Evidence r14|evidence]] for [[#^a-fe5be3b0dfe4|a-fe5be3b0dfe4]]
- r15 · Raw 42–42 · 4. How Each SDLC Phase Actually Changes (Unevenly) · [[#Evidence r15|evidence]] for [[#^a-9f1998d8737a|a-9f1998d8737a]] [[#^a-e166d1bf13ed|a-e166d1bf13ed]]
- r16 · Raw 44–44 · 4. How Each SDLC Phase Actually Changes (Unevenly) · [[#Evidence r16|evidence]] for [[#^a-4c787039bc36|a-4c787039bc36]] [[#^a-516eced5554d|a-516eced5554d]] [[#^a-5891d65d7185|a-5891d65d7185]] [[#^a-133054f8a42c|a-133054f8a42c]] [[#^a-2e37bee3bbe9|a-2e37bee3bbe9]]
- r17 · Raw 46–46 · 4. How Each SDLC Phase Actually Changes (Unevenly) · [[#Evidence r17|evidence]] for [[#^a-e4ada6574c83|a-e4ada6574c83]] [[#^a-2327268a8080|a-2327268a8080]] [[#^a-8d123271ad49|a-8d123271ad49]] [[#^a-5b08eb7449ab|a-5b08eb7449ab]] [[#^a-fa752dbc9bf2|a-fa752dbc9bf2]] [[#^a-c6c00d0901e6|a-c6c00d0901e6]] [[#^a-6ff53f8071d1|a-6ff53f8071d1]] [[#^a-d0b13681d63c|a-d0b13681d63c]] [[#^a-756cc8e767a6|a-756cc8e767a6]] [[#^a-70dfa0c529fd|a-70dfa0c529fd]] [[#^a-d2f1ac1469f3|a-d2f1ac1469f3]]
- r18 · Raw 48–48 · 4. How Each SDLC Phase Actually Changes (Unevenly) · [[#Evidence r18|evidence]] for [[#^a-ba5a286bf073|a-ba5a286bf073]]
- r19 · Raw 50–50 · 4. How Each SDLC Phase Actually Changes (Unevenly) · [[#Evidence r19|evidence]] for [[#^a-e7f78da5f6f1|a-e7f78da5f6f1]]
- r20 · Raw 55–55 · 5. The Economics: Context and Routing Are Financial Levers · [[#Evidence r20|evidence]] for [[#^a-dd100e981ebf|a-dd100e981ebf]]
- r21 · Raw 57–57 · 5. The Economics: Context and Routing Are Financial Levers · [[#Evidence r21|evidence]] for [[#^a-12a549c82ae7|a-12a549c82ae7]] [[#^a-22855d1a5280|a-22855d1a5280]] [[#^a-f608105f0d04|a-f608105f0d04]] [[#^a-36e9b5bf5526|a-36e9b5bf5526]]
- r22 · Raw 62–62 · 6. The Prototype Is Becoming the Production Agent · [[#Evidence r22|evidence]] for [[#^a-f1042f1975d3|a-f1042f1975d3]] [[#^a-f05d12789e03|a-f05d12789e03]] [[#^a-7c6dd7deda5a|a-7c6dd7deda5a]] [[#^a-22286bbbb64e|a-22286bbbb64e]] [[#^a-de275e81af7c|a-de275e81af7c]] [[#^a-ebf59b04ebfc|a-ebf59b04ebfc]] [[#^a-f33fcf155d73|a-f33fcf155d73]] [[#^a-4c430b3cf0d5|a-4c430b3cf0d5]] [[#^a-917889660df3|a-917889660df3]]
- r23 · Raw 64–64 · 6. The Prototype Is Becoming the Production Agent · [[#Evidence r23|evidence]] for [[#^a-9404d9f8fd74|a-9404d9f8fd74]] [[#^a-726160d98e71|a-726160d98e71]]
- r24 · Raw 66–66 · 6. The Prototype Is Becoming the Production Agent · [[#Evidence r24|evidence]] for [[#^a-effa7ed8e239|a-effa7ed8e239]] [[#^a-6229629100a2|a-6229629100a2]]
- r25 · Raw 71–71 · 7. Adoption Numbers for Skeptics · [[#Evidence r25|evidence]] for [[#^a-4c2fdbf2967a|a-4c2fdbf2967a]] [[#^a-21e04b0969a6|a-21e04b0969a6]] [[#^a-4af086e0c88b|a-4af086e0c88b]] [[#^a-8320409244a7|a-8320409244a7]]
- r26 · Raw 76–76 · 8. Where to Start · [[#Evidence r26|evidence]] for [[#^a-db1a3c81f9e8|a-db1a3c81f9e8]]
- r27 · Raw 79–79 · 8. Where to Start · metadata · Vault category and canonical article link.
- r28 · Raw 81–81 · 8. Where to Start · [[#Evidence r28|evidence]] for [[#^a-57ef85187b79|a-57ef85187b79]] [[#^a-dbc7d902577e|a-dbc7d902577e]] [[#^a-d5491e0a4c2e|a-d5491e0a4c2e]] [[#^a-e89288d0a73a|a-e89288d0a73a]] [[#^a-db1a3c81f9e8|a-db1a3c81f9e8]] [[#^a-dd100e981ebf|a-dd100e981ebf]] [[#^a-f1042f1975d3|a-f1042f1975d3]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-57ef85187b79|a-57ef85187b79]] [[#^a-dbc7d902577e|a-dbc7d902577e]] [[#^a-d5491e0a4c2e|a-d5491e0a4c2e]]
- s02 · Structured 17–17 · Topics covered · navigation · Section list and topic navigation.
- s03 · Structured 18–18 · Topics covered · navigation · Section list and topic navigation.
- s04 · Structured 19–19 · Topics covered · navigation · Section list and topic navigation.
- s05 · Structured 20–20 · Topics covered · navigation · Section list and topic navigation.
- s06 · Structured 21–21 · Topics covered · navigation · Section list and topic navigation.
- s07 · Structured 22–22 · Topics covered · navigation · Section list and topic navigation.
- s08 · Structured 23–23 · Topics covered · navigation · Section list and topic navigation.
- s09 · Structured 24–24 · Topics covered · navigation · Section list and topic navigation.
- s10 · Structured 28–28 · Knowledge graph · navigation · Section list and topic navigation.
- s11 · Structured 29–29 · Knowledge graph · navigation · Section list and topic navigation.
- s12 · Structured 30–30 · Knowledge graph · navigation · Section list and topic navigation.

### Evidence r02

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **The New Software Lifecycle** (`[https://addyosmani.com/blog/new-sdlc-vibe-coding/](https://addyosmani.com/blog/new-sdlc-vibe-coding/)`), written by **Addy Osmani** (co-authored with **Shubham Saboo** and **Sokratis Kartakis** as a Google whitepaper, *"The New SDLC With Vibe Coding"*), published on **2026-06-16** on addyosmani.com, focusing on harnesses/scaffolding, context engineering, verification, and economics across the AI-era software development lifecycle.

### Evidence r03

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> This is Osmani's own curated pull-out of the ideas he considers most load-bearing from a Google whitepaper he co-wrote, skipping the "Day 1" basics (what an agent is, what vibe coding means) in favor of six specific ideas plus reusable figures: agents are mostly harness, not model; context engineering is the financial lever that decides your bill; verification is what separates vibe coding from engineering; each SDLC phase compresses unevenly; total cost of ownership (not velocity) is the real economic metric; and the same terminal workflow that produces a throwaway script can now produce a production agent.

### Evidence r04

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 1. An Agent Is a Model Plus a Harness (Mostly Harness) · lines 11–11

> - **The paper's rough split: 10% model, 90% harness.** The harness includes instructions/rule files, tools and MCP servers, sandboxes, orchestration logic (spawning sub-agents, routing between models), hooks that run deterministic code at set points, and observability that detects drift. "The model is the engine. The harness is the car, the road, and the traffic laws." (*"An agent is a model plus a harness"*).

### Evidence r05

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 1. An Agent Is a Model Plus a Harness (Mostly Harness) · lines 13–13

> - **Two public results that isolate the harness's effect:** On Terminal Bench 2.0, one team moved a coding agent from outside the top 30 into the top 5 by changing *only the harness*, same model underneath. A separate LangChain experiment added 13.7 points on the same benchmark by changing just the system prompt, tools, and middleware—again with a fixed model (*"An agent is a model plus a harness"*).

### Evidence r06

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 1. An Agent Is a Model Plus a Harness (Mostly Harness) · lines 15–15

> - **Practical implication: debug the harness first.** Most agent failures turn out to be configuration failures (a missing tool, a too-loose rule, a forgotten guardrail, a context window full of junk)—which Osmani finds encouraging, since configuration is fixable today without waiting on a better model (*"An agent is a model plus a harness"*).

### Evidence r07

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 2. Context Engineering Is the Line Item That Decides Your Bill · lines 20–20

> - **Six context types, split into static vs. dynamic:** The paper sorts agent context into instructions, knowledge, memory, examples, tools, and guardrails—but the decision that actually shows up on your bill is what's loaded **static** (every turn: system instructions, `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`, global memory, core guardrails—reliable but expensive) versus **dynamic** (loaded on demand: skills that fire on task match, tool results, RAG-pulled documents—you only pay for what a task touches) (*"Context engineering is the part that decides your bill"*).

### Evidence r08

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 2. Context Engineering Is the Line Item That Decides Your Bill · lines 22–22

> - **The static/dynamic boundary is a real architecture decision:** Get it wrong in one direction and you burn tokens while burying the signal; wrong in the other and the agent forgets the rules that keep it safe. The paper's recommendation (which Osmani endorses) is to treat this boundary as reviewed-in-PR, versioned-like-code infrastructure, not an afterthought (*"Context engineering is the part that decides your bill"*).

### Evidence r09

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 2. Context Engineering Is the Line Item That Decides Your Bill · lines 24–24

> - **Agent Skills with progressive disclosure is what makes dynamic context scale:** The agent sees only metadata at startup, loads full instructions when a task matches, and pulls heavy reference material only when actually needed—letting one agent carry dozens of skills while paying only for the one in active use (*"Context engineering is the part that decides your bill"*).

### Evidence r10

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 3. Verification Is the Line Between Vibe Coding and Engineering · lines 29–29

> - **Where you sit on the vibe-coding-to-engineering spectrum is decided by verification, not by the agent or task type**—the same agent can produce either outcome depending on how rigorously its output is checked (*"Verification is the line between vibe coding and engineering"*).

### Evidence r11

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 3. Verification Is the Line Between Vibe Coding and Engineering · lines 31–31

> - **Two complementary mechanisms:** Tests cover deterministic input/output pairs. Evals cover the non-deterministic parts, split into **output evaluation** (is the final result correct?) and **trajectory evaluation** (was the *path*—tool calls, reasoning—sound?). You want both, since an answer that looks right but skipped its checks is more dangerous than one that's obviously broken (*"Verification is the line between vibe coding and engineering"*).

### Evidence r12

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 3. Verification Is the Line Between Vibe Coding and Engineering · lines 33–33

> - **The one-line takeaway for leaders:** "Set the bar at the eval, not the demo." A demo shows an agent can work once; a real eval suite with a rubric shows it works reliably (*"Verification is the line between vibe coding and engineering"*).

### Evidence r13

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 4. How Each SDLC Phase Actually Changes (Unevenly) · lines 38–38

> - **Implementation compresses from weeks to hours; judgment-heavy phases don't.** Requirements, architecture, and verification stay slow because they're judgment work—so specification quality becomes the real bottleneck, and verification shifts toward the middle of the lifecycle rather than the end (*"How each phase actually changes"*).

### Evidence r14

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 4. How Each SDLC Phase Actually Changes (Unevenly) · lines 40–40

> - **Requirements** become a live conversation producing a spec *and* a first working prototype simultaneously—an agent drafting user stories, surfacing edge cases, and turning a description into something runnable in minutes (*"How each phase actually changes"*).

### Evidence r15

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 4. How Each SDLC Phase Actually Changes (Unevenly) · lines 42–42

> - **Architecture remains the most stubbornly human phase:** Trade-offs like consistency vs. availability depend on business context a model can't fully see; the developer's job becomes making and documenting the structural calls an agent then implements (*"How each phase actually changes"*).

### Evidence r16

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 4. How Each SDLC Phase Actually Changes (Unevenly) · lines 44–44

> - **Implementation's real numbers, both true at once:** Surveys show a 25–39% productivity gain, while a METR study found experienced developers going **19% slower** on some tasks once review/fixing time is counted. The honest summary: AI turns implementation from writing into reviewing (*"How each phase actually changes"*).

### Evidence r17

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 4. How Each SDLC Phase Actually Changes (Unevenly) · lines 46–46

> - **Testing/QA flips into the definition mechanism:** Tests and evals become the primary way to tell the agent what "correct" means, wired into a loop—run against a benchmark, cluster failures, fix the prompt/tool that caused them, check against a regression suite, watch production for new ones (*"How each phase actually changes"*).

### Evidence r18

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 4. How Each SDLC Phase Actually Changes (Unevenly) · lines 48–48

> - **Maintenance is the most underrated beneficiary:** Code too risky to touch because only its original authors understood it can now be read, refactored, and modernized by an agent—unlocking migrations and deprecation cleanups that were previously too tedious/risky to attempt (*"How each phase actually changes"*).

### Evidence r19

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 4. How Each SDLC Phase Actually Changes (Unevenly) · lines 50–50

> - **The persistent ceiling: the 80% problem.** Agents get the first 80% of a feature fast; the remaining 20%—edge cases and the seams between systems—still needs context models usually lack (*"How each phase actually changes"*).

### Evidence r20

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 5. The Economics: Context and Routing Are Financial Levers · lines 55–55

> - **Total cost of ownership, not velocity, is the metric that matters to a leader.** Vibe coding is cheap up front (a subscription and some prompts) but expensive to run: token burn from throwing unstructured files at the model, a maintenance tax when someone reverse-engineers ad-hoc code months later, and security cleanup because fast generation produces vulnerabilities about as fast as features. Agentic engineering flips this—more upfront investment (schemas, tests, structured context), less cost per feature after (*"The economics: context and routing are financial levers"*).

### Evidence r21

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 5. The Economics: Context and Routing Are Financial Levers · lines 57–57

> - **The "3–10x more per feature" crossover is illustrative, not a measured constant**—but the underlying point stands: context engineering and model routing are financial levers, not just technical ones. You can't pass a 100,000-token repo into every prompt and expect it to scale; route hard reasoning to a big model and routine work (test generation, code review, CI checks) to a small, cheap one to hold quality while cutting cost—what Osmani elsewhere calls the **orchestration tax** (*"The economics: context and routing are financial levers"*).

### Evidence r22

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 6. The Prototype Is Becoming the Production Agent · lines 62–62

> - **Building, evaluating, and deploying a real agent used to be a separate stack and job; now it folds into the same loop.** Google's **Agents CLI** is built around exactly this: after a one-time setup (`uvx google-agents-cli setup`), you drive the full lifecycle in plain language from inside your existing coding agent—e.g., "Build a support agent that answers questions from our docs. Evaluate it on the FAQ dataset. Deploy it to Agent Engine."—which scaffolds the project, writes the code, generates and runs an eval set, deploys to a managed runtime, and reports back, with no rewrite between prototype and production. Agent-to-agent coordination runs on open standards (MCP for tools, A2A for handoff) (*"The prototype is becoming the production agent"*).

### Evidence r23

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 6. The Prototype Is Becoming the Production Agent · lines 64–64

> - **A headline experiment:** An Anthropic team had a group of agents build a working C compiler in Rust over two weeks, with humans setting direction and reviewing rather than writing the code—roughly the shape of where this is heading (*"The prototype is becoming the production agent"*).

### Evidence r24

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 6. The Prototype Is Becoming the Production Agent · lines 66–66

> - **Conductor vs. orchestrator as day-to-day modes:** The **conductor** mode is real-time, keystroke-by-keystroke in the IDE—good for exploring unfamiliar code. The **orchestrator** mode is async—hand a goal to one or more agents, review what comes back—good for well-specified work like migrations or test generation. Osmani frames the shift from conductor to orchestrator as a skills shift before it's a tooling shift (*"The prototype is becoming the production agent"*).

### Evidence r25

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 7. Adoption Numbers for Skeptics · lines 71–71

> - **As of early 2026:** 85% of professional developers use AI coding agents regularly, 51% use them daily, and roughly 41% of new code is AI-generated—offered as the figure meant to end the "is this real yet" argument for execs and colleagues who haven't made the jump yet (*"The figure for everyone else"*).

### Evidence r26

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 8. Where to Start · lines 76–76

> - **The closing thesis:** AI amplifies whatever engineering culture it lands in—the good parts and the bad parts both. Generation is mostly solved; what's left, and worth getting good at, is specification and verification, and the systems that hold them together (*"Where to start"*).

### Evidence r28

[[AI Engineer - Raw/The New Software Lifecycle — Addy Osmani|Source note]] · 8. Where to Start · lines 81–81

> This article directly covers Addy Osmani's distilled takeaways from Google's "The New SDLC With Vibe Coding" whitepaper: the 10%-model/90%-harness framing backed by benchmark evidence, static-vs-dynamic context engineering as a cost lever, verification (tests + output/trajectory evals) as what separates vibe coding from engineering, how each SDLC phase compresses unevenly, total-cost-of-ownership economics, and the collapse of the prototype-to-production-agent pipeline via Google's Agents CLI.

### Evidence s01

[[AI Engineer - Structured/The New Software Lifecycle — Addy Osmani|Source note]] · Overview · lines 13–13

> This is Osmani's own curated pull-out of the ideas he considers most load-bearing from a Google whitepaper he co-wrote, skipping the "Day 1" basics (what an agent is, what vibe coding means) in favor of six specific ideas plus reusable figures: agents are mostly harness, not model; context engineering is the financial lever that decides your bill; verification is what separates vibe coding from engineering; each SDLC phase compresses unevenly; total cost of ownership (not velocity) is the real economic metric; and the same terminal workflow that produces a throwaway script can now produce a production agent.

<!-- kg-data
{
  "id": "osmani-new-software-lifecycle",
  "raw": "The New Software Lifecycle — Addy Osmani.md",
  "title": "The New Software Lifecycle",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/new-sdlc-vibe-coding/",
  "published": "2026-06-16",
  "entities": {
    "osmani-new-lifecycle-article": [
      "The New Software Lifecycle",
      "artifact",
      "Osmani's distillation of the Google whitepaper on agentic software delivery."
    ],
    "new-sdlc-whitepaper": [
      "The New SDLC With Vibe Coding",
      "artifact",
      "Google whitepaper co-authored by Osmani, Shubham Saboo, and Sokratis Kartakis."
    ],
    "shubham-saboo": [
      "Shubham Saboo",
      "person",
      "Co-author of the whitepaper."
    ],
    "sokratis-kartakis": [
      "Sokratis Kartakis",
      "person",
      "Co-author of the whitepaper."
    ],
    "harness-model-split": [
      "Harness contribution framing",
      "concept",
      "Whitepaper's rough 10 percent model and 90 percent harness characterization."
    ],
    "terminal-bench-2": [
      "Terminal-Bench 2.0",
      "benchmark",
      "Terminal task benchmark used in cited fixed-model harness comparisons."
    ],
    "sdlc-harness-rank-case": [
      "Fixed-model harness leaderboard comparison",
      "experiment",
      "Cited case where agent rank improved from outside the top thirty into the top five after harness changes."
    ],
    "langchain-harness-score-case": [
      "LangChain fixed-model harness experiment",
      "experiment",
      "Reported Terminal-Bench score increase after changing prompts, tools, and middleware while holding the model fixed."
    ],
    "harness-configuration-failure": [
      "Agent harness configuration failure",
      "problem",
      "Failure from absent tools, inadequate constraints, excessive context, or missing safeguards."
    ],
    "agent-context-loading": [
      "Agent context loading",
      "method",
      "Choose which instructions, knowledge, memory, examples, tools, and constraints to supply at each turn."
    ],
    "static-agent-context": [
      "Static agent context",
      "artifact",
      "Context loaded routinely, such as system rules and global memory."
    ],
    "dynamic-agent-context": [
      "Dynamic agent context",
      "artifact",
      "Context loaded on demand, such as a skill, tool result, or retrieved passage."
    ],
    "agent-skill-progressive-disclosure": [
      "Progressive disclosure for agent skills",
      "method",
      "Show metadata early, load matched skill instructions, and retrieve references only as needed."
    ],
    "skill-metadata-load": [
      "Expose listed skill metadata",
      "step",
      "Make skill name and summary visible before receiving a task."
    ],
    "skill-body-load": [
      "Load matched skill instructions",
      "step",
      "Read a skill's full instructions after matching the task."
    ],
    "skill-reference-load": [
      "Retrieve supporting references",
      "step",
      "Read associated files when execution needs them."
    ],
    "agent-context-cost": [
      "Agent context cost",
      "metric",
      "Token consumption and expense of supplying context during agent execution."
    ],
    "agent-output-evaluation": [
      "Agent output evaluation",
      "method",
      "Evaluate the correctness or quality of the final answer or artifact."
    ],
    "agent-trajectory-evaluation": [
      "Agent trajectory evaluation",
      "method",
      "Evaluate intermediate actions and evidence from how the agent reaches its result."
    ],
    "agent-verification-rubric": [
      "Agent evaluation rubric",
      "artifact",
      "Criteria that make outcome or trajectory checks repeatable across cases."
    ],
    "agentic-requirements-work": [
      "Agent-assisted requirements work",
      "activity",
      "Turn a conversation into a specification and a runnable first artifact."
    ],
    "agent-architecture-decision": [
      "Architecture trade-off decision",
      "activity",
      "Choose and document structural trade-offs under business context."
    ],
    "agent-assisted-maintenance": [
      "Agent-assisted maintenance",
      "activity",
      "Understand, refactor, migrate, or modernize existing software with agent support."
    ],
    "sdlc-specification-bottleneck": [
      "Specification quality bottleneck",
      "problem",
      "Requirements, architecture, and verification remain judgment-heavy as implementation accelerates."
    ],
    "ai-implementation-surveys": [
      "AI implementation productivity surveys cited by Osmani",
      "result",
      "Reported survey range for productivity gains, with sample details unspecified in the vault passage."
    ],
    "metr-experienced-developer-study": [
      "METR experienced-developer productivity study",
      "experiment",
      "Study cited for slower completion on some tasks when review and fixes count."
    ],
    "sdlc-feature-last-mile": [
      "Agent-built feature last mile",
      "problem",
      "Edge cases and system seams still depend on context an agent may lack."
    ],
    "agent-total-cost-of-ownership": [
      "Agentic software total cost of ownership",
      "metric",
      "Upfront and continuing cost including context, verification, maintenance, and remediation."
    ],
    "model-capability-routing": [
      "Model capability routing",
      "method",
      "Use stronger models for hard reasoning and cheaper models for suitable routine work."
    ],
    "agent-engineering-cost-illustration": [
      "Illustrative cost crossover",
      "artifact",
      "Whitepaper example of how recurring per-feature costs might change with structured engineering investment."
    ],
    "google-agents-cli": [
      "Google Agents CLI",
      "implementation",
      "Command-line interface for scaffolding, implementing, evaluating, and deploying agents from a coding-agent workflow."
    ],
    "google-agent-engine": [
      "Google Agent Engine",
      "environment",
      "Managed runtime used by Google Agents CLI's deployment example."
    ],
    "agent-to-agent-protocol": [
      "Agent2Agent protocol",
      "technology",
      "A2A protocol for coordination between agents."
    ],
    "agents-cli-delivery": [
      "Agents CLI deployment workflow",
      "process",
      "Single workflow taking an agent from a requirements request through evaluation and deployment."
    ],
    "agents-cli-scaffold": [
      "Scaffold requested agent",
      "step",
      "Generate project structure and agent code for the stated objective."
    ],
    "agents-cli-evaluate": [
      "Generate and run evaluations",
      "step",
      "Evaluate the resulting agent on tests or a supplied dataset."
    ],
    "agents-cli-deploy": [
      "Deploy evaluated agent",
      "step",
      "Publish the agent to a managed runtime and report the result."
    ],
    "anthropic-compiler-experiment": [
      "Anthropic multi-agent C compiler experiment",
      "experiment",
      "Reported agent team built a working C compiler in Rust with people directing and reviewing."
    ],
    "agent-collaboration-conductor": [
      "Conductor collaboration mode",
      "method",
      "Work synchronously with an agent inside the IDE for exploratory work."
    ],
    "agent-collaboration-orchestrator": [
      "Orchestrator collaboration mode",
      "method",
      "Delegate a well-specified goal asynchronously and review the result."
    ],
    "agent-coding-adoption-report": [
      "Early-2026 coding-agent adoption figures",
      "result",
      "Usage and code-generation shares presented in Osmani's article."
    ],
    "sdlc-eval-improvement-loop": [
      "Agent evaluation improvement loop",
      "process",
      "Use benchmark and production failures to revise prompts or tools and check for regressions."
    ],
    "sdlc-eval-run": [
      "Run benchmark",
      "step",
      "Measure agent behavior against repeated test cases."
    ],
    "sdlc-eval-cluster": [
      "Cluster agent failures",
      "step",
      "Group observed failures by common cause or symptom."
    ],
    "sdlc-eval-repair": [
      "Revise the prompt or tool",
      "step",
      "Modify the harness element associated with the clustered issue."
    ],
    "sdlc-eval-regression": [
      "Check evaluation regressions",
      "step",
      "Test the revision against the regression suite."
    ],
    "sdlc-eval-monitor": [
      "Monitor live behavior",
      "step",
      "Watch production for new failure cases."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "osmani-new-lifecycle-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "addy-osmani",
      "author_of",
      "new-sdlc-whitepaper",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "shubham-saboo",
      "author_of",
      "new-sdlc-whitepaper",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "sokratis-kartakis",
      "author_of",
      "new-sdlc-whitepaper",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "osmani-new-lifecycle-article",
      "uses",
      "new-sdlc-whitepaper",
      "reported",
      [
        "r02",
        "r03",
        "r28",
        "s01"
      ]
    ],
    [
      "new-sdlc-whitepaper",
      "proposes",
      "harness-model-split",
      "proposal",
      [
        "r03",
        "r04",
        "r28",
        "s01"
      ]
    ],
    [
      "agent-harness",
      "uses",
      "model-context-protocol",
      "description",
      [
        "r04"
      ],
      {
        "other_components": [
          "instructions",
          "sandbox",
          "orchestration",
          "hooks",
          "observability"
        ]
      }
    ],
    [
      "sdlc-harness-rank-case",
      "uses",
      "terminal-bench-2",
      "reported",
      [
        "r05"
      ],
      {
        "design": "Hold the model fixed and change the harness."
      }
    ],
    [
      "langchain-harness-score-case",
      "uses",
      "terminal-bench-2",
      "reported",
      [
        "r05"
      ],
      {
        "design": "Hold the model fixed and change the system prompt, tools, and middleware."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "warns_about",
      "harness-configuration-failure",
      "recommendation",
      [
        "r06"
      ],
      {
        "action": "Check the harness when debugging before attributing failure to model capability."
      }
    ],
    [
      "agent-context-loading",
      "uses",
      "static-agent-context",
      "definition",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "agent-context-loading",
      "uses",
      "dynamic-agent-context",
      "definition",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "agent-context-loading",
      "modifies",
      "agent-context-cost",
      "description",
      [
        "r03",
        "r07",
        "r08",
        "r28",
        "s01"
      ],
      {
        "scope": "Too much always-loaded context raises spend and can obscure signal. Too little can omit required rules."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "proposes",
      "agent-context-loading",
      "recommendation",
      [
        "r08"
      ],
      {
        "practice": "Version and review the division between static and dynamic context."
      }
    ],
    [
      "dynamic-agent-context",
      "uses",
      "agent-skill-progressive-disclosure",
      "description",
      [
        "r09"
      ]
    ],
    [
      "software-delivery-lifecycle",
      "uses",
      "software-behavior-test",
      "recommendation",
      [
        "r10",
        "r11",
        "r28"
      ],
      {
        "scope": "Deterministic input and output correctness."
      }
    ],
    [
      "agent-output-evaluation",
      "uses",
      "agent-verification-rubric",
      "recommendation",
      [
        "r11",
        "r12"
      ]
    ],
    [
      "agent-trajectory-evaluation",
      "uses",
      "agent-verification-rubric",
      "recommendation",
      [
        "r11",
        "r12"
      ],
      {
        "scope": "Check decisions and tools, including whether the agent skipped necessary verification."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "warns_about",
      "sdlc-specification-bottleneck",
      "description",
      [
        "r13",
        "r26",
        "r28"
      ],
      {
        "scope": "Requirements, architecture and verification compress less than implementation."
      }
    ],
    [
      "software-delivery-lifecycle",
      "uses",
      "agentic-requirements-work",
      "description",
      [
        "r14"
      ],
      {
        "outputs": [
          "specification",
          "early working prototype"
        ]
      }
    ],
    [
      "software-delivery-lifecycle",
      "uses",
      "agent-architecture-decision",
      "description",
      [
        "r15"
      ]
    ],
    [
      "agent-architecture-decision",
      "requires",
      "human-engineering-judgment",
      "recommendation",
      [
        "r15"
      ],
      {
        "example": "Business context needed for consistency and availability trade-offs."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "uses",
      "ai-implementation-surveys",
      "reported",
      [
        "r16"
      ]
    ],
    [
      "osmani-new-lifecycle-article",
      "uses",
      "metr-experienced-developer-study",
      "reported",
      [
        "r16"
      ]
    ],
    [
      "software-delivery-lifecycle",
      "uses",
      "sdlc-eval-improvement-loop",
      "recommendation",
      [
        "r17"
      ]
    ],
    [
      "software-delivery-lifecycle",
      "uses",
      "agent-assisted-maintenance",
      "description",
      [
        "r18"
      ]
    ],
    [
      "osmani-new-lifecycle-article",
      "warns_about",
      "sdlc-feature-last-mile",
      "description",
      [
        "r19"
      ],
      {
        "scope": "80/20 framing is a heuristic for early progress and remaining integration or context work."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "proposes",
      "agent-total-cost-of-ownership",
      "recommendation",
      [
        "r20",
        "r28"
      ]
    ],
    [
      "model-capability-routing",
      "optimizes",
      "agent-total-cost-of-ownership",
      "recommendation",
      [
        "r21"
      ],
      {
        "routing": "Stronger reasoning for difficult tasks and cheaper models for suitable routine checks."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "uses",
      "agent-engineering-cost-illustration",
      "illustration",
      [
        "r21"
      ]
    ],
    [
      "google-agents-cli",
      "implements",
      "agents-cli-delivery",
      "description",
      [
        "r22",
        "r28"
      ]
    ],
    [
      "agents-cli-deploy",
      "runs_in",
      "google-agent-engine",
      "illustration",
      [
        "r22"
      ]
    ],
    [
      "agents-cli-delivery",
      "uses",
      "model-context-protocol",
      "illustration",
      [
        "r22"
      ],
      {
        "scope": "Tool connections."
      }
    ],
    [
      "agents-cli-delivery",
      "uses",
      "agent-to-agent-protocol",
      "illustration",
      [
        "r22"
      ],
      {
        "scope": "Agent-to-agent handoff."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "uses",
      "anthropic-compiler-experiment",
      "reported",
      [
        "r23"
      ],
      {
        "scope": "People set direction and reviewed. Agents wrote the compiler."
      }
    ],
    [
      "agent-collaboration-conductor",
      "addresses",
      "agentic-requirements-work",
      "recommendation",
      [
        "r24"
      ],
      {
        "scope": "Useful for exploring unfamiliar code in real time."
      }
    ],
    [
      "agent-collaboration-orchestrator",
      "supports",
      "agent-assisted-maintenance",
      "recommendation",
      [
        "r24"
      ],
      {
        "examples": "Well-specified migrations or test generation."
      }
    ],
    [
      "osmani-new-lifecycle-article",
      "uses",
      "agent-coding-adoption-report",
      "reported",
      [
        "r25"
      ]
    ],
    [
      "agent-skill-progressive-disclosure",
      "has_step",
      "skill-metadata-load",
      "description",
      [
        "r09"
      ]
    ],
    [
      "agent-skill-progressive-disclosure",
      "has_step",
      "skill-body-load",
      "description",
      [
        "r09"
      ]
    ],
    [
      "agent-skill-progressive-disclosure",
      "has_step",
      "skill-reference-load",
      "description",
      [
        "r09"
      ]
    ],
    [
      "skill-metadata-load",
      "branches_to",
      "skill-body-load",
      "description",
      [
        "r09"
      ],
      {
        "workflow": "agent-skill-progressive-disclosure",
        "condition": "A task matches the skill."
      }
    ],
    [
      "skill-body-load",
      "branches_to",
      "skill-reference-load",
      "description",
      [
        "r09"
      ],
      {
        "workflow": "agent-skill-progressive-disclosure",
        "condition": "The execution needs supporting material."
      }
    ],
    [
      "sdlc-eval-improvement-loop",
      "has_step",
      "sdlc-eval-run",
      "description",
      [
        "r17"
      ]
    ],
    [
      "sdlc-eval-improvement-loop",
      "has_step",
      "sdlc-eval-cluster",
      "description",
      [
        "r17"
      ]
    ],
    [
      "sdlc-eval-run",
      "precedes",
      "sdlc-eval-cluster",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "sdlc-eval-improvement-loop"
      }
    ],
    [
      "sdlc-eval-improvement-loop",
      "has_step",
      "sdlc-eval-repair",
      "description",
      [
        "r17"
      ]
    ],
    [
      "sdlc-eval-cluster",
      "precedes",
      "sdlc-eval-repair",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "sdlc-eval-improvement-loop"
      }
    ],
    [
      "sdlc-eval-improvement-loop",
      "has_step",
      "sdlc-eval-regression",
      "description",
      [
        "r17"
      ]
    ],
    [
      "sdlc-eval-repair",
      "precedes",
      "sdlc-eval-regression",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "sdlc-eval-improvement-loop"
      }
    ],
    [
      "sdlc-eval-improvement-loop",
      "has_step",
      "sdlc-eval-monitor",
      "description",
      [
        "r17"
      ]
    ],
    [
      "sdlc-eval-regression",
      "precedes",
      "sdlc-eval-monitor",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "sdlc-eval-improvement-loop"
      }
    ],
    [
      "sdlc-eval-monitor",
      "repeats",
      "sdlc-eval-run",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "sdlc-eval-improvement-loop",
        "condition": "Production produces a new failure case."
      }
    ],
    [
      "agents-cli-delivery",
      "has_step",
      "agents-cli-scaffold",
      "description",
      [
        "r22"
      ]
    ],
    [
      "agents-cli-delivery",
      "has_step",
      "agents-cli-evaluate",
      "description",
      [
        "r22"
      ]
    ],
    [
      "agents-cli-scaffold",
      "precedes",
      "agents-cli-evaluate",
      "description",
      [
        "r22"
      ],
      {
        "workflow": "agents-cli-delivery"
      }
    ],
    [
      "agents-cli-delivery",
      "has_step",
      "agents-cli-deploy",
      "description",
      [
        "r22"
      ]
    ],
    [
      "agents-cli-evaluate",
      "precedes",
      "agents-cli-deploy",
      "description",
      [
        "r22"
      ],
      {
        "workflow": "agents-cli-delivery"
      }
    ],
    [
      "harness-model-split",
      "has_value",
      {
        "value": 10,
        "unit": "percent",
        "datatype": "integer"
      },
      "illustration",
      [
        "r04"
      ],
      {
        "metric": "model contribution",
        "scope": "Whitepaper characterization.",
        "approximate": true
      }
    ],
    [
      "harness-model-split",
      "has_value",
      {
        "value": 90,
        "unit": "percent",
        "datatype": "integer"
      },
      "illustration",
      [
        "r04"
      ],
      {
        "metric": "harness contribution",
        "scope": "Whitepaper characterization.",
        "approximate": true
      }
    ],
    [
      "sdlc-harness-rank-case",
      "has_value",
      {
        "value": 30,
        "unit": "leaderboard rank",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "pre-change rank",
        "comparison": "outside top"
      }
    ],
    [
      "sdlc-harness-rank-case",
      "has_value",
      {
        "value": 5,
        "unit": "leaderboard rank",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "post-change rank",
        "comparison": "inside top"
      }
    ],
    [
      "langchain-harness-score-case",
      "has_value",
      {
        "value": 13.7,
        "unit": "benchmark points",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "score increase",
        "scope": "Prompt, tools and middleware changed. Model held fixed."
      }
    ],
    [
      "ai-implementation-surveys",
      "has_value",
      {
        "value": 25,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r16"
      ],
      {
        "metric": "reported productivity gain",
        "bound": "lower",
        "scope": "Cited surveys."
      }
    ],
    [
      "ai-implementation-surveys",
      "has_value",
      {
        "value": 39,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r16"
      ],
      {
        "metric": "reported productivity gain",
        "bound": "upper",
        "scope": "Cited surveys."
      }
    ],
    [
      "metr-experienced-developer-study",
      "has_value",
      {
        "value": 19,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r16"
      ],
      {
        "metric": "reported slowdown",
        "scope": "Experienced developers on some tasks, including review and fixes."
      }
    ],
    [
      "agent-engineering-cost-illustration",
      "has_value",
      {
        "value": 3,
        "unit": "times per-feature cost",
        "datatype": "integer"
      },
      "illustration",
      [
        "r21"
      ],
      {
        "metric": "illustrative relative cost",
        "bound": "lower",
        "scope": "Illustrative crossover scenario."
      }
    ],
    [
      "agent-engineering-cost-illustration",
      "has_value",
      {
        "value": 10,
        "unit": "times per-feature cost",
        "datatype": "integer"
      },
      "illustration",
      [
        "r21"
      ],
      {
        "metric": "illustrative relative cost",
        "bound": "upper",
        "scope": "Illustrative crossover scenario."
      }
    ],
    [
      "anthropic-compiler-experiment",
      "has_value",
      {
        "value": 2,
        "unit": "weeks",
        "datatype": "integer"
      },
      "reported",
      [
        "r23"
      ],
      {
        "metric": "development time",
        "scope": "Anthropic multi-agent C compiler experiment."
      }
    ],
    [
      "agent-coding-adoption-report",
      "has_value",
      {
        "value": 85,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r25"
      ],
      {
        "metric": "professional developers using coding agents regularly",
        "scope": "Early-2026 figures reported by Osmani. The vault passage does not state the underlying sampling methods."
      }
    ],
    [
      "agent-coding-adoption-report",
      "has_value",
      {
        "value": 51,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r25"
      ],
      {
        "metric": "professional developers using coding agents daily",
        "scope": "Early-2026 figures reported by Osmani. The vault passage does not state the underlying sampling methods."
      }
    ],
    [
      "agent-coding-adoption-report",
      "has_value",
      {
        "value": 41,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r25"
      ],
      {
        "metric": "new code reported as AI-generated",
        "scope": "Early-2026 figures reported by Osmani. The vault passage does not state the underlying sampling methods.",
        "approximate": true
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category and canonical article link."
    ],
    "r27": [
      "metadata",
      "Vault category and canonical article link."
    ],
    "s02": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s03": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s04": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s05": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s06": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s07": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s08": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s09": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s10": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s11": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s12": [
      "navigation",
      "Section list and topic navigation."
    ]
  },
  "raw_sha256": "ddff6d49ed639e9b85565e2daf93d0d1567efca793285522d1ecda68c417c8a6",
  "summary_sha256": "1d115ccfc6caab549059ffc7ad4ad68514926bcc351457744a06a10f88db5b67"
}
-->
