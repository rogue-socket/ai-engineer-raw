---
title: How AI Changes the Role of Applied Scientists — Tilman Drerup, Instacart
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# How AI Changes the Role of Applied Scientists — Tilman Drerup, Instacart

## Overview

Instacart's Economics team—an applied science team sitting at the intersection of machine learning engineering and economics—analyzes three years (2023–2025) of its own GitHub activity to empirically test labor-economics predictions about how AI should reshape a knowledge-work role. Framing a scientist's job as a bundle of tasks, each with its own "production function," the authors show that AI's productivity gains are highly uneven across task types: standardized, pattern-matchable work (ML pipelines, data transforms, boilerplate) shrinks as a share of effort even as its raw output rises, while entirely new task categories (frontend/UI, platform/tooling) become newly *feasible* for non-specialists as AI raises their competence above a minimum viable threshold.

## Topics covered

- 1. The Theoretical Framework
- 2. The Data: Three Years of GitHub Activity
- 3. Productivity Roughly Doubled, With Clear Inflection Points
- 4. Differential Skills Drive Redistribution and Task Diversification
- 5. A Pitfall: Platformization Tensions
- 6. Looking Ahead

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/instacart-applied-science-roles|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **How AI Changes the Role of Applied Scientists** (`[https://tech.instacart.com/how-ai-changes-the-role-of-applied-scientists-895192d5e114](https://tech.instacart.com/how-ai-changes-the-role-of-applied-scientists-895192d5e114)`), written by **Tilman Drerup** (with Levi Boxell and Alexandr Lenk), published on **2026-05-22** on tech-at-instacart, focusing on how AI tooling is empirically reshaping the task portfolio of an applied science/economics team, grounded in labor economics theory and three years of the team's own GitHub data.

### High-Level Overview

Instacart's Economics team—an applied science team sitting at the intersection of machine learning engineering and economics—analyzes three years (2023–2025) of its own GitHub activity to empirically test labor-economics predictions about how AI should reshape a knowledge-work role. Framing a scientist's job as a bundle of tasks, each with its own "production function," the authors show that AI's productivity gains are highly uneven across task types: standardized, pattern-matchable work (ML pipelines, data transforms, boilerplate) shrinks as a share of effort even as its raw output rises, while entirely new task categories (frontend/UI, platform/tooling) become newly *feasible* for non-specialists as AI raises their competence above a minimum viable threshold.

### 1. The Theoretical Framework

- **A role as a bundle of tasks, each with its own production function:** Drawing on Autor/Levy/Murnane (2003) and Acemoglu/Autor (2011), the team models an applied scientist's job as a set of distinct tasks, each with a production function describing how much output a given level of effort produces. Comparing production functions across tasks determines time allocation, and AI's uneven effect across task types (bigger on coding, smaller on causal inference) should visibly redistribute that allocation (*"Background & Theoretical Framework"*).
    
- **A discontinuous effect is possible, not just a continuous one:** In some tasks, AI doesn't just make an already-competent person faster—it can push someone's competence *above* a minimum-viability threshold for an entirely new task category, making it feasible for the first time (e.g., an economist with no frontend experience shipping a working web app) (*"Background & Theoretical Framework"*).
    

### 2. The Data: Three Years of GitHub Activity

- **Methodology:** Every PR from the team between 2023 and 2025 was classified by an LLM into one of eight categories (ML/Model Dev, Data Pipelines, Platform/Tooling, Analysis/Research, Infra/DevOps, Frontend/UI, Experimentation, Other), based on title, description, and changed files—using PRs and lines-of-code per person as (imperfect but directionally useful) productivity proxies, with team hiring criteria held constant across the period to rule out composition effects (*"The Data: GitHub Contributions"*).
    

### 3. Productivity Roughly Doubled, With Clear Inflection Points

- **PRs and LoC per person both roughly doubled** relative to the 2023H1 baseline, with the increase accelerating over time as tooling matured: a small bump in late 2023 (early AI productivity tools), a much larger jump in H1 2025 (broader Cursor-agent adoption across the team), and a further substantial acceleration in 2026 as Claude was integrated—monthly Claude usage days across the team rose more than 400% between January and April 2026 alone (*"Productivity"*).
    

### 4. Differential Skills Drive Redistribution and Task Diversification

- **Individuals cover more distinct task categories:** The average number of unique task categories per team member rose 33% (+~1.3 categories), and the average share of work *outside* each person's primary category rose ~37%—meaning work became more diverse and less concentrated per person, not just faster (*"Differential Skills Drive Redistribution and Task Diversification"*).
    
- **Standardized "Core ML" work shrank as a share, even as its output grew:** Data Pipelines/ML Model Dev fell from 73% to 64% of the team's PRs, and traditional productionization infra fell from 7.8% to 4.1%—consistent with AI compressing the time these boilerplate-heavy tasks require, freeing capacity even as their total output kept rising (*"Differential Skills Drive Redistribution and Task Diversification"*).
    
- **Freed capacity flowed into newly feasible task types:** Platform/Tooling PR share more than doubled (~5.2%→~12.1%), and **Frontend/UI emerged as an entirely new category**—economists with no prior frontend experience began shipping full-stack internal web applications, work that previously would have required delegating to a separate engineering team entirely (*"Differential Skills Drive Redistribution and Task Diversification"*).
    
- **The economic mechanism—coordination-tax arbitrage:** When the self-production cost of doing something yourself with AI falls below the cost of delegating to a specialist plus the coordination tax (describing requirements, getting on another team's roadmap, iterating on designs), the task migrates to whoever can now do it themselves. This happens both across teams (scientists absorbing frontend work) and within teams (individuals becoming more self-sufficient generally) (*"Differential Skills Drive Redistribution and Task Diversification"*).
    
- **A concrete example—Apex:** An internal experimentation-dashboarding and NPV-grounded decisioning tool, built end-to-end by the Economics team itself. Spinning up a dedicated cross-team project for it beforehand would have been hard to justify (unproven use case, fuzzy requirements)—AI made self-production cheap enough to ship a working version, expose it to real users, and let adoption decide which parts deserved further investment, with validated pieces later graduating into the company's central experimentation platform (*"Differential Skills Drive Redistribution and Task Diversification"*).
    

### 5. A Pitfall: Platformization Tensions

- **The build-a-platform-or-not calculation gets murkier, not simpler, with AI:** Platformizing a repeated task is worth it when fixed cost < expected future uses × manual-cost-savings-per-use. AI lowers the fixed cost of building a platform, *but also* lowers the per-instance manual cost of just doing the task bespoke each time—so the net effect on whether platformizing is worth it is ambiguous and task-dependent (*"A Pitfall: Platformization Tensions"*).
    
- **A platform bet that AI arguably undermined:** The team had earlier built **CIP**, a UI-based Causal Inference Platform giving company-wide access to standardized methods like synthetic controls—a reasonable platformization bet at the time (automate a repeated analytical workflow behind a clean interface). But as AI coding assistants made *bespoke* causal inference dramatically faster, the UI's constraints became a liability rather than an asset: a user can now simply tell an agent "use a synthetic control to estimate the impact of our investments in region A on GTV," and the agent can use internal MCPs to explore annotated data tables, write the estimation/visualization code, and run it against real data in one shot—with far more flexibility than a constrained dashboard UI allows (*"A Pitfall: Platformization Tensions"*).
    
- **The implication for platform design:** For some use cases (like causal inference), the better model may be **machine-interactable tools**—MCPs and Agentic Skills an AI can invoke flexibly—rather than **human-interactable dashboards** that lock users into one workflow. Such tools can still enforce vetted methodological standardization (e.g., defaulting to synthetic difference-in-differences over vanilla synthetic controls, or running specific falsification tests) while letting users work inside whatever agentic environment they're already using. The team's framing: they correctly identified the impulse to platformize, but may have gotten the *form* of the platform wrong for an agentic-first world (*"A Pitfall: Platformization Tensions"*).
    

### 6. Looking Ahead

- **A possible second reallocation wave:** As AI's cost on the newly-absorbed tasks (frontend, platform/tooling) continues to fall, economic theory predicts those same tasks could eventually migrate back out of the portfolio again—with effort reallocating toward the judgment-intensive work where the human-AI productivity gap remains largest: problem framing, modeling, causal identification, and deciding which results to trust (*"Conclusion"*).
    

[How AI Changes the Role of Applied Scientists](https://tech.instacart.com/how-ai-changes-the-role-of-applied-scientists-895192d5e114)

This article directly covers Instacart's empirical, economics-grounded analysis of how AI tooling (Cursor agents, then Claude) redistributed an applied science team's task portfolio over three years—shrinking standardized ML/infra work as a share even as output grew, unlocking new task categories like Frontend/UI for non-specialists, and surfacing a genuine tension in deciding whether and how to platformize work once AI has changed both the fixed and marginal cost of doing it bespoke.
