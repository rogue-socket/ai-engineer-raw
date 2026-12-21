---
type: kg-source
kg_id: zazencodes-repo-local-factory
document_key: "youtube:ctoaIC4LHmI"
raw_sha256: 5b9bb15fa0711e8778df069ee492f3f339cb9d8765da881d4b887938e3c85113
summary_sha256: 51fc7f8a912ec135a1af91f5969f8d77744a35340f23e0dc15da91ac841e94a3
source_kind: talk
tags: ["kg/source", "source/talk", "topic/software-factories", "topic/orchestration", "topic/agent-harnesses"]
source_url: "https://www.youtube.com/watch?v=ctoaIC4LHmI"
published: "2026-10-07"
---
# Build Your Own AI Software Factory with Claude Code

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Raw note]] · [[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Structured note]]

[Published source](https://www.youtube.com/watch?v=ctoaIC4LHmI)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazencodes|ZazenCodes]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/zazencodes-factory-video|Build Your Own AI Software Factory with Claude Code]] · reported · [[#Evidence r01|r01]] ^a-544f79bc3099
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazencodes-factory-video|Build Your Own AI Software Factory with Claude Code]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] · illustration · [[#Evidence r02|r02]] [[#Evidence r13|r13]] [[#Evidence s01|s01]] ^a-623bc092def0
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · description · scope = Automates specification, implementation, review, and routing between deterministic stages. · history = The video traces factory ideas to Bob Beamer in 1968 and later CI/CD. · [[#Evidence r02|r02]] [[#Evidence r13|r13]] [[#Evidence s01|s01]] ^a-417a76106e40
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code|Claude Code]] · description · [[#Evidence r02|r02]] ^a-2418c649fe09
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-command|ZazenCodes /factory skill]] · description · [[#Evidence r03|r03]] [[#Evidence r09|r09]] ^a-1240469939c9
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-command|ZazenCodes /factory skill]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · description · [[#Evidence r03|r03]] [[#Evidence r08|r08]] [[#Evidence s03|s03]] ^a-aff44d97bb1b
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-local-state-directory|ZazenCodes factory state directory]] · description · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r13|r13]] [[#Evidence s04|s04]] ^a-ddd2db46f043
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-local-state-directory|ZazenCodes factory state directory]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-state-artifact|External loop state]] · definition · [[#Evidence r04|r04]] [[#Evidence s04|s04]] ^a-9ce71ec2331a
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-dashboard|ZazenCodes factory dashboard]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-local-state-directory|ZazenCodes factory state directory]] · description · displays = ['active jobs', 'rework', 'needs human'] · [[#Evidence r04|r04]] [[#Evidence r13|r13]] [[#Evidence s04|s04]] [[#Evidence s08|s08]] ^a-3d790e74bceb
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-local-state-directory|ZazenCodes factory state directory]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-transient-state-policy|ZazenCodes transient factory artifact policy]] · description · purpose = Keep transient text out of application file searches and version history. · backup = Optional cloud storage. · [[#Evidence r05|r05]] ^a-636bf34ab524
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · [[#Evidence r06|r06]] [[#Evidence s10|s10]] ^a-a82cfe43bcb6
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-command|ZazenCodes /factory skill]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/opus-5-5|Claude Opus 5.5]] · reported · scope = High effort for scaffolding and nuanced orchestration or escalation. · [[#Evidence r06|r06]] [[#Evidence s10|s10]] ^a-319518fd7b3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sonnet-5-5|Claude Sonnet 5.5]] · reported · scope = Explores less expensive and lower-effort execution. · [[#Evidence r06|r06]] [[#Evidence s10|s10]] ^a-2bb2583848f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · reported · scope = One checkout per parallel session, demonstrated with separate tmux panes. · [[#Evidence r07|r07]] [[#Evidence r13|r13]] [[#Evidence s05|s05]] [[#Evidence s09|s09]] ^a-e0f9be04c1d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-merge|Merge an approved change]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-transient-state-policy|ZazenCodes transient factory artifact policy]] · reported · failure example = A dirty backlog.md or clean-working-tree precondition could block merge. · [[#Evidence r07|r07]] ^a-cf60018a317c
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · review specialties = ['security', 'UX', 'UI design', 'code'] · [[#Evidence r03|r03]] [[#Evidence s03|s03]] ^a-705060e4f057
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|Escalate a sensitive change]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · description · risky examples = ['billing', 'course access', 'blog-cache invalidation'] · prompt = A person approves through the project /factory skill. · [[#Evidence r08|r08]] [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-d669a86324b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazencodes-factory-video|Build Your Own AI Software Factory with Claude Code]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-incremental-factory-rollout|Incremental local factory rollout]] · recommendation · reason = A concise owned pipeline makes routing, escalation, and merge requirements visible and adjustable. · [[#Evidence r09|r09]] [[#Evidence s02|s02]] [[#Evidence s11|s11]] ^a-6a9c6306891e
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/event-driven-factory-dispatch|Event-driven factory dispatch]] · proposal · future triggers = ['GitHub issues', 'Slack', 'Sentry', 'CPU and memory'] · current triggers = Manual feature prompt or /factory next. · [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-8d04aad8ec34
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-production-feedback|Factory production monitoring feedback]] · proposal · future scope = Production bug intake, post-deploy monitoring and potential rollback support. · [[#Evidence r10|r10]] [[#Evidence s07|s07]] ^a-520f52f9d988
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-cost-tradeoff|ZazenCodes factory cost trade-off]] · reported · billing = Video says subscription rather than usage-based API billing. · [[#Evidence r11|r11]] [[#Evidence s12|s12]] ^a-73f1e2b05547
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-cost-tradeoff|ZazenCodes factory cost trade-off]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · description · driver = Extra contexts and information passed between specialists use tokens. · [[#Evidence r11|r11]] [[#Evidence s12|s12]] ^a-1aa6cd7f1c33
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-local-state-directory|ZazenCodes factory state directory]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-local-state-durability-limit|Repository-local Markdown state durability limit]] · description · [[#Evidence s12|s12]] ^a-3210cc4a62f2
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-spec|Write a feature specification]] · description · [[#Evidence r03|r03]] ^a-e450d087adc1
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-build|Implement the specification]] · description · [[#Evidence r03|r03]] ^a-fecce6d79f85
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] · description · [[#Evidence r03|r03]] ^a-48a27ac2b3f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] · description · [[#Evidence r03|r03]] ^a-653df1ecf338
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|Escalate a sensitive change]] · description · [[#Evidence r08|r08]] ^a-2aa951b405f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-merge|Merge an approved change]] · description · [[#Evidence r08|r08]] ^a-46d030fd628c
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-spec|Write a feature specification]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-build|Implement the specification]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · [[#Evidence r03|r03]] ^a-445b2247003b
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-build|Implement the specification]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · [[#Evidence r03|r03]] ^a-e185e59649fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Review has a result ready for approval handling. · [[#Evidence r03|r03]] [[#Evidence r08|r08]] ^a-006c04c87fa4
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|Escalate a sensitive change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = The change is high-risk or a human judgment boundary is reached. · [[#Evidence r03|r03]] [[#Evidence r08|r08]] ^a-48953ec6cdf3
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-merge|Merge an approved change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Approval rules allow an automatic merge for this reviewed change. · [[#Evidence r03|r03]] [[#Evidence r08|r08]] ^a-df665ffc6fa2
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|Escalate a sensitive change]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-merge|Merge an approved change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = An authorized person approves and merge requirements still hold. · [[#Evidence r03|r03]] [[#Evidence r08|r08]] ^a-9806b92c48b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-build|Implement the specification]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Review requests changes and the rework cap has not been reached. · [[#Evidence r03|r03]] [[#Evidence s08|s08]] ^a-f10a751e5b52
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has value** 2 review rework rounds · illustration · metric = illustrative rework cap · [[#Evidence r03|r03]] ^a-1b91ce2ddac6

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-544f79bc3099|a-544f79bc3099]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-623bc092def0|a-623bc092def0]] [[#^a-417a76106e40|a-417a76106e40]] [[#^a-2418c649fe09|a-2418c649fe09]]
- r03 · Raw 13–13 · 1. Factory Architecture: Orchestrator, Sub-Agents & State · [[#Evidence r03|evidence]] for [[#^a-1240469939c9|a-1240469939c9]] [[#^a-aff44d97bb1b|a-aff44d97bb1b]] [[#^a-705060e4f057|a-705060e4f057]] [[#^a-e450d087adc1|a-e450d087adc1]] [[#^a-fecce6d79f85|a-fecce6d79f85]] [[#^a-48a27ac2b3f7|a-48a27ac2b3f7]] [[#^a-653df1ecf338|a-653df1ecf338]] [[#^a-445b2247003b|a-445b2247003b]] [[#^a-e185e59649fd|a-e185e59649fd]] [[#^a-006c04c87fa4|a-006c04c87fa4]] [[#^a-48953ec6cdf3|a-48953ec6cdf3]] [[#^a-df665ffc6fa2|a-df665ffc6fa2]] [[#^a-9806b92c48b6|a-9806b92c48b6]] [[#^a-f10a751e5b52|a-f10a751e5b52]] [[#^a-1b91ce2ddac6|a-1b91ce2ddac6]]
- r04 · Raw 15–15 · 1. Factory Architecture: Orchestrator, Sub-Agents & State · [[#Evidence r04|evidence]] for [[#^a-ddd2db46f043|a-ddd2db46f043]] [[#^a-9ce71ec2331a|a-9ce71ec2331a]] [[#^a-3d790e74bceb|a-3d790e74bceb]]
- r05 · Raw 17–17 · 1. Factory Architecture: Orchestrator, Sub-Agents & State · [[#Evidence r05|evidence]] for [[#^a-ddd2db46f043|a-ddd2db46f043]] [[#^a-636bf34ab524|a-636bf34ab524]]
- r06 · Raw 22–22 · 2. Model Routing, Effort Settings & Git Worktree Parallelism · [[#Evidence r06|evidence]] for [[#^a-a82cfe43bcb6|a-a82cfe43bcb6]] [[#^a-319518fd7b3c|a-319518fd7b3c]] [[#^a-2bb2583848f7|a-2bb2583848f7]]
- r07 · Raw 24–24 · 2. Model Routing, Effort Settings & Git Worktree Parallelism · [[#Evidence r07|evidence]] for [[#^a-e0f9be04c1d6|a-e0f9be04c1d6]] [[#^a-cf60018a317c|a-cf60018a317c]]
- r08 · Raw 26–26 · 2. Model Routing, Effort Settings & Git Worktree Parallelism · [[#Evidence r08|evidence]] for [[#^a-aff44d97bb1b|a-aff44d97bb1b]] [[#^a-d669a86324b7|a-d669a86324b7]] [[#^a-2aa951b405f6|a-2aa951b405f6]] [[#^a-46d030fd628c|a-46d030fd628c]] [[#^a-006c04c87fa4|a-006c04c87fa4]] [[#^a-48953ec6cdf3|a-48953ec6cdf3]] [[#^a-df665ffc6fa2|a-df665ffc6fa2]] [[#^a-9806b92c48b6|a-9806b92c48b6]]
- r09 · Raw 31–31 · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · [[#Evidence r09|evidence]] for [[#^a-1240469939c9|a-1240469939c9]] [[#^a-6a9c6306891e|a-6a9c6306891e]]
- r10 · Raw 33–33 · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · [[#Evidence r10|evidence]] for [[#^a-8d04aad8ec34|a-8d04aad8ec34]] [[#^a-520f52f9d988|a-520f52f9d988]]
- r11 · Raw 35–35 · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · [[#Evidence r11|evidence]] for [[#^a-73f1e2b05547|a-73f1e2b05547]] [[#^a-1aa6cd7f1c33|a-1aa6cd7f1c33]]
- r12 · Raw 38–38 · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · metadata · Direct link to the video.
- r13 · Raw 42–42 · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · [[#Evidence r13|evidence]] for [[#^a-623bc092def0|a-623bc092def0]] [[#^a-417a76106e40|a-417a76106e40]] [[#^a-ddd2db46f043|a-ddd2db46f043]] [[#^a-3d790e74bceb|a-3d790e74bceb]] [[#^a-e0f9be04c1d6|a-e0f9be04c1d6]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-623bc092def0|a-623bc092def0]] [[#^a-417a76106e40|a-417a76106e40]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-6a9c6306891e|a-6a9c6306891e]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-aff44d97bb1b|a-aff44d97bb1b]] [[#^a-705060e4f057|a-705060e4f057]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-ddd2db46f043|a-ddd2db46f043]] [[#^a-9ce71ec2331a|a-9ce71ec2331a]] [[#^a-3d790e74bceb|a-3d790e74bceb]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-e0f9be04c1d6|a-e0f9be04c1d6]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-d669a86324b7|a-d669a86324b7]]
- s07 · Structured 32–32 · Key concepts and mechanisms · [[#Evidence s07|evidence]] for [[#^a-8d04aad8ec34|a-8d04aad8ec34]] [[#^a-520f52f9d988|a-520f52f9d988]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-3d790e74bceb|a-3d790e74bceb]] [[#^a-d669a86324b7|a-d669a86324b7]] [[#^a-f10a751e5b52|a-f10a751e5b52]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-e0f9be04c1d6|a-e0f9be04c1d6]]
- s10 · Structured 38–38 · Evidence and examples · [[#Evidence s10|evidence]] for [[#^a-a82cfe43bcb6|a-a82cfe43bcb6]] [[#^a-319518fd7b3c|a-319518fd7b3c]] [[#^a-2bb2583848f7|a-2bb2583848f7]]
- s11 · Structured 42–42 · Practical implications · [[#Evidence s11|evidence]] for [[#^a-6a9c6306891e|a-6a9c6306891e]]
- s12 · Structured 46–46 · Limitations and open questions · [[#Evidence s12|evidence]] for [[#^a-73f1e2b05547|a-73f1e2b05547]] [[#^a-1aa6cd7f1c33|a-1aa6cd7f1c33]] [[#^a-3210cc4a62f2|a-3210cc4a62f2]]
- s13 · Structured 50–50 · Knowledge graph · navigation · Topic index links.
- s14 · Structured 51–51 · Knowledge graph · navigation · Topic index links.

### Evidence r01

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Build Your Own AI Software Factory with Claude Code** (`[http://www.youtube.com/watch?v=ctoaIC4LHmI](http://www.youtube.com/watch?v=ctoaIC4LHmI)`), published on **2026-10-07** by **ZazenCodes** (28m 02s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · High-Level Overview · lines 7–7

> **ZazenCodes** demonstrates how to build a lightweight, repo-local **agentic software factory** inside an existing codebase using **Claude Code**, project skills, sub-agents, Markdown state/backlog files, and a simple observability dashboard [​[00:22](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=22)], [​[04:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=296)], [​[09:24](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=564)]. Tracing the software factory idea from Bob Beamer (1968) and 2010s/2020s CI/CD pipelines to AI-era workflows, he argues that what's new is automating unstructured cognitive work—specifying, implementing, reviewing, and routing changes—between deterministic stages while keeping human oversight at key gates [​[01:21](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=81)], [​[02:19](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=139)], [​[03:00](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=180)], [​[03:06](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=186)].

### Evidence r03

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 1. Factory Architecture: Orchestrator, Sub-Agents & State · lines 13–13

> - **Orchestrator + specialized sub-agents:** A project skill (`/factory`) acts as the orchestrator that routes a feature through distinct sub-agents: a **spec writer**, a **builder**, specialized **reviewers** (security, UX, UI design, code review—looping back for rework up to a cap like two rounds), and an **approver** that either merges or escalates to human review [​[01:26](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=86)], [​[05:09](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=309)], [​[07:20](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=440)], [​[09:58](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=598)].

### Evidence r04

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 1. Factory Architecture: Orchestrator, Sub-Agents & State · lines 15–15

> - **Markdown-backed state, backlog & observability dashboard:** Job artifacts, specs, build outputs, and a `backlog.md` file live inside a `factory/` directory, feeding a simple dashboard so you can track active jobs, rework loops, and items in a `needs human` state [​[04:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=296)], [​[08:40](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=520)], [​[09:24](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=564)], [​[11:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=716)].

### Evidence r05

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 1. Factory Architecture: Orchestrator, Sub-Agents & State · lines 17–17

> - **Gitignore & transient artifacts:** Because factory metadata files are text artifacts for state/visibility rather than core application code, he keeps them out of Git (via `.gitignore`) so they don't clutter fuzzy file searches, while noting they can be backed up to cloud storage if desired [​[15:19](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=919)], [​[15:35](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=935)], [​[15:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=956)].

### Evidence r06

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 2. Model Routing, Effort Settings & Git Worktree Parallelism · lines 22–22

> - **Mixing models & effort levels:** He uses **Opus 5.5** at high effort when scaffolding the factory and handling nuanced orchestration/escalation decisions, and experiments with **Sonnet 5.5** (including lower effort) for faster execution—noting that a smart orchestrator paired with faster/cheaper sub-agents or careful model selection shapes both speed and reliability [​[04:30](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=270)], [​[18:13](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1093)], [​[19:06](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1146)].

### Evidence r07

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 2. Model Routing, Effort Settings & Git Worktree Parallelism · lines 24–24

> - **Adding Git worktrees for parallel runs:** Initially, running multiple jobs at once collides without branch/worktree isolation [​[16:16](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=976)], [​[16:29](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=989)]. He extends the factory to use **Git worktrees** and runs multiple Claude sessions (e.g., in separate `tmux` panes) to process backlog features concurrently, while debugging edge cases like a clean working tree check or dirty `backlog.md` blocking merges [​[17:37](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1057)], [​[19:28](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1168)], [​[22:08](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1328)].

### Evidence r08

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 2. Model Routing, Effort Settings & Git Worktree Parallelism · lines 26–26

> - **Human escalation & approval gates:** Even when agents build and review autonomously, the approver escalates high-risk or sensitive changes (such as billing, course access, or blog cache invalidation) for human review before merging via `/factory approve` [​[07:37](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=457)], [​[13:28](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=808)], [​[21:45](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1305)].

### Evidence r09

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · lines 31–31

> - **Own a simple, tailored harness over hyped mega-skills:** Rather than adopting massive, complex third-party skill packs blindly, building your own concise project skill and sub-agents gives you transparency and control so you know how to tweak it when behavior isn't ideal (such as tightening or loosening escalation rules and merge preconditions) [​[19:43](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1183)], [​[21:25](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1285)], [​[22:08](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1328)].

### Evidence r10

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · lines 33–33

> - **Future triggers & closed-loop operations:** Beyond manual feature prompts or `/factory next`, he outlines expanding intake to **GitHub issues** or **Slack** and connecting **Sentry** and infrastructure/runtime metrics (CPU, memory) so the factory can ingest production bugs and even assist post-deployment monitoring or rollbacks [​[17:26](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1046)], [​[24:23](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1463)], [​[24:52](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1492)], [​[25:19](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1519)], [​[25:38](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1538)].

### Evidence r11

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · lines 35–35

> - **Token/cost awareness:** Multi-agent pipelines with sub-agents pass context back and forth and consume more tokens, so developers should weigh quality gains against token cost—noting his setup runs on a Claude subscription plan rather than pay-as-you-go API tokens [​[26:18](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1578)], [​[26:44](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1604)], [​[26:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1616)].

### Evidence r13

[[AI Engineer - Raw/Build Your Own AI Software Factory with Claude Code|Source note]] · 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs · lines 42–42

> This video directly demonstrates how to build a custom Claude Code software factory using skills, sub-agents, Markdown state files, a live dashboard, and Git worktrees for parallel feature execution.

### Evidence s01

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Overview · lines 20–20

> A repo-local implementation of an agentic software factory that coordinates specialized sub-agents through Markdown state, review loops, approval gates, dashboards, and Git worktrees.

### Evidence s02

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Central claim · lines 24–24

> A simple, owned factory harness is more useful than a large opaque skill pack: it makes routing, state, escalation, and trade-offs visible enough to adapt to a team’s needs.

### Evidence s03

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Orchestrated roles:** spec writer, builder, reviewers, and approver have explicit responsibilities and bounded rework.

### Evidence s04

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Markdown-backed state:** a local factory directory, backlog, artifacts, and dashboard make jobs inspectable.

### Evidence s05

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Worktree isolation:** parallel jobs need separate working copies and branch state.

### Evidence s06

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Risk gates:** high-risk or sensitive changes stop for human approval before merge.

### Evidence s07

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Key concepts and mechanisms · lines 32–32

> - **Closed-loop expansion:** issue, Slack, error, and runtime-metric triggers can become future intake signals.

### Evidence s08

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Evidence and examples · lines 36–36

> - The factory caps review/rework loops and exposes items that require a human.

### Evidence s09

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Evidence and examples · lines 37–37

> - Git worktrees and separate sessions enable concurrent backlog processing.

### Evidence s10

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Evidence and examples · lines 38–38

> - Model and effort choices are routed differently for orchestration and cheaper execution.

### Evidence s11

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Practical implications · lines 42–42

> Start with one observable pipeline in the repository, run a single job first, and only then add parallelism, external intake, and production feedback. Keep orchestration state easy to inspect.

### Evidence s12

[[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|Source note]] · Limitations and open questions · lines 46–46

> Markdown state and local dashboards are lightweight rather than a durable workflow engine. Parallel work and multi-agent context passing also raise operational and token costs.

<!-- kg-data
{
  "id": "zazencodes-repo-local-factory",
  "raw": "Build Your Own AI Software Factory with Claude Code.md",
  "title": "Build Your Own AI Software Factory with Claude Code",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=ctoaIC4LHmI",
  "published": "2026-10-07",
  "entities": {
    "zazencodes": [
      "ZazenCodes",
      "person",
      "Presenter demonstrating a repository-local software factory with Claude Code."
    ],
    "zazencodes-factory-video": [
      "Build Your Own AI Software Factory with Claude Code",
      "artifact",
      "Video about building and inspecting a repository-local software factory."
    ],
    "zazen-repo-factory": [
      "ZazenCodes repository-local factory",
      "implementation",
      "Claude Code implementation coordinating a specification, build, review and approval through repository-local state."
    ],
    "zazen-factory-command": [
      "ZazenCodes /factory skill",
      "implementation",
      "Project skill that routes work to specialist agents and exposes commands for backlog pickup and approval."
    ],
    "zazen-local-state-directory": [
      "ZazenCodes factory state directory",
      "artifact",
      "Markdown and output artifacts in factory/, including backlog.md, job specs and work results."
    ],
    "zazen-factory-dashboard": [
      "ZazenCodes factory dashboard",
      "implementation",
      "Local view of active jobs, rework loops, and the needs-human status."
    ],
    "zazen-factory-feature-loop": [
      "ZazenCodes feature change workflow",
      "process",
      "Specify a feature, build it, run specialist review, bound rework, and enforce risk-dependent merge authority."
    ],
    "zazen-factory-spec": [
      "Write a feature specification",
      "step",
      "Record what to build and what the change must satisfy."
    ],
    "zazen-factory-build": [
      "Implement the specification",
      "step",
      "Build the change within the designated checkout."
    ],
    "zazen-factory-review": [
      "Perform specialist verification",
      "step",
      "Check security, UX, UI design, or code concerns with review agents."
    ],
    "zazen-factory-approval": [
      "Assess release and merge eligibility",
      "step",
      "Classify whether the change can merge or needs human approval."
    ],
    "zazen-factory-human-review": [
      "Escalate a sensitive change",
      "step",
      "Wait for an authorized person to review and approve the change."
    ],
    "zazen-factory-merge": [
      "Merge an approved change",
      "step",
      "Merge the release-eligible outcome when the approval condition allows it."
    ],
    "zazen-factory-transient-state-policy": [
      "ZazenCodes transient factory artifact policy",
      "rule",
      "Ignore transient factory state in the application repository and optionally store a backup elsewhere."
    ],
    "sonnet-5-5": [
      "Claude Sonnet 5.5",
      "model",
      "Sonnet version identified in the ZazenCodes workflow demonstration."
    ],
    "zazen-factory-cost-tradeoff": [
      "ZazenCodes factory cost trade-off",
      "concept",
      "Weigh better review or implementation from specialists against additional tokens for separate contexts and handoffs."
    ],
    "zazen-incremental-factory-rollout": [
      "Incremental local factory rollout",
      "method",
      "Make a single observable job work before adding parallelism, external triggers, and production feedback."
    ],
    "zazen-local-state-durability-limit": [
      "Repository-local Markdown state durability limit",
      "problem",
      "Lightweight Markdown and dashboard state provide visibility but do not deliver the durability guarantees of a workflow engine."
    ]
  },
  "claims": [
    [
      "zazencodes",
      "author_of",
      "zazencodes-factory-video",
      "reported",
      [
        "r01"
      ]
    ],
    [
      "zazencodes-factory-video",
      "uses",
      "zazen-repo-factory",
      "illustration",
      [
        "r02",
        "r13",
        "s01"
      ]
    ],
    [
      "zazen-repo-factory",
      "implements",
      "agentic-software-factory",
      "description",
      [
        "r02",
        "r13",
        "s01"
      ],
      {
        "scope": "Automates specification, implementation, review, and routing between deterministic stages.",
        "history": "The video traces factory ideas to Bob Beamer in 1968 and later CI/CD."
      }
    ],
    [
      "zazen-repo-factory",
      "runs_in",
      "claude-code",
      "description",
      [
        "r02"
      ]
    ],
    [
      "zazen-repo-factory",
      "uses",
      "zazen-factory-command",
      "description",
      [
        "r03",
        "r09"
      ]
    ],
    [
      "zazen-factory-command",
      "implements",
      "zazen-factory-feature-loop",
      "description",
      [
        "r03",
        "r08",
        "s03"
      ]
    ],
    [
      "zazen-repo-factory",
      "uses",
      "zazen-local-state-directory",
      "description",
      [
        "r04",
        "r05",
        "r13",
        "s04"
      ]
    ],
    [
      "zazen-local-state-directory",
      "subtype_of",
      "loop-state-artifact",
      "definition",
      [
        "r04",
        "s04"
      ]
    ],
    [
      "zazen-factory-dashboard",
      "consumes",
      "zazen-local-state-directory",
      "description",
      [
        "r04",
        "r13",
        "s04",
        "s08"
      ],
      {
        "displays": [
          "active jobs",
          "rework",
          "needs human"
        ]
      }
    ],
    [
      "zazen-local-state-directory",
      "has_constraint",
      "zazen-factory-transient-state-policy",
      "description",
      [
        "r05"
      ],
      {
        "purpose": "Keep transient text out of application file searches and version history.",
        "backup": "Optional cloud storage."
      }
    ],
    [
      "zazen-repo-factory",
      "applies",
      "model-capability-routing",
      "description",
      [
        "r06",
        "s10"
      ]
    ],
    [
      "zazen-factory-command",
      "uses",
      "opus-5-5",
      "reported",
      [
        "r06",
        "s10"
      ],
      {
        "scope": "High effort for scaffolding and nuanced orchestration or escalation."
      }
    ],
    [
      "zazen-repo-factory",
      "uses",
      "sonnet-5-5",
      "reported",
      [
        "r06",
        "s10"
      ],
      {
        "scope": "Explores less expensive and lower-effort execution."
      }
    ],
    [
      "zazen-repo-factory",
      "uses",
      "git-worktree",
      "reported",
      [
        "r07",
        "r13",
        "s05",
        "s09"
      ],
      {
        "scope": "One checkout per parallel session, demonstrated with separate tmux panes."
      }
    ],
    [
      "zazen-factory-merge",
      "has_constraint",
      "zazen-factory-transient-state-policy",
      "reported",
      [
        "r07"
      ],
      {
        "failure_example": "A dirty backlog.md or clean-working-tree precondition could block merge."
      }
    ],
    [
      "zazen-factory-review",
      "applies",
      "worker-verifier-separation",
      "description",
      [
        "r03",
        "s03"
      ],
      {
        "review_specialties": [
          "security",
          "UX",
          "UI design",
          "code"
        ]
      }
    ],
    [
      "zazen-factory-human-review",
      "requires",
      "human-engineering-judgment",
      "description",
      [
        "r08",
        "s06",
        "s08"
      ],
      {
        "risky_examples": [
          "billing",
          "course access",
          "blog-cache invalidation"
        ],
        "prompt": "A person approves through the project /factory skill."
      }
    ],
    [
      "zazencodes-factory-video",
      "proposes",
      "zazen-incremental-factory-rollout",
      "recommendation",
      [
        "r09",
        "s02",
        "s11"
      ],
      {
        "reason": "A concise owned pipeline makes routing, escalation, and merge requirements visible and adjustable."
      }
    ],
    [
      "zazen-repo-factory",
      "uses",
      "event-driven-factory-dispatch",
      "proposal",
      [
        "r10",
        "s07"
      ],
      {
        "future_triggers": [
          "GitHub issues",
          "Slack",
          "Sentry",
          "CPU and memory"
        ],
        "current_triggers": "Manual feature prompt or /factory next."
      }
    ],
    [
      "zazen-repo-factory",
      "uses",
      "factory-production-feedback",
      "proposal",
      [
        "r10",
        "s07"
      ],
      {
        "future_scope": "Production bug intake, post-deploy monitoring and potential rollback support."
      }
    ],
    [
      "zazen-repo-factory",
      "has_constraint",
      "zazen-factory-cost-tradeoff",
      "reported",
      [
        "r11",
        "s12"
      ],
      {
        "billing": "Video says subscription rather than usage-based API billing."
      }
    ],
    [
      "zazen-factory-cost-tradeoff",
      "uses",
      "agent-context-cost",
      "description",
      [
        "r11",
        "s12"
      ],
      {
        "driver": "Extra contexts and information passed between specialists use tokens."
      }
    ],
    [
      "zazen-local-state-directory",
      "has_constraint",
      "zazen-local-state-durability-limit",
      "description",
      [
        "s12"
      ]
    ],
    [
      "zazen-factory-feature-loop",
      "has_step",
      "zazen-factory-spec",
      "description",
      [
        "r03"
      ]
    ],
    [
      "zazen-factory-feature-loop",
      "has_step",
      "zazen-factory-build",
      "description",
      [
        "r03"
      ]
    ],
    [
      "zazen-factory-feature-loop",
      "has_step",
      "zazen-factory-review",
      "description",
      [
        "r03"
      ]
    ],
    [
      "zazen-factory-feature-loop",
      "has_step",
      "zazen-factory-approval",
      "description",
      [
        "r03"
      ]
    ],
    [
      "zazen-factory-feature-loop",
      "has_step",
      "zazen-factory-human-review",
      "description",
      [
        "r08"
      ]
    ],
    [
      "zazen-factory-feature-loop",
      "has_step",
      "zazen-factory-merge",
      "description",
      [
        "r08"
      ]
    ],
    [
      "zazen-factory-spec",
      "precedes",
      "zazen-factory-build",
      "description",
      [
        "r03"
      ],
      {
        "workflow": "zazen-factory-feature-loop"
      }
    ],
    [
      "zazen-factory-build",
      "precedes",
      "zazen-factory-review",
      "description",
      [
        "r03"
      ],
      {
        "workflow": "zazen-factory-feature-loop"
      }
    ],
    [
      "zazen-factory-review",
      "branches_to",
      "zazen-factory-approval",
      "description",
      [
        "r03",
        "r08"
      ],
      {
        "workflow": "zazen-factory-feature-loop",
        "condition": "Review has a result ready for approval handling."
      }
    ],
    [
      "zazen-factory-approval",
      "branches_to",
      "zazen-factory-human-review",
      "description",
      [
        "r03",
        "r08"
      ],
      {
        "workflow": "zazen-factory-feature-loop",
        "condition": "The change is high-risk or a human judgment boundary is reached."
      }
    ],
    [
      "zazen-factory-approval",
      "branches_to",
      "zazen-factory-merge",
      "description",
      [
        "r03",
        "r08"
      ],
      {
        "workflow": "zazen-factory-feature-loop",
        "condition": "Approval rules allow an automatic merge for this reviewed change."
      }
    ],
    [
      "zazen-factory-human-review",
      "branches_to",
      "zazen-factory-merge",
      "description",
      [
        "r03",
        "r08"
      ],
      {
        "workflow": "zazen-factory-feature-loop",
        "condition": "An authorized person approves and merge requirements still hold."
      }
    ],
    [
      "zazen-factory-review",
      "repeats",
      "zazen-factory-build",
      "description",
      [
        "r03",
        "s08"
      ],
      {
        "workflow": "zazen-factory-feature-loop",
        "condition": "Review requests changes and the rework cap has not been reached."
      }
    ],
    [
      "zazen-factory-feature-loop",
      "has_value",
      {
        "value": 2,
        "unit": "review rework rounds",
        "datatype": "integer"
      },
      "illustration",
      [
        "r03"
      ],
      {
        "metric": "illustrative rework cap"
      }
    ]
  ],
  "dispositions": {
    "r12": [
      "metadata",
      "Direct link to the video."
    ],
    "s13": [
      "navigation",
      "Topic index links."
    ],
    "s14": [
      "navigation",
      "Topic index links."
    ]
  },
  "raw_sha256": "5b9bb15fa0711e8778df069ee492f3f339cb9d8765da881d4b887938e3c85113",
  "summary_sha256": "51fc7f8a912ec135a1af91f5969f8d77744a35340f23e0dc15da91ac841e94a3"
}
-->
