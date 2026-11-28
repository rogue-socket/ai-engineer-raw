# AI Engineering Knowledge Graph

An Obsidian vault for asking source-grounded questions about building with coding agents and engineering AI systems. The vault connects concept notes to structured summaries of talks, engineering articles, and repository analyses. Each article note links to its source.

## Open the vault

1. [Download the `main_kg` branch as a ZIP](https://github.com/rogue-socket/ai-engineer-raw/archive/refs/heads/main_kg.zip) and extract it, or clone it with Git.

   ```bash
   git clone --branch main_kg --single-branch https://github.com/rogue-socket/ai-engineer-raw.git ai-engineer-kg
   ```

2. In Obsidian, choose **Open folder as vault** and select the folder that contains this README and both note folders. Keep the folder layout so the links resolve.
3. Open [AI Engineering Knowledge Graph](AI%20Engineer%20-%20Knowledge%20Graph/AI%20Engineering%20Knowledge%20Graph.md). Start with the **Developer Guide** for day-to-day agentic coding and **AI Engineering** for architecture, harnesses, evaluations, models, and production systems.

For a concepts-only Graph View, enter `path:"AI Engineer - Knowledge Graph/Concepts/"` in **Filters → Search files**. Use an individual concept’s local graph to see its article connections. [Obsidian Graph View help](https://obsidian.md/help/plugins/graph)

## Connect Claude through MCP

If you already run an Obsidian MCP server, point it at the extracted vault folder. [MCPVault](https://mcpvault.org/install/) is one way to connect Claude directly to these Markdown files. It requires Node.js 22.12 or later. The examples use read-only mode for querying.

### Claude Code

Open a terminal in the vault folder and run the following. Replace the sample path with the full path to your vault. Start Claude Code from that folder and use `/mcp` to check that `ai-engineer-kg` is connected.

```bash
claude mcp add --transport stdio --scope local ai-engineer-kg -- npx -y @bitbonsai/mcpvault@0.18.4 "/absolute/path/to/ai-engineer-kg" --read-only
```

[Claude Code MCP setup](https://code.claude.com/docs/en/mcp#option-3-add-a-local-stdio-server)

### Claude Desktop

Use **Settings → Developer → Edit Config**. Add the `ai-engineer-kg` entry under `mcpServers` in your existing config, replace the sample path, and restart Claude Desktop. Use the full path to `npx` if Claude Desktop cannot find it.

```json
{
  "mcpServers": {
    "ai-engineer-kg": {
      "command": "npx",
      "args": ["-y", "@bitbonsai/mcpvault@0.18.4", "/absolute/path/to/ai-engineer-kg", "--read-only"]
    }
  }
}
```

[MCPVault client setup](https://mcpvault.org/install/)

## Ask a grounded question

Try this prompt for your first session.

> Use the ai-engineer-kg MCP server. Read `AI Engineer - Knowledge Graph/AI Engineering Knowledge Graph.md`, choose the most relevant concepts, and follow their links to structured article notes. Answer the question with citations to the notes and their original sources. Separate reported findings from your synthesis, flag gaps or disagreements, and count companion editions from the same source as one piece of evidence.

Questions to try:

- What would I set up first to use Claude Code in an existing codebase?
- How do Pstack, GSD Core, Agent Skills, and Matt Pocock’s skills differ in routing and verification?
- What controls do the sources suggest before running several coding agents in parallel?

The article notes summarize their sources and identify where results depend on a specific team, experiment, or tool version. Follow the source links to check a claim or current product behavior. The [raw archive](https://github.com/rogue-socket/ai-engineer-raw/tree/main) is available on `main`.
