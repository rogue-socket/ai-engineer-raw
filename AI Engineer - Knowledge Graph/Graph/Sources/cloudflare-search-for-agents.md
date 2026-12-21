---
type: kg-source
kg_id: cloudflare-search-for-agents
document_key: "blog.cloudflare.com/search-for-agents"
raw_sha256: b25b02b78ef3b85149d7d2bd149ca659095d64834b13c27e7c5ec27f079f6b12
summary_sha256: 9bdd0b8a008ebf425eab8c757e73c1f1501e9bedee27d79c58efd12edff61b38
source_kind: article
tags: ["kg/source", "source/article", "topic/search-recommendations", "topic/infrastructure"]
source_url: "https://blog.cloudflare.com/search-for-agents/"
published: "2026-11-25"
---
# Introducing Search for Agents

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Raw note]] · [[AI Engineer - Structured/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Structured note]]

[Published source](https://blog.cloudflare.com/search-for-agents/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare|Cloudflare]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-agent-search-article|Introducing Search for Agents]] · reported · [[#Evidence r02|r02]] ^a-6226f9f5b8bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-agent-search-article|Introducing Search for Agents]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-for-agents|Cloudflare Search for Agents]] · reported · [[#Evidence r03|r03]] [[#Evidence r18|r18]] [[#Evidence s01|s01]] ^a-865d93e70b34
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-for-agents|Cloudflare Search for Agents]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-ai-search|Cloudflare AI Search]] · definition · configuration = Existing AI Search settings such as reranking and caching remain adjustable. · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-546f9dd0de76
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-for-agents|Cloudflare Search for Agents]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r18|r18]] ^a-4c4b9b0e26a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-for-agents|Cloudflare Search for Agents]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-markdown-for-agents|Cloudflare Markdown for Agents]] · description · scope = Related content-negotiation strategy. Markdown front-matter advertisement requires both features enabled. · [[#Evidence r04|r04]] [[#Evidence r08|r08]] ^a-c8924db9247f
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-search-governance|Zone search access controls]] · reported · controls = ['bot management', 'AI Crawl Control', 'WAF'] · [[#Evidence r06|r06]] ^a-ab4c09bd2721
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-advertise|Advertise site-owned search endpoint]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-search-discovery-metadata|Agent search discovery metadata]] · definition · fields = ['agent:instructions', 'agent:endpoint', 'agent:method', 'agent:documentation'] · formats = HTML meta tags or YAML front matter when Markdown conversion is active. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-d6442b00328f
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-ranked-markdown-results|Ranked site retrieval excerpts]] · definition · output = Retrieved excerpts with relevance scores. · query types = Keyword and natural language as supported by configured retrieval. · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-437a4dbfd8da
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/http-query-method|HTTP QUERY method]] · description · accepted request bodies = ['plain text', 'JSON'] · client adoption = Article discusses work or discussion in browsers, curl and undici. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-784d25b9baea
- [[AI Engineer - Knowledge Graph/Graph/Entities/query-rfc-10008|RFC 10008]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/http-query-method|HTTP QUERY method]] · reported · status = IETF Proposed Standard, as reported June 2026. · [[#Evidence r11|r11]] ^a-aa29a785f396
- [[AI Engineer - Knowledge Graph/Graph/Entities/james-snell|James Snell]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/query-rfc-10008|RFC 10008]] · reported · [[#Evidence r11|r11]] ^a-cc0a4b583271
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-opencode-demo|Cloudflare OpenCode documentation demo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/opencode|OpenCode]] · illustration · [[#Evidence r13|r13]] ^a-a1328de9afad
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-opencode-demo|Cloudflare OpenCode documentation demo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-search-discovery-metadata|Agent search discovery metadata]] · illustration · [[#Evidence r13|r13]] ^a-0e9d6e646939
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-opencode-demo|Cloudflare OpenCode documentation demo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-ranked-markdown-results|Ranked site retrieval excerpts]] · illustration · task = Locate an Artifacts size limit. Agent reused the endpoint later in the session. · [[#Evidence r13|r13]] ^a-8f405ccfd007
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare|Cloudflare]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-for-agents|Cloudflare Search for Agents]] · reported · scope = Cloudflare reports pre-announcement real use on its developer documentation. · [[#Evidence r14|r14]] ^a-fe132bc58fd6
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-for-agents|Cloudflare Search for Agents]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-customer-rollout|Search for Agents rollout terms]] · reported · scope = At publication, all plans including Free subject to AI Search included usage and standard charges. · [[#Evidence r05|r05]] [[#Evidence r15|r15]] ^a-2b4395c7f074
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-for-agents|Cloudflare Search for Agents]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-agent-readiness|Cloudflare Agent Readiness]] · description · scope = Part of a broader framework that also covers access, authentication, representation and payment. · [[#Evidence r16|r16]] ^a-c5ef5c5b3888
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-enable|Enable zone search]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] ^a-7a1ce079156f
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-index|Provision and index the zone]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] ^a-98b55d55f21d
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-advertise|Advertise site-owned search endpoint]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] ^a-c05d6a0271ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] ^a-1b01fd2891b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-enable|Enable zone search]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-index|Provision and index the zone]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[#Evidence r05|r05]] ^a-0074d84807ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-enable|Enable zone search]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-advertise|Advertise site-owned search endpoint]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[#Evidence r03|r03]] [[#Evidence r07|r07]] ^a-c878f5fddee3
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-index|Provision and index the zone]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[#Evidence r06|r06]] ^a-d1fdc993b3a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-advertise|Advertise site-owned search endpoint]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-search-serve|Resolve and serve query]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare zone provisioning and retrieval]] · [[#Evidence r07|r07]] [[#Evidence r13|r13]] ^a-2e75393b4c0b
- [[AI Engineer - Knowledge Graph/Graph/Entities/celso-martinho|Celso Martinho]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-agent-search-article|Introducing Search for Agents]] · reported · [[#Evidence r02|r02]] ^a-ffa2eddda4a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gabriel-massadas|Gabriel Massadas]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-agent-search-article|Introducing Search for Agents]] · reported · [[#Evidence r02|r02]] ^a-4bc252dca861
- [[AI Engineer - Knowledge Graph/Graph/Entities/nelson-duarte|Nelson Duarte]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-agent-search-article|Introducing Search for Agents]] · reported · [[#Evidence r02|r02]] ^a-6c5933558638

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-6226f9f5b8bb|a-6226f9f5b8bb]] [[#^a-ffa2eddda4a5|a-ffa2eddda4a5]] [[#^a-4bc252dca861|a-4bc252dca861]] [[#^a-6c5933558638|a-6c5933558638]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-865d93e70b34|a-865d93e70b34]] [[#^a-546f9dd0de76|a-546f9dd0de76]] [[#^a-4c4b9b0e26a6|a-4c4b9b0e26a6]] [[#^a-7a1ce079156f|a-7a1ce079156f]] [[#^a-98b55d55f21d|a-98b55d55f21d]] [[#^a-c05d6a0271ae|a-c05d6a0271ae]] [[#^a-1b01fd2891b4|a-1b01fd2891b4]] [[#^a-c878f5fddee3|a-c878f5fddee3]]
- r04 · Raw 11–11 · 1. How It Works · [[#Evidence r04|evidence]] for [[#^a-4c4b9b0e26a6|a-4c4b9b0e26a6]] [[#^a-c8924db9247f|a-c8924db9247f]] [[#^a-7a1ce079156f|a-7a1ce079156f]] [[#^a-98b55d55f21d|a-98b55d55f21d]] [[#^a-c05d6a0271ae|a-c05d6a0271ae]] [[#^a-1b01fd2891b4|a-1b01fd2891b4]]
- r05 · Raw 13–13 · 1. How It Works · [[#Evidence r05|evidence]] for [[#^a-546f9dd0de76|a-546f9dd0de76]] [[#^a-4c4b9b0e26a6|a-4c4b9b0e26a6]] [[#^a-2b4395c7f074|a-2b4395c7f074]] [[#^a-7a1ce079156f|a-7a1ce079156f]] [[#^a-98b55d55f21d|a-98b55d55f21d]] [[#^a-c05d6a0271ae|a-c05d6a0271ae]] [[#^a-1b01fd2891b4|a-1b01fd2891b4]] [[#^a-0074d84807ad|a-0074d84807ad]]
- r06 · Raw 15–15 · 1. How It Works · [[#Evidence r06|evidence]] for [[#^a-ab4c09bd2721|a-ab4c09bd2721]] [[#^a-d1fdc993b3a1|a-d1fdc993b3a1]]
- r07 · Raw 20–20 · 2. Discoverability: How an Agent Finds the Search Endpoint · [[#Evidence r07|evidence]] for [[#^a-d6442b00328f|a-d6442b00328f]] [[#^a-7a1ce079156f|a-7a1ce079156f]] [[#^a-98b55d55f21d|a-98b55d55f21d]] [[#^a-c05d6a0271ae|a-c05d6a0271ae]] [[#^a-1b01fd2891b4|a-1b01fd2891b4]] [[#^a-c878f5fddee3|a-c878f5fddee3]] [[#^a-2e75393b4c0b|a-2e75393b4c0b]]
- r08 · Raw 22–22 · 2. Discoverability: How an Agent Finds the Search Endpoint · [[#Evidence r08|evidence]] for [[#^a-c8924db9247f|a-c8924db9247f]] [[#^a-d6442b00328f|a-d6442b00328f]]
- r09 · Raw 27–27 · 3. Searching Content: Retrieval, Not Generation · [[#Evidence r09|evidence]] for [[#^a-437a4dbfd8da|a-437a4dbfd8da]] [[#^a-7a1ce079156f|a-7a1ce079156f]] [[#^a-98b55d55f21d|a-98b55d55f21d]] [[#^a-c05d6a0271ae|a-c05d6a0271ae]] [[#^a-1b01fd2891b4|a-1b01fd2891b4]]
- r10 · Raw 29–29 · 3. Searching Content: Retrieval, Not Generation · [[#Evidence r10|evidence]] for [[#^a-437a4dbfd8da|a-437a4dbfd8da]]
- r11 · Raw 34–34 · 4. A New HTTP Method: `QUERY` · [[#Evidence r11|evidence]] for [[#^a-784d25b9baea|a-784d25b9baea]] [[#^a-aa29a785f396|a-aa29a785f396]] [[#^a-cc0a4b583271|a-cc0a4b583271]]
- r12 · Raw 36–36 · 4. A New HTTP Method: `QUERY` · [[#Evidence r12|evidence]] for [[#^a-784d25b9baea|a-784d25b9baea]]
- r13 · Raw 41–41 · 5. Demonstrated in a Real Agent Session · [[#Evidence r13|evidence]] for [[#^a-a1328de9afad|a-a1328de9afad]] [[#^a-0e9d6e646939|a-0e9d6e646939]] [[#^a-8f405ccfd007|a-8f405ccfd007]] [[#^a-2e75393b4c0b|a-2e75393b4c0b]]
- r14 · Raw 43–43 · 5. Demonstrated in a Real Agent Session · [[#Evidence r14|evidence]] for [[#^a-fe132bc58fd6|a-fe132bc58fd6]]
- r15 · Raw 48–48 · 6. Rollout and Broader Context · [[#Evidence r15|evidence]] for [[#^a-2b4395c7f074|a-2b4395c7f074]]
- r16 · Raw 50–50 · 6. Rollout and Broader Context · [[#Evidence r16|evidence]] for [[#^a-c5ef5c5b3888|a-c5ef5c5b3888]]
- r17 · Raw 53–53 · 6. Rollout and Broader Context · metadata · Vault classification and direct source link.
- r18 · Raw 55–55 · 6. Rollout and Broader Context · [[#Evidence r18|evidence]] for [[#^a-865d93e70b34|a-865d93e70b34]] [[#^a-4c4b9b0e26a6|a-4c4b9b0e26a6]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-865d93e70b34|a-865d93e70b34]] [[#^a-546f9dd0de76|a-546f9dd0de76]]
- s02 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 21–21 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 22–22 · Topics covered · navigation · Section labels and topic links.
- s07 · Structured 23–23 · Topics covered · navigation · Section labels and topic links.
- s08 · Structured 27–27 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Introducing Search for Agents** (`[https://blog.cloudflare.com/search-for-agents/](https://blog.cloudflare.com/search-for-agents/)`), written by **Celso Martinho**, **Gabriel Massadas**, and **Nelson Duarte**, published on **2026-11-25** on the Cloudflare Blog, focusing on agent-facing web infrastructure, discoverability protocols, and retrieval APIs built for AI agents rather than human browsers.

### Evidence r03

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · High-Level Overview · lines 7–7

> Cloudflare's **AI Search** already lets any site owner index their content and add retrieval-augmented search without building their own infrastructure, but setting it up and wiring agents to find it required manual configuration. **Search for Agents** collapses that into a single toggle: enabling it for a zone automatically creates an AI Search instance, indexes the site's content, and exposes a discoverable, Markdown-returning search endpoint under the site's own domain — one any AI agent on the internet can find and use, no integration work required from the site owner.

### Evidence r04

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 1. How It Works · lines 11–11

> - **Builds directly on Markdown for Agents:** Cloudflare's network already converts any HTML page to Markdown in real time for enabled zones via content-negotiation headers; Search for Agents extends that same network-level approach to search, automatically creating a zone's index and exposing search APIs any agent can discover and use, under the site's own domain (*"How it works"*).

### Evidence r05

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 1. How It Works · lines 13–13

> - **One toggle, zero integration work:** Available to all customers (including Free, with limits) via the dashboard's Quick Actions or the API. Once enabled, Cloudflare creates the AI Search instance, starts crawling/indexing the zone's content, and the instance remains a normal AI Search instance underneath — reranking, cache settings, and other configuration options are all still available and adjustable (*"How it works"*, *"It's still an AI Search instance"*).

### Evidence r06

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 1. How It Works · lines 15–15

> - **Search results are governed by existing domain controls:** Once indexed, any agent can query the site subject to the zone's existing bot management, AI Crawl Control, and WAF configuration (*"How it works"*).

### Evidence r07

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 2. Discoverability: How an Agent Finds the Search Endpoint · lines 20–20

> - **Self-advertising via page metadata:** Every HTML page on an enabled zone gets `<meta>` tags in its `<head>` — `agent:instructions`, `agent:endpoint`, `agent:method`, and `agent:documentation` — explicitly telling an agent to use the search API with keyword or natural-language queries *instead of* crawling individual pages, and that results come back as Markdown (*"Discoverability"*).

### Evidence r08

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 2. Discoverability: How an Agent Finds the Search Endpoint · lines 22–22

> - **Same information via YAML front matter for Markdown responses:** If Markdown for Agents is also enabled, an agent requesting `Accept: text/markdown` gets the identical instructions/endpoint/method/documentation fields as YAML front matter instead of HTML meta tags (*"Discoverability"*).

### Evidence r09

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 3. Searching Content: Retrieval, Not Generation · lines 27–27

> - **Returns retrieved Markdown content, not a generated answer:** A query like `curl ".../.well-known/search?q=cloudflare+artifacts"` returns ranked document excerpts in Markdown with relevance scores — deliberately *not* an LLM-generated answer, since the requesting agent already has its own model and conversation context and just needs the raw relevant information from the site (*"Searching content"*).

### Evidence r10

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 3. Searching Content: Retrieval, Not Generation · lines 29–29

> - **Supports both keyword and natural-language queries:** Depending on the AI Search configuration, an agent can ask a full natural-language question (e.g., "What is the maximum push size for Cloudflare Artifacts?") and get back the relevant indexed section directly (*"Searching content"*).

### Evidence r11

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 4. A New HTTP Method: `QUERY` · lines 34–34

> - **`QUERY` is an IETF Proposed Standard (RFC 10008, June 2026), coauthored by a Cloudflare engineer (James Snell):** It lets a client send search criteria in a request body safely and idempotently, without modifying server state — a better fit for AI search than overloading `GET` query strings or using `POST` (which implies a state change) (*"Supporting a new HTTP method: QUERY"*).

### Evidence r12

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 4. A New HTTP Method: `QUERY` · lines 36–36

> - **Adoption is underway industry-wide:** Major browser vendors are discussing the RFC, and clients/frameworks including `curl` and `undici` are adopting or discussing adoption. Search for Agents supports `QUERY` natively with either a plain-text or JSON request body (*"Supporting a new HTTP method: QUERY"*).

### Evidence r13

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 5. Demonstrated in a Real Agent Session · lines 41–41

> - **OpenCode discovering and using the endpoint live:** When asked "What is the maximum push size for Cloudflare Artifacts?" inside an OpenCode session against Cloudflare's own developer docs (which have Search for Agents enabled), the agent discovers the search endpoint from the homepage, fetches `/.well-known/search` with the question, and returns a correct answer within seconds — and tends to reuse the discovered endpoint multiple times within the same session once it's found it (*"See it in action"*).

### Evidence r14

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 5. Demonstrated in a Real Agent Session · lines 43–43

> - **Already validated at production scale:** Cloudflare enabled Search for Agents on its own developer documentation ahead of the public announcement and reports agents reliably discovering and using the search API during real tasks (*"See it in action"*).

### Evidence r15

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 6. Rollout and Broader Context · lines 48–48

> - **Available to all customers today, priced as standard AI Search usage:** Ingesting content, storing the index, and serving queries all follow normal AI Search pricing and plan-level included usage/limits (*"Start using Search for Agents"*).

### Evidence r16

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 6. Rollout and Broader Context · lines 50–50

> - **Part of a broader "Agent Readiness" push:** Cloudflare points site owners to a companion Agent Readiness framework covering how to guide agents on authentication, control what content agents can see, the format they receive it in, and how they might pay for it — positioning Search for Agents as one building block in a larger agent-facing web infrastructure effort (*"Start using Search for Agents"*).

### Evidence r18

[[AI Engineer - Raw/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · 6. Rollout and Broader Context · lines 55–55

> This article directly covers Cloudflare's one-toggle Search for Agents feature: how it auto-provisions an AI Search instance and self-advertising discovery metadata for any zone, why it returns raw retrieved Markdown rather than a generated answer, its native support for the new IETF `QUERY` HTTP method, and a live demonstration of an OpenCode agent discovering and using the endpoint unassisted.

### Evidence s01

[[AI Engineer - Structured/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Source note]] · Overview · lines 14–14

> Cloudflare's **AI Search** already lets any site owner index their content and add retrieval-augmented search without building their own infrastructure, but setting it up and wiring agents to find it required manual configuration. **Search for Agents** collapses that into a single toggle: enabling it for a zone automatically creates an AI Search instance, indexes the site's content, and exposes a discoverable, Markdown-returning search endpoint under the site's own domain — one any AI agent on the internet can find and use, no integration work required from the site owner.

<!-- kg-data
{
  "id": "cloudflare-search-for-agents",
  "raw": "Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare.md",
  "title": "Introducing Search for Agents",
  "source_kind": "article",
  "url": "https://blog.cloudflare.com/search-for-agents/",
  "published": "2026-11-25",
  "entities": {
    "cloudflare": [
      "Cloudflare",
      "organization",
      "Web infrastructure provider publishing Search for Agents."
    ],
    "cloudflare-agent-search-article": [
      "Introducing Search for Agents",
      "artifact",
      "Cloudflare announcement documenting zone-level agent retrieval and discovery."
    ],
    "cloudflare-ai-search": [
      "Cloudflare AI Search",
      "implementation",
      "Managed indexing and retrieval service used under Search for Agents."
    ],
    "cloudflare-search-for-agents": [
      "Cloudflare Search for Agents",
      "implementation",
      "Zone feature for provisioning and advertising a site-owned retrieval API."
    ],
    "cloudflare-markdown-for-agents": [
      "Cloudflare Markdown for Agents",
      "implementation",
      "Content negotiation feature serving Markdown representations of site pages."
    ],
    "agent-search-discovery-metadata": [
      "Agent search discovery metadata",
      "artifact",
      "Instructions, endpoint, method and documentation advertised on an enabled zone."
    ],
    "cloudflare-ranked-markdown-results": [
      "Ranked site retrieval excerpts",
      "artifact",
      "Retrieved site passages in Markdown with relevance scores."
    ],
    "http-query-method": [
      "HTTP QUERY method",
      "technology",
      "Article's described safe, idempotent request method with a body for read-only search criteria."
    ],
    "query-rfc-10008": [
      "RFC 10008",
      "artifact",
      "Proposed Standard the article identifies for HTTP QUERY."
    ],
    "james-snell": [
      "James Snell",
      "person",
      "Cloudflare engineer described as an RFC coauthor."
    ],
    "cloudflare-zone-search-governance": [
      "Zone search access controls",
      "rule",
      "Existing bot, crawl, and web application firewall controls apply to access to a zone's retrieval API."
    ],
    "cloudflare-search-agent-readiness": [
      "Cloudflare Agent Readiness",
      "artifact",
      "Companion framework described for agent authentication, access, content representation and payment."
    ],
    "opencode": [
      "OpenCode",
      "implementation",
      "Coding agent observed discovering and using Cloudflare's site search in the article."
    ],
    "cloudflare-opencode-demo": [
      "Cloudflare OpenCode documentation demo",
      "event",
      "Agent uses a discovered endpoint to answer a question about Cloudflare Artifacts."
    ],
    "cloudflare-search-customer-rollout": [
      "Search for Agents rollout terms",
      "artifact",
      "Availability and billing arrangements reported in Cloudflare's announcement."
    ],
    "cloudflare-zone-index-and-retrieve": [
      "Cloudflare zone provisioning and retrieval",
      "process",
      "Enable a zone, index it, advertise an endpoint, and return matching published passages."
    ],
    "cloudflare-search-enable": [
      "Enable zone search",
      "step",
      "Select the dashboard action or call the supported configuration API."
    ],
    "cloudflare-search-index": [
      "Provision and index the zone",
      "step",
      "Create an AI Search instance and crawl supported content."
    ],
    "cloudflare-search-advertise": [
      "Advertise site-owned search endpoint",
      "step",
      "Attach instructions and request metadata to HTML or Markdown responses."
    ],
    "cloudflare-search-serve": [
      "Resolve and serve query",
      "step",
      "Apply zone access policy and return ranked retrieved excerpts."
    ],
    "celso-martinho": [
      "Celso Martinho",
      "person",
      "Listed co-author of Introducing Search for Agents."
    ],
    "gabriel-massadas": [
      "Gabriel Massadas",
      "person",
      "Listed co-author of Introducing Search for Agents."
    ],
    "nelson-duarte": [
      "Nelson Duarte",
      "person",
      "Listed co-author of Introducing Search for Agents."
    ]
  },
  "claims": [
    [
      "cloudflare",
      "publishes",
      "cloudflare-agent-search-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "cloudflare-agent-search-article",
      "uses",
      "cloudflare-search-for-agents",
      "reported",
      [
        "r03",
        "r18",
        "s01"
      ]
    ],
    [
      "cloudflare-search-for-agents",
      "uses",
      "cloudflare-ai-search",
      "definition",
      [
        "r03",
        "r05",
        "s01"
      ],
      {
        "configuration": "Existing AI Search settings such as reranking and caching remain adjustable."
      }
    ],
    [
      "cloudflare-search-for-agents",
      "implements",
      "cloudflare-zone-index-and-retrieve",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r18"
      ]
    ],
    [
      "cloudflare-search-for-agents",
      "uses",
      "cloudflare-markdown-for-agents",
      "description",
      [
        "r04",
        "r08"
      ],
      {
        "scope": "Related content-negotiation strategy. Markdown front-matter advertisement requires both features enabled."
      }
    ],
    [
      "cloudflare-search-serve",
      "enforces",
      "cloudflare-zone-search-governance",
      "reported",
      [
        "r06"
      ],
      {
        "controls": [
          "bot management",
          "AI Crawl Control",
          "WAF"
        ]
      }
    ],
    [
      "cloudflare-search-advertise",
      "produces",
      "agent-search-discovery-metadata",
      "definition",
      [
        "r07",
        "r08"
      ],
      {
        "fields": [
          "agent:instructions",
          "agent:endpoint",
          "agent:method",
          "agent:documentation"
        ],
        "formats": "HTML meta tags or YAML front matter when Markdown conversion is active."
      }
    ],
    [
      "cloudflare-search-serve",
      "produces",
      "cloudflare-ranked-markdown-results",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "output": "Retrieved excerpts with relevance scores.",
        "query_types": "Keyword and natural language as supported by configured retrieval."
      }
    ],
    [
      "cloudflare-search-serve",
      "uses",
      "http-query-method",
      "description",
      [
        "r11",
        "r12"
      ],
      {
        "accepted_request_bodies": [
          "plain text",
          "JSON"
        ],
        "client_adoption": "Article discusses work or discussion in browsers, curl and undici."
      }
    ],
    [
      "query-rfc-10008",
      "contains",
      "http-query-method",
      "reported",
      [
        "r11"
      ],
      {
        "status": "IETF Proposed Standard, as reported June 2026."
      }
    ],
    [
      "james-snell",
      "author_of",
      "query-rfc-10008",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "cloudflare-opencode-demo",
      "uses",
      "opencode",
      "illustration",
      [
        "r13"
      ]
    ],
    [
      "cloudflare-opencode-demo",
      "uses",
      "agent-search-discovery-metadata",
      "illustration",
      [
        "r13"
      ]
    ],
    [
      "cloudflare-opencode-demo",
      "uses",
      "cloudflare-ranked-markdown-results",
      "illustration",
      [
        "r13"
      ],
      {
        "task": "Locate an Artifacts size limit. Agent reused the endpoint later in the session."
      }
    ],
    [
      "cloudflare",
      "uses",
      "cloudflare-search-for-agents",
      "reported",
      [
        "r14"
      ],
      {
        "scope": "Cloudflare reports pre-announcement real use on its developer documentation."
      }
    ],
    [
      "cloudflare-search-for-agents",
      "has_constraint",
      "cloudflare-search-customer-rollout",
      "reported",
      [
        "r05",
        "r15"
      ],
      {
        "scope": "At publication, all plans including Free subject to AI Search included usage and standard charges."
      }
    ],
    [
      "cloudflare-search-for-agents",
      "supports",
      "cloudflare-search-agent-readiness",
      "description",
      [
        "r16"
      ],
      {
        "scope": "Part of a broader framework that also covers access, authentication, representation and payment."
      }
    ],
    [
      "cloudflare-zone-index-and-retrieve",
      "has_step",
      "cloudflare-search-enable",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r07",
        "r09"
      ]
    ],
    [
      "cloudflare-zone-index-and-retrieve",
      "has_step",
      "cloudflare-search-index",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r07",
        "r09"
      ]
    ],
    [
      "cloudflare-zone-index-and-retrieve",
      "has_step",
      "cloudflare-search-advertise",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r07",
        "r09"
      ]
    ],
    [
      "cloudflare-zone-index-and-retrieve",
      "has_step",
      "cloudflare-search-serve",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r07",
        "r09"
      ]
    ],
    [
      "cloudflare-search-enable",
      "precedes",
      "cloudflare-search-index",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "cloudflare-zone-index-and-retrieve"
      }
    ],
    [
      "cloudflare-search-enable",
      "precedes",
      "cloudflare-search-advertise",
      "description",
      [
        "r03",
        "r07"
      ],
      {
        "workflow": "cloudflare-zone-index-and-retrieve"
      }
    ],
    [
      "cloudflare-search-index",
      "precedes",
      "cloudflare-search-serve",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "cloudflare-zone-index-and-retrieve"
      }
    ],
    [
      "cloudflare-search-advertise",
      "precedes",
      "cloudflare-search-serve",
      "description",
      [
        "r07",
        "r13"
      ],
      {
        "workflow": "cloudflare-zone-index-and-retrieve"
      }
    ],
    [
      "celso-martinho",
      "author_of",
      "cloudflare-agent-search-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "gabriel-massadas",
      "author_of",
      "cloudflare-agent-search-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "nelson-duarte",
      "author_of",
      "cloudflare-agent-search-article",
      "reported",
      [
        "r02"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r17": [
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
    ]
  },
  "raw_sha256": "b25b02b78ef3b85149d7d2bd149ca659095d64834b13c27e7c5ec27f079f6b12",
  "summary_sha256": "9bdd0b8a008ebf425eab8c757e73c1f1501e9bedee27d79c58efd12edff61b38"
}
-->
