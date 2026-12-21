# AI Engineer — Knowledge Graph

An Obsidian knowledge graph connecting concepts, entities, typed relationships, and source evidence from articles, videos, and textbooks. This snapshot contains **104 source-note editions, 2,761 entities, and 5,181 assertions**, including all 548 PDF pages of Sutton and Barto’s *Reinforcement Learning: An Introduction* and all 440 PDF pages of Sebastian Raschka’s *Build a Reasoning Model (From Scratch)*.

## Quick start

### 1. Get the vault

Install Git and Python 3.11 or newer, then run these commands in a terminal on macOS or Linux:

```sh
git clone https://github.com/rogue-socket/ai-engineer-raw.git
cd ai-engineer-raw
python3 -B 'AI Engineer - Knowledge Graph/Graph Tools/kg_query.py' search 'GRPO'
```

The query command should return the `grpo` entity. The query tool uses the Python standard library and reads the Markdown graph directly. No separate database, indexing service, or API key is required for retrieval.

### 2. Chat with the graph

Use [Codex](https://developers.openai.com/codex/cli) with access to the cloned repository. Open a new Codex project/chat in `ai-engineer-raw`, or run `codex` from its root in a terminal after installing and signing in to Codex.

The project-local [ask-kg skill](.agents/skills/ask-kg/SKILL.md) is discovered from `.agents/skills/`. Invoke it in the chat with a question:

```text
$ask-kg Why does GRPO stop learning when all rollout rewards are identical?
```

Continue the conversation with follow-up questions, for example:

```text
How does that relate to the policy-gradient methods in Sutton and Barto?
```

The skill instructs the agent to use the graph as its sole factual source, locate relevant entities, traverse typed relationships across sources, read their evidence, and repeat retrieval until the material questions are answered or the relevant evidence is exhausted. It checks its claims against retrieved passages and cites the corresponding source notes. The query tool operates locally and read-only. The agent follows the skill’s source and evidence instructions during the chat.

```mermaid
flowchart TD
    Q[Question] --> P[Identify information gaps]
    P --> R[Search entities and traverse relationships]
    R --> O[Read assertions and source passages]
    O --> S{Evidence sufficient?}
    S -- No, more relevant paths --> P
    S -- Yes or evidence exhausted --> V[Check claims and citations]
    V -- Resolvable gap --> P
    V -- Checked --> A[Answer with citations and any remaining gaps]
```

See [Codex skill usage](https://developers.openai.com/codex/skills) for details on project-local skills. If the skill is unavailable, start a fresh Codex session with the repository as its working directory.

### 3. Browse in Obsidian

Open Obsidian and choose **Open folder as vault**, then select `ai-engineer-raw`. Open [AI Engineering Knowledge Graph](AI%20Engineer%20-%20Knowledge%20Graph/AI%20Engineering%20Knowledge%20Graph.md) to browse concepts or start from [Source Extractions](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Source%20Extractions.md). Each entity has outgoing and incoming typed relationships, linked assertions, and topic tags. For example, a Graph view filter of `tag:#topic/reinforcement-learning` shows notes related to reinforcement learning.

### 4. Optional original PDFs and full verification

The Markdown graph includes page-addressed evidence, so graph chat works immediately after cloning. To follow the links to original pages, inspect figures and page layouts, or run full source checksum verification, place your own copies of the matching PDF editions in the following local folder:

```text
AI Engineer - Attachments/
  RLbook2020.pdf
  Build a Reasoning Model (From Scratch).pdf
```

The expected SHA-256 hashes are recorded in the [Sutton and Barto book index](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Books/Sutton%20and%20Barto%20%E2%80%94%20Reinforcement%20Learning.md) and [Raschka book index](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Books/Raschka%20%E2%80%94%20Build%20a%20Reasoning%20Model.md). The attachments folder is local and gitignored. With the originals in place, run:

```sh
python3 -B 'AI Engineer - Knowledge Graph/Graph Tools/kg.py' verify --complete
```

This validates the extracted assertions, evidence locators and source hashes, rendered graph views, and source coverage.

## Direct graph queries

All commands run from the repository root. Search entities by name and alias, search assertions by their contents, expand directed relations, and retrieve supporting passages:

```sh
python3 -B 'AI Engineer - Knowledge Graph/Graph Tools/kg_query.py' search 'equal rewards zero advantage' --claims
python3 -B 'AI Engineer - Knowledge Graph/Graph Tools/kg_query.py' expand grpo --relation uses
python3 -B 'AI Engineer - Knowledge Graph/Graph Tools/kg_query.py' expand grpo-standardized-advantage
python3 -B 'AI Engineer - Knowledge Graph/Graph Tools/kg_query.py' evidence raschka-reasoningbook-ch06 a-dd9e8e74a9ff --query 'equal rewards zero'
```

Results include `total` and `next_offset` for pagination. The evidence command returns the source-note path and citation lines, plus physical PDF page numbers when applicable. Run any subcommand with `--help` for supported filters.

## Repository layout

| Path | Contents |
| --- | --- |
| [AI Engineer - Raw](AI%20Engineer%20-%20Raw/) | Original ingested source notes and page-addressed textbook text |
| [AI Engineer - Structured](AI%20Engineer%20-%20Structured/) | Structured notes linked to their source and extraction |
| [Graph/Entities](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Entities/) | Tagged entities and their incoming and outgoing relations |
| [Graph/Sources](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Sources/) | Typed assertions, evidence passages, locators, and extraction records |
| [Graph/Books](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Books/) | Book indexes and page coverage |
| [Graph Tools](AI%20Engineer%20-%20Knowledge%20Graph/Graph%20Tools/) | Graph construction, verification, and read-only retrieval scripts |
| [.agents/skills/ask-kg](.agents/skills/ask-kg/) | Iterative graph-only chat skill |

The original flat article notes now live in `AI Engineer - Raw/`. Browse the [AI Engineering index](AI%20Engineer%20-%20Knowledge%20Graph/AI%20Engineering%20-%20Article%20Index.md) and [Developer Guide index](AI%20Engineer%20-%20Knowledge%20Graph/Developer%20Guide%20-%20Article%20Index.md) in Obsidian. For ingestion and graph maintenance, see [Extraction Rules](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Extraction%20Rules.md) and the [Relation Vocabulary](AI%20Engineer%20-%20Knowledge%20Graph/Graph/Relation%20Vocabulary.md).

## The two categories

The article and video notes are organized into two categories. The split is about **who the piece is for**, not just what tool it happens to mention:

| | Developer Guide | AI Engineering |
|---|---|---|
| **Who reads it** | A normal software developer | An AI/ML engineer building AI systems |
| **What they want** | Use Claude Code, Codex, Cursor, etc. better at their job | Understand how AI agents & harnesses actually work |
| **Question it answers** | "How do I do my coding work better with this tool?" | "How is AI being engineered — new patterns, models, structures?" |
| **Focus** | The tool, as a user | The system, as a builder |
| **Example topics** | Prompting habits, `CLAUDE.md`/`AGENTS.md` hygiene, skills, review habits, daily workflow tricks | Harness/factory design, multi-agent orchestration, model choice (LLM vs. SLM vs. decision model), ontologies, evals |

If a single talk or article genuinely covers both — a personal workflow section *and* a systems/architecture section — it's split into two separate files, one per category, each named with `(Developer Guide)` or `(AI Engineering)` and covering only its half of the source. Examples include: *Human Judgment Doesn't Leave the Software Factory*, *Build the Workshop Before the Software Factory*, *All Code Is Slop (Except Mine)*, and *Agentic Code Review*.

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

The collection is a growing research input for learning about AI engineering, comparing approaches, and connecting ideas across talks, articles, and books. It is intended to make concepts, examples, trade-offs, and practical techniques easier to revisit and use when answering questions or designing workflows.

The raw article and video notes are LLM-generated summaries. The textbook notes retain page-addressed evidence. Assertions retain their source, status, and qualifications. They can contain omissions, interpretation errors, or outdated product details; consult the linked source before relying on a specific claim or implementation detail.
