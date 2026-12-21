---
title: New Ways of Working with Codex
category: Developer Guide
speakers:
  - Dominik Kundel
  - Charlie Guo
organization: OpenAI
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-17
duration: 58m 03s
tags:
  - ai-engineering
  - codex
  - coding-agents
  - agent-harnesses
---
# New Ways of Working with Codex

## Overview

A broad tour of Codex as a multi-surface agent harness spanning local work, cloud environments, Slack, ChatGPT, external context, shipping, review, and multi-agent delegation.

## Central claim

The useful unit is not a single CLI prompt: it is a context-rich harness that lets people delegate longer-running work, choose the right surface, and retain a fast human feedback loop.

## Key concepts and mechanisms

- **Shared harness, multiple surfaces:** local CLI, cloud, Slack, ChatGPT, remote control, and APIs use a common agent model.
- **Context as infrastructure:** repos, tools, plugins, app context, computer history, and team artifacts reduce repeated prompting.
- **Cloud execution:** multi-repo environments, snapshots, background updates, private-network access, and remote control support long tasks.
- **Delegation:** separate independent threads, tier models by task, and coordinate paired specialists.

## Evidence and examples

- A launch workflow can prepare a documentation PR, monitor Slack for changes, and deploy after a check-in.
- Appshots combine screenshot and accessibility context; computer use and a Chrome extension contribute testable application context.
- ChatGPT Spaces serve as shared, living plans and runbooks rather than static handoffs.

## Practical implications

Choose the fastest feedback surface for the task, keep repository-specific rules close to code, and use plugins for external context. Optimize the end-to-end loop instead of model speed alone.

## Limitations and open questions

Product names, models, and feature availability evolve quickly. Validate current behavior and security posture before adopting any cited capability.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Environments and Isolation|Agent Environments and Isolation]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Domain-Scoped and Composable Agents|Domain-Scoped and Composable Agents]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/kundel-guo-codex-workflows-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI** (`[http://www.youtube.com/watch?v=IPh9YsWvDQk](http://www.youtube.com/watch?v=IPh9YsWvDQk)`), published on **2026-11-17** by **AI Engineer** (58m 03s), focusing on coding agents, engineering setups, prompting, harnesses/scaffolding, and how developers can work with AI for coding.

  

### High-Level Overview

OpenAI developer experience engineers **Charlie Guo** and **Dominik Kundel** share updates shipped over roughly four to five months (around July to November 2026) around the **Codex harness** [[00:12](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=12)], [[02:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=140)], [[02:52](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=172)]. Rather than treating Codex strictly as a single local CLI or one-shot code generator, they frame it as a multi-surface harness spanning local machines, cloud VMs, Slack, ChatGPT, and external tools—emphasizing **richer context**, **fast iterative loops**, **long-running/remote execution**, **easier shipping/review**, and **multi-agent delegation** [[00:28](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=28)], [[03:11](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=191)].

### 1. Codex Harness, Coding Agents & How to Use AI for Coding

- **Not just a CLI—a shared harness across surfaces:** Guo and Kundel push back against rumors that Codex is "dead," explaining that the open-source **Codex harness** now powers multiple surfaces—including ChatGPT Work, the CLI, `@chatgpt` in Slack, **dots**, and the **Agents API** (in beta) [[00:43](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=43)], [[02:15](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=135)], [[06:38](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=398)], [[51:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3070)].
    
- **From rigid context engineering to "vague prompting":** Kundel notes that while context engineering has been a major focus, better context gathering across repos, Slack, Google Drive, and tools lets developers converse more naturally—like working with a teammate who already has context—rather than spelling out every detail [[04:19](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=259)], [[07:31](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=451)].
    
- **Shepherding multi-step launches & workflows:** He shares an example of having Codex prep a documentation PR, watch Slack for last-minute launch changes, and deploy around midnight without him having to sit and watch it—even replying to a preview check-in along the way [[08:21](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=501)].
    
- **Don't get overly attached to old habits when models improve:** Kundel advises periodically questioning existing workflows when new models drop—trying things without old crutches first and only bringing scaffolding/rules back where real issues still happen [[56:58](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3418)].
    

### 2. Engineering Setups, Local/Cloud VMs & Environments

- **Moving beyond ad-hoc dev boxes:** As agent tasks scale from hours toward days, relying on Mac Minis under desks, spare laptops, or random VPS instances creates maintenance, scaling, and disk headaches [[28:34](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1714)], [[28:56](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1736)].
    
- **Codex Cloud v2 & multi-repo environments:** Revamped at Dev Day, Codex Cloud lets you spin up environments directly from the composer across **one or multiple GitHub repositories** (for example, pairing a web app repo and a mobile/iOS repo so the agent can reference mobile features while building web features) [[30:25](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1825)], [[31:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1880)], [[32:52](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1972)].
    
- **Snapshotting, continuous updates & private network access:** Cloud environments use snapshotting and background updates so tasks start quickly and stay closer to `main`, with support for secrets, **OIDC**, and **Tailscale** to reach internal/private HTTP services without exposing them publicly [[34:22](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2062)], [[35:15](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2115)], [[35:45](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2145)].
    
- **Remote control & CLI/app server setups:** Developers can connect devices or run `codex remote control start` on a remote/dev box via the CLI to control sessions from a phone, use the updated CLI **agents view** (left arrow to switch running sessions), or run **voice mode** in the CLI as well as the desktop app [[30:38](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1838)], [[36:22](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2182)], [[55:40](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3340)].
    
- **Security & Daybreak access:** They highlight **Daybreak** (including **Daybreak Blue** for individuals using a hardware key like a YubiKey) for application security [[56:35](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3395)].
    

### 3. Harnesses, Scaffolding, Context & Iteration Loops

- **Repo rules + Plugins (MCPs, skills & UI extensions):** Put repo-specific coding standards in the repo (such as `AGENTS.md` and linters), while using **plugins**—bundles of MCP servers, skills, and resources—to connect external context across surfaces [[05:30](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=330)], [[06:04](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=364)]. **Plugin extensions** can even add custom views or composer mentions/autocomplete (like a design system or Figma components) [[09:54](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=594)], [[12:26](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=746)].
    
- **Appshots, computer use, Chrome extension & computer history:**
    
    - **Appshots** (double Command on Mac / double Alt on Windows) capture both a screenshot and accessibility-tree text/data beyond the visible viewport [[13:04](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=784)].
        
    - **Computer use** (background Mac OS cursor/app interaction) and the **Chrome extension** (cross-platform browser context without hijacking your tabs) pull context or test apps like iOS simulators [[14:34](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=874)], [[15:05](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=905)].
        
    - **Computer history** (Mac OS setting with pause, recent-history clear, and app/site exclusions) tracks event streams to learn habits and surface past context [[15:40](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=940)], [[17:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1030)].
        
- **ChatGPT Space for living plans & docs:** Instead of bouncing plans between PRs and Google Docs, Codex can write a collaborative page in **ChatGPT Space** where humans and agents co-edit, tag assistants/teammates, embed HTML visualizations, and keep runbooks/docs updated [[18:34](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1114)], [[19:13](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1153)], [[20:09](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1209)].
    
- **Ultra fast vs. validation bottlenecks:** Introduced in October at Dev Day for **GPT-6 Soul**, **GPT-6.1 Soul**, and **GPT-6 Astra** (8x faster at 6x cost), **ultra fast** shines for rapid UI/creative iteration on a **hot-reloading dev server** with reasoning dialed down (e.g., `light`), using **annotations** and the **annotations API**—but won't speed up workflows bottlenecked by slow compilers or heavy end-to-end test/build suites [[21:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1280)], [[23:35](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1415)], [[27:42](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=1662)].
    
- **Shipping & PR code review:** **Sites** include D1 database, R2 storage, sign-in with ChatGPT, remixing, and plugins—used internally for tools like **Cut Room** (automating video cuts via DaVinci Resolve and skills) and interactive data views—while the **Code Review** tab pulls GitHub PRs and lets you launch a sub-agent review with one click [[37:19](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2239)], [[39:02](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2342)], [[43:46](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2626)].
    

### 4. Delegation, Sub-Agents, Dots & Reasoning Effort

- **Voice as a control plane:** Beyond dictating single prompts, Guo uses voice mode in Codex to inspect PR reviews, check Slack messages, open new threads, pin items, and drive computer/app actions across chats [[45:27](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2727)], [[47:20](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2840)].
    
- **Dots as safety nets, Slack delegates & everywhere assistants:** Kundel describes **dots** as a newer agent paradigm suited to catching PR bugs or merge conflicts, spotting schedule/commute conflicts, handling forwarded Slack to-dos/delegation, and eventually working across chat, voice calls, iMessage, and RCS [[49:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2950)], [[49:42](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=2982)], [[50:27](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3027)], [[50:52](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3052)].
    
- **Multi-agent patterns & reasoning effort:**
    
    - **Don't max out reasoning by default:** Start around `high` (or dial down from `extra high` on newer models) to avoid overthinking and diminishing returns [[51:55](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3115)].
        
    - **Tiered sub-agents & paired agents:** Use a skill/prompt to run a main model (like `Soul` on `medium`) while delegating tough problems to `Astra` sub-agents on `high` or tedious tasks to `Luna` sub-agents on `high`, or spin up **paired sub-agents** (such as web + mobile) that coordinate on shared changes [[52:48](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3168)], [[53:51](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3231)].
        
    - **Independent threads & Agents API:** Agents can also spin up independent chats/threads, while the beta **Agents API** lets you embed the Codex harness (sandboxes, plugins, tools) into your own products at scale [[55:17](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3317)], [[57:10](https://www.youtube.com/watch?v=IPh9YsWvDQk&t=3430)].