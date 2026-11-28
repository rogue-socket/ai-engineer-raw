# AI Engineer — Raw Notes

A collection of raw, LLM-generated notes on talks, videos, and articles about building software with AI agents. Each Markdown file retains its original title and provides a detailed breakdown, with links and timestamps (for videos) or section headings (for articles) pointing back to the source.

## The two categories

Every note is tagged with one of two categories, stated as the first line of the file (`**Category:** ...`). The split is about **who the piece is for**, not just what tool it happens to mention:

| | Developer Guide | AI Engineering |
|---|---|---|
| **Who reads it** | A normal software developer | An AI/ML engineer building AI systems |
| **What they want** | Use Claude Code, Codex, Cursor, etc. better at their job | Understand how AI agents & harnesses actually work |
| **Question it answers** | "How do I do my coding work better with this tool?" | "How is AI being engineered — new patterns, models, structures?" |
| **Focus** | The tool, as a user | The system, as a builder |
| **Example topics** | Prompting habits, `CLAUDE.md`/`AGENTS.md` hygiene, skills, review habits, daily workflow tricks | Harness/factory design, multi-agent orchestration, model choice (LLM vs. SLM vs. decision model), ontologies, evals |

If a single talk or article genuinely covers both — a personal workflow section *and* a systems/architecture section — it's split into two separate files, one per category, each named with `(Developer Guide)` or `(AI Engineering)` and covering only its half of the source. Four sources have been split this way so far: *Human Judgment Doesn't Leave the Software Factory*, *Build the Workshop Before the Software Factory*, *All Code Is Slop (Except Mine)*, and *Agentic Code Review*.

## What this covers

- Coding agents and practical development workflows, including Claude Code and Codex
- Software factories, orchestration, isolated environments, and multi-agent systems
- Prompting, skills, context management, and human-readable specifications
- Testing, verification, security, evaluation, and observability
- Knowledge graphs, ontologies, and semantic layers for agents
- Production ML/agent systems at scale (recommendations, search, ranking, infra) across companies like Netflix, Shopify, Meta, Spotify, Pinterest, Airbnb, DoorDash, GitHub, Cloudflare, Stripe, Instacart, Uber, and Swiggy
- How engineering roles, review, and human judgment change as agent capabilities improve

## Sources

The notes summarize YouTube videos (primarily talks published by **AI Engineer**, alongside videos from creators including ZazenCodes, Rob Shocks, and hyperfixation on AI | beamnxw) as well as engineering blog posts (e.g., Addy Osmani's blog, and company engineering blogs from Uber, Netflix, Shopify, Meta, Spotify, Pinterest, Airbnb, DoorDash, GitHub, Cloudflare, Stripe, Instacart, and AI Engg). Individual files identify their source and link back to it; video-based notes also link to specific timestamps, while article-based notes cite the originating section heading. The videos, articles, and their authors are the primary sources for the ideas discussed.

## Purpose

The collection is a growing research input for learning about AI engineering, comparing approaches, and building a knowledge graph that connects ideas across talks. It is intended to make concepts, examples, trade-offs, and practical techniques easier to revisit and use when answering questions or designing workflows.

These files are raw LLM-generated summaries, not transcripts or independently verified claims. They can contain omissions, interpretation errors, or outdated product details; consult the linked source before relying on a specific claim or implementation detail.

## How to use

Pick a category above based on what you need right now, then browse by title or speaker below. Search the repository for a topic, tool, or practice, then follow the source link (and timestamp, where available) for context. New raw notes can be added as further videos and articles are reviewed.

## Index

### Developer Guide (16)

- [Agentic Code Review (Developer Guide) — Addy Osmani](Agentic%20Code%20Review%20%28Developer%20Guide%29%20%E2%80%94%20Addy%20Osmani.md)
- [Agentic Skill Decay — Addy Osmani](Agentic%20Skill%20Decay%20%E2%80%94%20Addy%20Osmani.md)
- [All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI](All%20Code%20Is%20Slop%20%28Except%20Mine%29%20%28Developer%20Guide%29%20%E2%80%94%20Lauren%20Tan%2C%20SpaceXSI.md)
- [Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)](Andrej%20Karpathy%20%2299%25%20Use%20AI%20%26%20LLMs%20Wrong%22%20%28Here%E2%80%99s%20How%20He%20Does%20It%29.md)
- [Audit Your Agent Files — Addy Osmani](Audit%20Your%20Agent%20Files%20%E2%80%94%20Addy%20Osmani.md)
- [Brownfield Agentic Engineering — Addy Osmani](Brownfield%20Agentic%20Engineering%20%E2%80%94%20Addy%20Osmani.md)
- [Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil](Build%20the%20Workshop%20Before%20the%20Software%20Factory%20%28Developer%20Guide%29%20%E2%80%94%20Armin%20Ronacher%2C%20Earendil.md)
- [Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe](Claimable%20Sandboxes%3A%20Frictionless%20Stripe%20Accounts%20for%20Agents%20%E2%80%94%20Mathew%20Varughese%2C%20Cara%20Mecozzi%2C%20Stripe.md)
- [Full Walkthrough Workflow for AI Coding — Matt Pocock](Full%20Walkthrough%20Workflow%20for%20AI%20Coding%20%E2%80%94%20Matt%20Pocock.md)
- [Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani](Human%20Judgment%20Doesn%27t%20Leave%20the%20Software%20Factory.%20It%20Relocates.%20%28Developer%20Guide%29%20%E2%80%94%20Addy%20Osmani.md)
- [New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI](New%20Ways%20of%20Working%20with%20Codex%20%E2%80%94%20Dominik%20Kundel%20%26%20Charlie%20Guo%2C%20OpenAI.md)
- [Pocock vs Pstack vs Osmani Which Skill Pack Wins?](Pocock%20vs%20Pstack%20vs%20Osmani%20Which%20Skill%20Pack%20Wins%3F.md)
- [Pstack: How a Cursor Engineer Ships Code With AI — Eric Tech](Pstack-%20How%20a%20Cursor%20Engineer%20Ships%20Code%20With%20AI%20%E2%80%94%20Eric%20Tech.md)
- [Practical Loop Engineering — Addy Osmani](Practical%20Loop%20Engineering%20%E2%80%94%20Addy%20Osmani.md)
- [Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic](Rethinking%20Claude%20Code%20Best%20Practices%20%E2%80%94%20Lydia%20Hallie%2C%20Anthropic.md)
- [The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent](The%20Sweet%20Side%20of%20the%20Bitter%20Lesson%20%E2%80%94%20Thariq%20Shihipar%2C%20Independent.md)

### AI Engineering (34)

- [1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic](1%2C000%20Claude%20Agents%20Formalized%20Fermat%27s%20Last%20Theorem%20%E2%80%94%20Lance%20Martin%2C%20Anthropic.md)
- [12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory](12%20Rules%20for%20a%20Software%20Factory%20That%20Doesn%27t%20Ship%20Slop%20%E2%80%94%20Dex%20Horthy%2C%20Factory.md)
- [225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo](225%2C000%20Lines%20of%20Tests%2C%20Written%20and%20Merged%20by%20Agents%20-%20Kush%20Agrawal%2C%20Duolingo.md)
- [40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition](40x%20More%20Merged%20PRs%20With%202.7x%20the%20Engineers%20%E2%80%94%20Walden%20Yan%2C%20CPO%2C%20Cognition.md)
- [Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering](Advancing%20Generative%20Recommendation%20Inference%20%E2%80%94%20Spotify%20Engineering%20and%20NVIDIA%20Engineering.md)
- [Agent Skills Architecture: A Bottom-Up Analysis — Addy Osmani, agent-skills](Agent%20Skills%20Architecture-%20A%20Bottom-Up%20Analysis%20%E2%80%94%20Addy%20Osmani%2C%20agent-skills.md)
- [Agentic Code Quality — Addy Osmani](Agentic%20Code%20Quality%20%E2%80%94%20Addy%20Osmani.md)
- [Agentic Code Review (AI Engineering) — Addy Osmani](Agentic%20Code%20Review%20%28AI%20Engineering%29%20%E2%80%94%20Addy%20Osmani.md)
- [All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI](All%20Code%20Is%20Slop%20%28Except%20Mine%29%20%28AI%20Engineering%29%20%E2%80%94%20Lauren%20Tan%2C%20SpaceXSI.md)
- [Build Your Own AI Software Factory with Claude Code](Build%20Your%20Own%20AI%20Software%20Factory%20with%20Claude%20Code.md)
- [Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil](Build%20the%20Workshop%20Before%20the%20Software%20Factory%20%28AI%20Engineering%29%20%E2%80%94%20Armin%20Ronacher%2C%20Earendil.md)
- [Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub](Building%20Git%20Infrastructure%20for%20Agent-Scale%20Development%20%E2%80%94%20Brian%20Celenza%2C%20Eleanor%20White%2C%20Victoria%20Dye%2C%20GitHub.md)
- [CASTLE — Wendy Ran Wei, Airbnb](CASTLE%20%E2%80%94%20Wendy%20Ran%20Wei%2C%20Airbnb.md)
- [Cyber Chaos Monkey — Dan Scofield, Shopify](Cyber%20Chaos%20Monkey%20%E2%80%94%20Dan%20Scofield%2C%20Shopify.md)
- [Engineering AI Discover — Netflix Technology Blog](Engineering%20AI%20Discover%20%E2%80%94%20Netflix%20Technology%20Blog.md)
- [Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents](Every%20Company%20Is%20Building%20Agents%20That%20Can%27t%20Work%20Together%20-%20Justin%20Schroeder%2C%20Standard%20Agents.md)
- [From Activity to Intent — Pinterest Engineering](From%20Activity%20to%20Intent%20%E2%80%94%20Pinterest%20Engineering.md)
- [GSD Core Architecture: A Bottom-Up Analysis — OpenGSD, open-gsd/gsd-core](GSD%20Core%20Architecture-%20A%20Bottom-Up%20Analysis%20%E2%80%94%20OpenGSD%2C%20open-gsd-gsd-core.md)
- [How AI Changes the Role of Applied Scientists — Tilman Drerup, Instacart](How%20AI%20Changes%20the%20Role%20of%20Applied%20Scientists%20%E2%80%94%20Tilman%20Drerup%2C%20Instacart.md)
- [How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg](How%20Swiggy%20Uses%20SLMs%20to%20Improve%20Search%20%E2%80%94%20Gaurav%20Sen%2C%20AI%20Engg.md)
- [How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber](How%20Uber%20Evals%201%20Million%20Agent%20Skill%20Invocations%20a%20Month%20%E2%80%94%20Andrew%20Mager%2C%20Jason%20Varbedain%2C%20Uday%20Kiran%20Medisetty%2C%20Uber.md)
- [How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp](How%20to%20Build%20a%20Software%20Factory%20That%20Improves%20Itself%20-%20Zach%20Lloyd%2C%20Warp.md)
- [Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani](Human%20Judgment%20Doesn%27t%20Leave%20the%20Software%20Factory.%20It%20Relocates.%20%28AI%20Engineering%29%20%E2%80%94%20Addy%20Osmani.md)
- [Intelligent Delivery — Zhaojun Zhang et al., Meta](Intelligent%20Delivery%20%E2%80%94%20Zhaojun%20Zhang%20et%20al.%2C%20Meta.md)
- [Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare](Introducing%20Search%20for%20Agents%20%E2%80%94%20Celso%20Martinho%2C%20Gabriel%20Massadas%2C%20Nelson%20Duarte%2C%20Cloudflare.md)
- [Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash](Learning%20New%20Skills%20Without%20Forgetting%20-%20Self-Distillation%20vs%20GRPO%20%E2%80%94%20Chaitanya%20Ahuja%2C%20Sebastian%20Zuba%2C%20DoorDash.md)
- [Loop Engineering — Addy Osmani](Loop%20Engineering%20%E2%80%94%20Addy%20Osmani.md)
- [Pstack Architecture: A Bottom-Up Analysis — Lauren Tan, cursor-plugins](Pstack%20Architecture-%20A%20Bottom-Up%20Analysis%20%E2%80%94%20Lauren%20Tan%2C%20cursor-plugins.md)
- [Skills for Real Engineers: A Bottom-Up Analysis — Matt Pocock, mattpocock-skills](Skills%20for%20Real%20Engineers-%20A%20Bottom-Up%20Analysis%20%E2%80%94%20Matt%20Pocock%2C%20mattpocock-skills.md)
- [Software Factories, Light and Dark — Addy Osmani](Software%20Factories%2C%20Light%20and%20Dark%20%E2%80%94%20Addy%20Osmani.md)
- [Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean](Stop%20Paying%20LLM%20Prices%20for%20Yes-or-No%20Answers%20%E2%80%94%20Chinmay%20Goyal%2C%20Glean.md)
- [The New Software Lifecycle — Addy Osmani](The%20New%20Software%20Lifecycle%20%E2%80%94%20Addy%20Osmani.md)
- [Thinner Agents on a Smarter Substrate The Ontology-based Semantic Layer — Emil Eifrem, Neo4j](Thinner%20Agents%20on%20a%20Smarter%20Substrate%20The%20Ontology-based%20Semantic%20Layer%20%E2%80%94%20Emil%20Eifrem%2C%20Neo4j.md)
- [Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley](Why%20Agentic%20Systems%20Need%20Ontologies%20%E2%80%94%20Frank%20Coyle%2C%20UC%20Berkeley.md)
- [Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel](Your%20SKILL.md%20Is%2070%25%20Stuff%20the%20Model%20Already%20Knows%20-%20Nikolay%20Petrov%2C%20Intel.md)
- [Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft](Your%20Sub-Agents%20Are%20a%20Distributed%20System.%20Treat%20Them%20Like%20One.%20-%20Girish%20Konda%2C%20Microsoft.md)
