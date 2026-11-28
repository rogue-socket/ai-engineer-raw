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
- How engineering roles, review, and human judgment change as agent capabilities improve

## Sources

The notes summarize YouTube videos (primarily talks published by **AI Engineer**, alongside videos from creators including ZazenCodes, Rob Shocks, and hyperfixation on AI | beamnxw) as well as engineering blog posts (e.g., Addy Osmani's blog, Uber Engineering, AI Engg). Individual files identify their source and link back to it; video-based notes also link to specific timestamps, while article-based notes cite the originating section heading. The videos, articles, and their authors are the primary sources for the ideas discussed.

## Purpose

The collection is a growing research input for learning about AI engineering, comparing approaches, and building a knowledge graph that connects ideas across talks. It is intended to make concepts, examples, trade-offs, and practical techniques easier to revisit and use when answering questions or designing workflows.

These files are raw LLM-generated summaries, not transcripts or independently verified claims. They can contain omissions, interpretation errors, or outdated product details; consult the linked source before relying on a specific claim or implementation detail.

## How to use

Pick a category above based on what you need right now, then browse by title or speaker below. Search the repository for a topic, tool, or practice, then follow the source link (and timestamp, where available) for context. New raw notes can be added as further videos and articles are reviewed.

## Index

### Developer Guide (14)

- [Agentic Code Review (Developer Guide) — Addy Osmani](Agentic%20Code%20Review%20(Developer%20Guide)%20%E2%80%94%20Addy%20Osmani.md)
- [Agentic Skill Decay — Addy Osmani](Agentic%20Skill%20Decay%20%E2%80%94%20Addy%20Osmani.md)
- [All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI](All%20Code%20Is%20Slop%20(Except%20Mine)%20(Developer%20Guide)%20%E2%80%94%20Lauren%20Tan%2C%20SpaceXSI.md)
- [Andrej Karpathy "99% Use AI & LLMs Wrong" (Here's How He Does It)](<Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It).md>)
- [Audit Your Agent Files — Addy Osmani](Audit%20Your%20Agent%20Files%20%E2%80%94%20Addy%20Osmani.md)
- [Brownfield Agentic Engineering — Addy Osmani](Brownfield%20Agentic%20Engineering%20%E2%80%94%20Addy%20Osmani.md)
- [Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil](Build%20the%20Workshop%20Before%20the%20Software%20Factory%20(Developer%20Guide)%20%E2%80%94%20Armin%20Ronacher%2C%20Earendil.md)
- [Full Walkthrough Workflow for AI Coding — Matt Pocock](Full%20Walkthrough%20Workflow%20for%20AI%20Coding%20%E2%80%94%20Matt%20Pocock.md)
- [Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani](<Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani.md>)
- [New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI](New%20Ways%20of%20Working%20with%20Codex%20%E2%80%94%20Dominik%20Kundel%20%26%20Charlie%20Guo%2C%20OpenAI.md)
- [Pocock vs Pstack vs Osmani Which Skill Pack Wins?](<Pocock vs Pstack vs Osmani Which Skill Pack Wins?.md>)
- [Practical Loop Engineering — Addy Osmani](Practical%20Loop%20Engineering%20%E2%80%94%20Addy%20Osmani.md)
- [Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic](Rethinking%20Claude%20Code%20Best%20Practices%20%E2%80%94%20Lydia%20Hallie%2C%20Anthropic.md)
- [The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent](The%20Sweet%20Side%20of%20the%20Bitter%20Lesson%20%E2%80%94%20Thariq%20Shihipar%2C%20Independent.md)

### AI Engineering (22)

- [1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic](<1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic.md>)
- [12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory](<12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory.md>)
- [225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo](<225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo.md>)
- [40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition](40x%20More%20Merged%20PRs%20With%202.7x%20the%20Engineers%20%E2%80%94%20Walden%20Yan%2C%20CPO%2C%20Cognition.md)
- [Agentic Code Quality — Addy Osmani](Agentic%20Code%20Quality%20%E2%80%94%20Addy%20Osmani.md)
- [Agentic Code Review (AI Engineering) — Addy Osmani](Agentic%20Code%20Review%20(AI%20Engineering)%20%E2%80%94%20Addy%20Osmani.md)
- [All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI](All%20Code%20Is%20Slop%20(Except%20Mine)%20(AI%20Engineering)%20%E2%80%94%20Lauren%20Tan%2C%20SpaceXSI.md)
- [Build Your Own AI Software Factory with Claude Code](Build%20Your%20Own%20AI%20Software%20Factory%20with%20Claude%20Code.md)
- [Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil](Build%20the%20Workshop%20Before%20the%20Software%20Factory%20(AI%20Engineering)%20%E2%80%94%20Armin%20Ronacher%2C%20Earendil.md)
- [Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents](<Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents.md>)
- [How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg](How%20Swiggy%20Uses%20SLMs%20to%20Improve%20Search%20%E2%80%94%20Gaurav%20Sen%2C%20AI%20Engg.md)
- [How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber](How%20Uber%20Evals%201%20Million%20Agent%20Skill%20Invocations%20a%20Month%20%E2%80%94%20Andrew%20Mager%2C%20Jason%20Varbedain%2C%20Uday%20Kiran%20Medisetty%2C%20Uber.md)
- [How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp](<How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp.md>)
- [Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani](<Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani.md>)
- [Loop Engineering — Addy Osmani](Loop%20Engineering%20%E2%80%94%20Addy%20Osmani.md)
- [Software Factories, Light and Dark — Addy Osmani](Software%20Factories%2C%20Light%20and%20Dark%20%E2%80%94%20Addy%20Osmani.md)
- [Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean](Stop%20Paying%20LLM%20Prices%20for%20Yes-or-No%20Answers%20%E2%80%94%20Chinmay%20Goyal%2C%20Glean.md)
- [The New Software Lifecycle — Addy Osmani](The%20New%20Software%20Lifecycle%20%E2%80%94%20Addy%20Osmani.md)
- [Thinner Agents on a Smarter Substrate The Ontology-based Semantic Layer — Emil Eifrem, Neo4j](Thinner%20Agents%20on%20a%20Smarter%20Substrate%20The%20Ontology-based%20Semantic%20Layer%20%E2%80%94%20Emil%20Eifrem%2C%20Neo4j.md)
- [Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley](Why%20Agentic%20Systems%20Need%20Ontologies%20%E2%80%94%20Frank%20Coyle%2C%20UC%20Berkeley.md)
- [Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel](<Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel.md>)
- [Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft](<Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft.md>)
