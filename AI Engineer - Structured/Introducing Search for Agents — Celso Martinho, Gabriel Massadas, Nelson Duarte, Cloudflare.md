---
title: Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte,
  Cloudflare
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare

## Overview

Cloudflare's **AI Search** already lets any site owner index their content and add retrieval-augmented search without building their own infrastructure, but setting it up and wiring agents to find it required manual configuration. **Search for Agents** collapses that into a single toggle: enabling it for a zone automatically creates an AI Search instance, indexes the site's content, and exposes a discoverable, Markdown-returning search endpoint under the site's own domain — one any AI agent on the internet can find and use, no integration work required from the site owner.

## Topics covered

- 1. How It Works
- 2. Discoverability: How an Agent Finds the Search Endpoint
- 3. Searching Content: Retrieval, Not Generation
- 4. A New HTTP Method: `QUERY`
- 5. Demonstrated in a Real Agent Session
- 6. Rollout and Broader Context

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/cloudflare-search-for-agents|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Introducing Search for Agents** (`[https://blog.cloudflare.com/search-for-agents/](https://blog.cloudflare.com/search-for-agents/)`), written by **Celso Martinho**, **Gabriel Massadas**, and **Nelson Duarte**, published on **2026-11-25** on the Cloudflare Blog, focusing on agent-facing web infrastructure, discoverability protocols, and retrieval APIs built for AI agents rather than human browsers.

### High-Level Overview

Cloudflare's **AI Search** already lets any site owner index their content and add retrieval-augmented search without building their own infrastructure, but setting it up and wiring agents to find it required manual configuration. **Search for Agents** collapses that into a single toggle: enabling it for a zone automatically creates an AI Search instance, indexes the site's content, and exposes a discoverable, Markdown-returning search endpoint under the site's own domain — one any AI agent on the internet can find and use, no integration work required from the site owner.

### 1. How It Works

- **Builds directly on Markdown for Agents:** Cloudflare's network already converts any HTML page to Markdown in real time for enabled zones via content-negotiation headers; Search for Agents extends that same network-level approach to search, automatically creating a zone's index and exposing search APIs any agent can discover and use, under the site's own domain (*"How it works"*).
    
- **One toggle, zero integration work:** Available to all customers (including Free, with limits) via the dashboard's Quick Actions or the API. Once enabled, Cloudflare creates the AI Search instance, starts crawling/indexing the zone's content, and the instance remains a normal AI Search instance underneath — reranking, cache settings, and other configuration options are all still available and adjustable (*"How it works"*, *"It's still an AI Search instance"*).
    
- **Search results are governed by existing domain controls:** Once indexed, any agent can query the site subject to the zone's existing bot management, AI Crawl Control, and WAF configuration (*"How it works"*).
    

### 2. Discoverability: How an Agent Finds the Search Endpoint

- **Self-advertising via page metadata:** Every HTML page on an enabled zone gets `<meta>` tags in its `<head>` — `agent:instructions`, `agent:endpoint`, `agent:method`, and `agent:documentation` — explicitly telling an agent to use the search API with keyword or natural-language queries *instead of* crawling individual pages, and that results come back as Markdown (*"Discoverability"*).
    
- **Same information via YAML front matter for Markdown responses:** If Markdown for Agents is also enabled, an agent requesting `Accept: text/markdown` gets the identical instructions/endpoint/method/documentation fields as YAML front matter instead of HTML meta tags (*"Discoverability"*).
    

### 3. Searching Content: Retrieval, Not Generation

- **Returns retrieved Markdown content, not a generated answer:** A query like `curl ".../.well-known/search?q=cloudflare+artifacts"` returns ranked document excerpts in Markdown with relevance scores — deliberately *not* an LLM-generated answer, since the requesting agent already has its own model and conversation context and just needs the raw relevant information from the site (*"Searching content"*).
    
- **Supports both keyword and natural-language queries:** Depending on the AI Search configuration, an agent can ask a full natural-language question (e.g., "What is the maximum push size for Cloudflare Artifacts?") and get back the relevant indexed section directly (*"Searching content"*).
    

### 4. A New HTTP Method: `QUERY`

- **`QUERY` is an IETF Proposed Standard (RFC 10008, June 2026), coauthored by a Cloudflare engineer (James Snell):** It lets a client send search criteria in a request body safely and idempotently, without modifying server state — a better fit for AI search than overloading `GET` query strings or using `POST` (which implies a state change) (*"Supporting a new HTTP method: QUERY"*).
    
- **Adoption is underway industry-wide:** Major browser vendors are discussing the RFC, and clients/frameworks including `curl` and `undici` are adopting or discussing adoption. Search for Agents supports `QUERY` natively with either a plain-text or JSON request body (*"Supporting a new HTTP method: QUERY"*).
    

### 5. Demonstrated in a Real Agent Session

- **OpenCode discovering and using the endpoint live:** When asked "What is the maximum push size for Cloudflare Artifacts?" inside an OpenCode session against Cloudflare's own developer docs (which have Search for Agents enabled), the agent discovers the search endpoint from the homepage, fetches `/.well-known/search` with the question, and returns a correct answer within seconds — and tends to reuse the discovered endpoint multiple times within the same session once it's found it (*"See it in action"*).
    
- **Already validated at production scale:** Cloudflare enabled Search for Agents on its own developer documentation ahead of the public announcement and reports agents reliably discovering and using the search API during real tasks (*"See it in action"*).
    

### 6. Rollout and Broader Context

- **Available to all customers today, priced as standard AI Search usage:** Ingesting content, storing the index, and serving queries all follow normal AI Search pricing and plan-level included usage/limits (*"Start using Search for Agents"*).
    
- **Part of a broader "Agent Readiness" push:** Cloudflare points site owners to a companion Agent Readiness framework covering how to guide agents on authentication, control what content agents can see, the format they receive it in, and how they might pay for it — positioning Search for Agents as one building block in a larger agent-facing web infrastructure effort (*"Start using Search for Agents"*).
    

[Introducing Search for Agents](https://blog.cloudflare.com/search-for-agents/)

This article directly covers Cloudflare's one-toggle Search for Agents feature: how it auto-provisions an AI Search instance and self-advertising discovery metadata for any zone, why it returns raw retrieved Markdown rather than a generated answer, its native support for the new IETF `QUERY` HTTP method, and a live demonstration of an OpenCode agent discovering and using the endpoint unassisted.
