---
title: Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte,
  Cloudflare
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://blog.cloudflare.com/search-for-agents/"
---
# Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare

## Overview

Cloudflare's **AI Search** already lets any site owner index their content and add retrieval-augmented search without building their own infrastructure, but setting it up and wiring agents to find it required manual configuration. **Search for Agents** collapses that into a single toggle: enabling it for a zone automatically creates an AI Search instance, indexes the site's content, and exposes a discoverable, Markdown-returning search endpoint under the site's own domain — one any AI agent on the internet can find and use, no integration work required from the site owner.

## Evidence and implications

- Cloudflare makes indexed site content discoverable through a site-owned search endpoint that returns Markdown for agent consumption.
- The service provides retrieval results. Any later synthesis and answer validation live in the client or surrounding agent workflow.
- The design reduces site-by-site integration work by pairing discovery with a standardized request surface.

## Topics covered

- 1. How It Works
- 2. Discoverability: How an Agent Finds the Search Endpoint
- 3. Searching Content: Retrieval, Not Generation
- 4. A New HTTP Method: `QUERY`
- 5. Demonstrated in a Real Agent Session
- 6. Rollout and Broader Context

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]

## Source

[Original source](https://blog.cloudflare.com/search-for-agents/)
