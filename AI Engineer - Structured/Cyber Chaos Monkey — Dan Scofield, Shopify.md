---
title: Cyber Chaos Monkey — Dan Scofield, Shopify
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://shopify.engineering/cyber-chaos-monkey"
---
# Cyber Chaos Monkey — Dan Scofield, Shopify

## Overview

Shopify built the **Cyber Chaos Monkey (CCM)**—an agentic vulnerability hunter given live production credentials and full internal knowledge (source code, infrastructure records, past bug-bounty reports), steered by frontier "cyber models" to find novel ways to bypass its own safeguards. Named after Netflix's original Chaos Monkey, CCM applies chaos engineering to security: deliberately attacking production to find weaknesses before real attackers do. It has run tens of thousands of offensive engagements and surfaced dozens of impactful findings without causing an outage—the post is primarily about how its **containment architecture** makes that safe.

## Evidence and implications

- Shopify presents a defensive security evaluation case study. Its central concern is keeping testing within approved scope and preserving production safety.
- The reported controls include isolation, monitoring, explicit rules of engagement, and independent human oversight for consequential action.
- The case illustrates the governance burden of evaluating agents against sensitive systems. Its deployment details depend on Shopify’s own threat model and controls.

## Topics covered

- 1. Why Attack Your Own Production Systems
- 2. What CCM Is: Discovery + Sandbox, a Six-Step Engagement Loop
- 3. Technical Containment Controls
- 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity
- 5. The Underlying Argument

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Infrastructure and Safe Environments|Agent Infrastructure and Safe Environments]]

## Source

[Original source](https://shopify.engineering/cyber-chaos-monkey)
