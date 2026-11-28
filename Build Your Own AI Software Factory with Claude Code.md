**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Build Your Own AI Software Factory with Claude Code** (`[http://www.youtube.com/watch?v=ctoaIC4LHmI](http://www.youtube.com/watch?v=ctoaIC4LHmI)`), published on **2026-10-07** by **ZazenCodes** (28m 02s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

  

### High-Level Overview

**ZazenCodes** demonstrates how to build a lightweight, repo-local **agentic software factory** inside an existing codebase using **Claude Code**, project skills, sub-agents, Markdown state/backlog files, and a simple observability dashboard [[00:22](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=22)], [[04:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=296)], [[09:24](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=564)]. Tracing the software factory idea from Bob Beamer (1968) and 2010s/2020s CI/CD pipelines to AI-era workflows, he argues that what's new is automating unstructured cognitive work—specifying, implementing, reviewing, and routing changes—between deterministic stages while keeping human oversight at key gates [[01:21](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=81)], [[02:19](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=139)], [[03:00](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=180)], [[03:06](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=186)].

  

### 1. Factory Architecture: Orchestrator, Sub-Agents & State

- **Orchestrator + specialized sub-agents:** A project skill (`/factory`) acts as the orchestrator that routes a feature through distinct sub-agents: a **spec writer**, a **builder**, specialized **reviewers** (security, UX, UI design, code review—looping back for rework up to a cap like two rounds), and an **approver** that either merges or escalates to human review [[01:26](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=86)], [[05:09](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=309)], [[07:20](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=440)], [[09:58](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=598)].
    
- **Markdown-backed state, backlog & observability dashboard:** Job artifacts, specs, build outputs, and a `backlog.md` file live inside a `factory/` directory, feeding a simple dashboard so you can track active jobs, rework loops, and items in a `needs human` state [[04:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=296)], [[08:40](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=520)], [[09:24](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=564)], [[11:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=716)].
    
- **Gitignore & transient artifacts:** Because factory metadata files are text artifacts for state/visibility rather than core application code, he keeps them out of Git (via `.gitignore`) so they don't clutter fuzzy file searches, while noting they can be backed up to cloud storage if desired [[15:19](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=919)], [[15:35](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=935)], [[15:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=956)].
    

### 2. Model Routing, Effort Settings & Git Worktree Parallelism

- **Mixing models & effort levels:** He uses **Opus 5.5** at high effort when scaffolding the factory and handling nuanced orchestration/escalation decisions, and experiments with **Sonnet 5.5** (including lower effort) for faster execution—noting that a smart orchestrator paired with faster/cheaper sub-agents or careful model selection shapes both speed and reliability [[04:30](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=270)], [[18:13](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1093)], [[19:06](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1146)].
    
- **Adding Git worktrees for parallel runs:** Initially, running multiple jobs at once collides without branch/worktree isolation [[16:16](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=976)], [[16:29](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=989)]. He extends the factory to use **Git worktrees** and runs multiple Claude sessions (e.g., in separate `tmux` panes) to process backlog features concurrently, while debugging edge cases like a clean working tree check or dirty `backlog.md` blocking merges [[17:37](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1057)], [[19:28](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1168)], [[22:08](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1328)].
    
- **Human escalation & approval gates:** Even when agents build and review autonomously, the approver escalates high-risk or sensitive changes (such as billing, course access, or blog cache invalidation) for human review before merging via `/factory approve` [[07:37](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=457)], [[13:28](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=808)], [[21:45](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1305)].
    

### 3. How to Use AI for Coding: Build Your Own Harness & Watch Costs

- **Own a simple, tailored harness over hyped mega-skills:** Rather than adopting massive, complex third-party skill packs blindly, building your own concise project skill and sub-agents gives you transparency and control so you know how to tweak it when behavior isn't ideal (such as tightening or loosening escalation rules and merge preconditions) [[19:43](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1183)], [[21:25](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1285)], [[22:08](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1328)].
    
- **Future triggers & closed-loop operations:** Beyond manual feature prompts or `/factory next`, he outlines expanding intake to **GitHub issues** or **Slack** and connecting **Sentry** and infrastructure/runtime metrics (CPU, memory) so the factory can ingest production bugs and even assist post-deployment monitoring or rollbacks [[17:26](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1046)], [[24:23](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1463)], [[24:52](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1492)], [[25:19](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1519)], [[25:38](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1538)].
    
- **Token/cost awareness:** Multi-agent pipelines with sub-agents pass context back and forth and consume more tokens, so developers should weigh quality gains against token cost—noting his setup runs on a Claude subscription plan rather than pay-as-you-go API tokens [[26:18](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1578)], [[26:44](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1604)], [[26:56](https://www.youtube.com/watch?v=ctoaIC4LHmI&t=1616)].
    

[Build Your Own AI Software Factory with Claude Code video](https://www.youtube.com/watch?v=ctoaIC4LHmI)

  

This video directly demonstrates how to build a custom Claude Code software factory using skills, sub-agents, Markdown state files, a live dashboard, and Git worktrees for parallel feature execution.