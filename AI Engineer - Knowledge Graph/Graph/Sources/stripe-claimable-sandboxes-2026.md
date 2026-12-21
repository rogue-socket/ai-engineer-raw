---
type: kg-source
kg_id: stripe-claimable-sandboxes-2026
document_key: "stripe.dev/blog/claimable-sandboxes-frictionless-stripe-accounts-for-agents"
raw_sha256: 3cd09b967ceae7f1c258fda148aef6d1d9f15ca8ca06962115dcbbb85d1b8368
summary_sha256: 2df4c159b8a2f65e74e2abe8ae663dd8966e82ad070a4f7a8c4a7f7f5305bfd0
source_kind: article
tags: ["kg/source", "source/article", "topic/infrastructure", "topic/agent-safety"]
source_url: "https://stripe.dev/blog/claimable-sandboxes-frictionless-stripe-accounts-for-agents"
published: "2026-11-02"
---
# Claimable Sandboxes

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Raw note]] · [[AI Engineer - Structured/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Structured note]]

[Published source](https://stripe.dev/blog/claimable-sandboxes-frictionless-stripe-accounts-for-agents)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe|Stripe]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · reported · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-2bdd868afa12
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claimable-sandbox|Stripe claimable sandbox]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/integration-signup-friction|Integration signup friction]] · description · condition = A one-minute signup interrupts integrations that agents reduce from roughly 40 min to a few minutes. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r15|r15]] [[#Evidence r17|r17]] [[#Evidence s01|s01]] ^a-e20ef0c4087a
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claimable-sandbox|Stripe claimable sandbox]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-test-mode-api-key|Scoped test-mode API key]] · description · surfaces = Docs, API for platforms and CLI; production infrastructure serves test-only objects. · isolation = Dedicated key type and rate-limit tier. · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r11|r11]] ^a-bb2e1833f2ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-stock-pool|Stock ready sandbox pool]] · description · [[#Evidence r08|r08]] ^a-423ddced46f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] · description · [[#Evidence r08|r08]] ^a-86ab62d960ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-sandbox|Claim sandbox]] · description · [[#Evidence r05|r05]] [[#Evidence r13|r13]] ^a-e92084d66ed2
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-expire-sandbox|Expire unclaimed sandbox]] · description · [[#Evidence r09|r09]] ^a-ee07402f7b1b
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-tailored-onboarding|Tailored Stripe onboarding]] · description · [[#Evidence r14|r14]] ^a-93861885f8d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-stock-pool|Stock ready sandbox pool]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal|Temporal]] · description · role = Scheduled pre-provisioning to avoid request-time latency. · [[#Evidence r08|r08]] ^a-36c5affff341
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-stock-pool|Stock ready sandbox pool]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-pool|Partitioned Stripe sandbox pool]] · description · partition = Country, use case and platform with independent quotas. · [[#Evidence r08|r08]] [[#Evidence r11|r11]] ^a-d679fbdc1fa9
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-stock-pool|Stock ready sandbox pool]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · [[#Evidence r08|r08]] ^a-fce349655c77
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-pool|Partitioned Stripe sandbox pool]] · description · [[#Evidence r08|r08]] ^a-16e42c77fd19
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-sandbox|Claim sandbox]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · condition = User elects to claim after building and verifying integration. · [[#Evidence r05|r05]] [[#Evidence r13|r13]] ^a-0b364686fee6
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-expire-sandbox|Expire unclaimed sandbox]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · condition = Sandbox remains unclaimed after TTL. · [[#Evidence r09|r09]] ^a-fdc810a0a361
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-expire-sandbox|Expire unclaimed sandbox]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal|Temporal]] · description · purpose = Bound ongoing storage cost with independent deletion workflow. · [[#Evidence r09|r09]] ^a-c53464f9a562
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-sandbox|Claim sandbox]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-live-account|Stripe live account]] · description · changes = Set new parent, claim state and both account access grants; copy settings sync or async as needed. · [[#Evidence r13|r13]] ^a-c7aa81192879
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-sandbox|Claim sandbox]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-tailored-onboarding|Tailored Stripe onboarding]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · [[#Evidence r14|r14]] ^a-2f5a098d9ee1
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-tailored-onboarding|Tailored Stripe onboarding]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claimable-sandbox|Stripe claimable sandbox]] · description · selection = Prior patterns such as subscription pricing inform the onboarding flow. · [[#Evidence r14|r14]] ^a-108d75f6a016
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-lifecycle-event|Stripe sandbox lifecycle event]] · description · transport = Partner webhooks across creation, warning, expiration and claim. · [[#Evidence r14|r14]] ^a-4f3e071008cd
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-sandbox|Claim sandbox]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-link|Sandbox claim link]] · description · expires days = 7 · renewal = Generate a fresh link · provenance = Email shown during claim for CLI/API; docs use browser cookies. · [[#Evidence r10|r10]] [[#Evidence r14|r14]] ^a-058a1bf062b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-cli-abuse-control|CLI provisioning abuse control]] · description · controls = Claim provenance, isolated rate limits, server-validated expiring proof of work for terminal provisioning, and browser CAPTCHA for docs. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r17|r17]] ^a-ef03f4e609b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-adoption|Stripe sandbox adoption measurements]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/mathew-varughese|Mathew Varughese]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-f1f3b13cca3d
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-adoption|Stripe sandbox adoption measurements]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/cara-mecozzi|Cara Mecozzi]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-933c297213e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-adoption|Stripe sandbox adoption measurements]] **has value** 50000 sandboxes/day · reported · bound = More than · scope = Provider-reported at article time · [[#Evidence r07|r07]] ^a-a84777688dca
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-adoption|Stripe sandbox adoption measurements]] **has value** 100000 businesses started · reported · bound = More than · scope = Provider-reported at article time · [[#Evidence r03|r03]] ^a-c5469c3edc37
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-adoption|Stripe sandbox adoption measurements]] **has value** 3000000 USD weekly payment volume · reported · bound = More than · scope = Provider-reported at article time · [[#Evidence r03|r03]] ^a-0827293685c1

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification and source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-f1f3b13cca3d|a-f1f3b13cca3d]] [[#^a-933c297213e8|a-933c297213e8]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-2bdd868afa12|a-2bdd868afa12]] [[#^a-e20ef0c4087a|a-e20ef0c4087a]] [[#^a-bb2e1833f2ae|a-bb2e1833f2ae]] [[#^a-f1f3b13cca3d|a-f1f3b13cca3d]] [[#^a-933c297213e8|a-933c297213e8]] [[#^a-c5469c3edc37|a-c5469c3edc37]] [[#^a-0827293685c1|a-0827293685c1]]
- r04 · Raw 11–11 · 1. Why This Exists: Agent Speed Exposes Signup Friction · [[#Evidence r04|evidence]] for [[#^a-e20ef0c4087a|a-e20ef0c4087a]]
- r05 · Raw 13–13 · 1. Why This Exists: Agent Speed Exposes Signup Friction · [[#Evidence r05|evidence]] for [[#^a-e20ef0c4087a|a-e20ef0c4087a]] [[#^a-e92084d66ed2|a-e92084d66ed2]] [[#^a-0b364686fee6|a-0b364686fee6]]
- r06 · Raw 15–15 · 1. Why This Exists: Agent Speed Exposes Signup Friction · [[#Evidence r06|evidence]] for [[#^a-bb2e1833f2ae|a-bb2e1833f2ae]]
- r07 · Raw 20–20 · 2. Under the Hood: Latency, Cost, and a "Hot-and-Ready" Pool · [[#Evidence r07|evidence]] for [[#^a-bb2e1833f2ae|a-bb2e1833f2ae]] [[#^a-a84777688dca|a-a84777688dca]]
- r08 · Raw 22–22 · 2. Under the Hood: Latency, Cost, and a "Hot-and-Ready" Pool · [[#Evidence r08|evidence]] for [[#^a-423ddced46f9|a-423ddced46f9]] [[#^a-86ab62d960ba|a-86ab62d960ba]] [[#^a-36c5affff341|a-36c5affff341]] [[#^a-d679fbdc1fa9|a-d679fbdc1fa9]] [[#^a-fce349655c77|a-fce349655c77]] [[#^a-16e42c77fd19|a-16e42c77fd19]]
- r09 · Raw 24–24 · 2. Under the Hood: Latency, Cost, and a "Hot-and-Ready" Pool · [[#Evidence r09|evidence]] for [[#^a-ee07402f7b1b|a-ee07402f7b1b]] [[#^a-fdc810a0a361|a-fdc810a0a361]] [[#^a-c53464f9a562|a-c53464f9a562]]
- r10 · Raw 29–29 · 3. Security: A Frictionless CLI Still Needs Abuse Protection · [[#Evidence r10|evidence]] for [[#^a-058a1bf062b6|a-058a1bf062b6]] [[#^a-ef03f4e609b4|a-ef03f4e609b4]]
- r11 · Raw 31–31 · 3. Security: A Frictionless CLI Still Needs Abuse Protection · [[#Evidence r11|evidence]] for [[#^a-bb2e1833f2ae|a-bb2e1833f2ae]] [[#^a-d679fbdc1fa9|a-d679fbdc1fa9]] [[#^a-ef03f4e609b4|a-ef03f4e609b4]]
- r12 · Raw 33–33 · 3. Security: A Frictionless CLI Still Needs Abuse Protection · [[#Evidence r12|evidence]] for [[#^a-ef03f4e609b4|a-ef03f4e609b4]]
- r13 · Raw 38–38 · 4. Claiming and Onboarding · [[#Evidence r13|evidence]] for [[#^a-e92084d66ed2|a-e92084d66ed2]] [[#^a-0b364686fee6|a-0b364686fee6]] [[#^a-c7aa81192879|a-c7aa81192879]]
- r14 · Raw 40–40 · 4. Claiming and Onboarding · [[#Evidence r14|evidence]] for [[#^a-93861885f8d0|a-93861885f8d0]] [[#^a-2f5a098d9ee1|a-2f5a098d9ee1]] [[#^a-108d75f6a016|a-108d75f6a016]] [[#^a-4f3e071008cd|a-4f3e071008cd]] [[#^a-058a1bf062b6|a-058a1bf062b6]]
- r15 · Raw 45–45 · 5. The Underlying Philosophy · [[#Evidence r15|evidence]] for [[#^a-e20ef0c4087a|a-e20ef0c4087a]]
- r16 · Raw 48–48 · 5. The Underlying Philosophy · metadata · Classification and source link.
- r17 · Raw 50–50 · 5. The Underlying Philosophy · [[#Evidence r17|evidence]] for [[#^a-e20ef0c4087a|a-e20ef0c4087a]] [[#^a-ef03f4e609b4|a-ef03f4e609b4]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-2bdd868afa12|a-2bdd868afa12]] [[#^a-e20ef0c4087a|a-e20ef0c4087a]] [[#^a-f1f3b13cca3d|a-f1f3b13cca3d]] [[#^a-933c297213e8|a-933c297213e8]]
- s02 · Structured 18–18 · Topics covered · navigation · Section outline and topic navigation.
- s03 · Structured 19–19 · Topics covered · navigation · Section outline and topic navigation.
- s04 · Structured 20–20 · Topics covered · navigation · Section outline and topic navigation.
- s05 · Structured 21–21 · Topics covered · navigation · Section outline and topic navigation.
- s06 · Structured 22–22 · Topics covered · navigation · Section outline and topic navigation.
- s07 · Structured 26–26 · Knowledge graph · navigation · Section outline and topic navigation.

### Evidence r02

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Claimable sandboxes: Frictionless Stripe accounts for agents** (`[https://stripe.dev/blog/claimable-sandboxes-frictionless-stripe-accounts-for-agents](https://stripe.dev/blog/claimable-sandboxes-frictionless-stripe-accounts-for-agents)`), written by **Mathew Varughese** (Software Engineer, Stripe) and **Cara Mecozzi** (Technical Writer, Stripe), published on **2026-11-02** on the Stripe Dev Blog, focusing on engineering setups and developer-experience tooling that removes signup friction for coding agents building and testing payment integrations.

### Evidence r03

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · High-Level Overview · lines 7–7

> Stripe built **claimable sandboxes**—fully functioning Stripe test environments with working API keys that require **zero registration** to acquire—specifically because agent-driven integration work compresses what used to be a 40-minute task into a few minutes, making even a one-minute signup flow a disproportionate interruption. Partners like Vercel, Replit, and Lovable asked for a way to let their users (and agents) provision test keys instantly; Stripe responded with a primitive now exposed via docs, API, and a dedicated `stripe sandbox create` CLI command built specifically for agents. More than 100,000 businesses have since been started via a claimable sandbox, with weekly payment volume through this path surpassing $3M.

### Evidence r04

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 1. Why This Exists: Agent Speed Exposes Signup Friction · lines 11–11

> - **The core insight:** "When it takes 40 minutes to build a payments integration, spending a minute signing up isn't that big of a deal. But when an agent only takes a few minutes to build an integration, suddenly the signup friction becomes more apparent." Coding agents compress integration work so much that every remaining interruption becomes disproportionately visible (*opening*).

### Evidence r05

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 1. Why This Exists: Agent Speed Exposes Signup Friction · lines 13–13

> - **Delaying registration preserves flow state:** A claimable sandbox lets a user (or their agent) build and verify a full payment integration first, then "claim" the sandbox—attaching it to a real account—only once they're ready, avoiding a context switch mid-build (*opening*).

### Evidence r06

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 1. Why This Exists: Agent Speed Exposes Signup Friction · lines 15–15

> - **Three surfaces for the same primitive:** **Docs** (logged-out visitors to docs.stripe.com get a unique sandbox for interactive code snippets and a Workbench shell), **API** (the Claimable Sandboxes API, for platforms like Vercel/Replit/Lovable to provision sandboxes for their own users), and **CLI** (`stripe sandbox create`, designed with no signup specifically so an agent can get working keys with zero browser registration) (*"This post will detail how we built these..."*).

### Evidence r07

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 2. Under the Hood: Latency, Cost, and a "Hot-and-Ready" Pool · lines 20–20

> - **Scale:** Stripe provisions over 50,000 sandboxes a day, each backed by fully functioning API keys served by Stripe's *production* infrastructure (even though they only touch test-mode objects)—raising real latency, security, and cost questions (*"Under the hood"*).

### Evidence r08

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 2. Under the Hood: Latency, Cost, and a "Hot-and-Ready" Pool · lines 22–22

> - **Solving latency with a pre-populated pool:** Rather than provisioning a sandbox synchronously on request (which takes a few seconds), Stripe runs a Temporal-driven cron workflow that keeps a pool of "hot-and-ready sandboxes" populated in advance, partitioned by country, use case, and developer platform—so a request (e.g., Claude Code running `stripe sandbox create`) just pulls a ready-made sandbox from the matching partition, each with its own rate limits (*"Under the hood"*).

### Evidence r09

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 2. Under the Hood: Latency, Cost, and a "Hot-and-Ready" Pool · lines 24–24

> - **Solving cost with TTLs and a deletion pipeline:** The expensive part isn't creating a sandbox, it's storing an unbounded amount of test data indefinitely. Stripe sets expiry dates on unclaimed sandboxes and runs a separate Temporal-based sweeper job that deletes sandboxes (and their data) once they pass their TTL (*"Under the hood"*).

### Evidence r10

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 3. Security: A Frictionless CLI Still Needs Abuse Protection · lines 29–29

> - **Email required for CLI/API, cookies for docs:** To prevent phishing (where an attacker collects sandboxes and tricks users into claiming malicious ones), the CLI/API flows require an email address up front, shown during the claim step so the provenance of the link is clear; the docs flow instead relies on browser cookies (*"Security and keeping the rest of Stripe safe..."*).

### Evidence r11

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 3. Security: A Frictionless CLI Still Needs Abuse Protection · lines 31–31

> - **A dedicated API key type and rate-limiting tier:** Claimable-sandbox traffic uses its own Stripe API key type with its own rate limits, isolating it from the rest of Stripe's systems; the API additionally partitions the pool per-provider so one partner integration can't drain the shared pool for everyone else (*"Security and keeping the rest of Stripe safe..."*).

### Evidence r12

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 3. Security: A Frictionless CLI Still Needs Abuse Protection · lines 33–33

> - **A proof-of-work puzzle built for a captcha-free CLI:** Browser-based captchas (hCaptcha, used for the docs flow) aren't viable in a terminal, and any browser pop-up would break the frictionless CLI experience Stripe wanted. So the CLI flow uses a proof-of-work system resembling **mCaptcha**: the server generates a random salt, a secret number (whose size sets difficulty), and a challenge (the hash of the two); the CLI must brute-force the secret number until its hash matches the challenge, then submit it back for verification. Difficulty scales dynamically based on current server load and fraud signals tied to the supplied email, alongside HMAC-signed challenges and built-in salt expiry (*"Security and keeping the rest of Stripe safe..."*).

### Evidence r13

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 4. Claiming and Onboarding · lines 38–38

> - **Reparenting:** Stripe accounts form a graph where sandboxes are children of live-mode accounts, and a single Stripe "user" object can hold access to multiple accounts. Claiming a sandbox runs an operation called **reparenting**: selecting the live-mode account, making it the sandbox's new parent, marking the sandbox claimed, and granting the user access to both accounts—copying relevant business settings (name, time zone, country) either synchronously or asynchronously depending on latency sensitivity (*"Claiming a sandbox and onboarding"*).

### Evidence r14

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 4. Claiming and Onboarding · lines 40–40

> - **Tailored onboarding and webhook lifecycle:** Post-claim, the user enters an onboarding flow tailored to patterns detected in their sandbox activity (e.g., a subscription-based pricing model triggers a subscription-business onboarding flow). For API-based platforms, Stripe emits webhooks at every lifecycle stage (creation, upcoming expiration, expiration, claim) and emails the platform's user a claim link that expires after 7 days (refreshable by generating a new one) (*"Claiming a sandbox and onboarding"*).

### Evidence r15

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 5. The Underlying Philosophy · lines 45–45

> - **"Fast bikes won't save you from bad infrastructure":** The closing framing is that coding agents compress integration work dramatically, but that speed just makes every remaining friction point (like a signup wall) more visible, not less important—agents still need genuinely good developer experience around them to actually deliver on that speed (*"Conclusion"*).

### Evidence r17

[[AI Engineer - Raw/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · 5. The Underlying Philosophy · lines 50–50

> This article directly covers how Stripe built a registration-free sandbox primitive—spanning docs, API, and a dedicated `stripe sandbox create` CLI command—specifically so coding agents can provision working test payment keys instantly, backed by a pre-populated sandbox pool, TTL-based cleanup, and a proof-of-work puzzle for captcha-free CLI abuse protection.

### Evidence s01

[[AI Engineer - Structured/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Source note]] · Overview · lines 14–14

> Stripe built **claimable sandboxes**—fully functioning Stripe test environments with working API keys that require **zero registration** to acquire—specifically because agent-driven integration work compresses what used to be a 40-minute task into a few minutes, making even a one-minute signup flow a disproportionate interruption. Partners like Vercel, Replit, and Lovable asked for a way to let their users (and agents) provision test keys instantly; Stripe responded with a primitive now exposed via docs, API, and a dedicated `stripe sandbox create` CLI command built specifically for agents. More than 100,000 businesses have since been started via a claimable sandbox, with weekly payment volume through this path surpassing $3M.

<!-- kg-data
{
  "id": "stripe-claimable-sandboxes-2026",
  "raw": "Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe.md",
  "title": "Claimable Sandboxes",
  "source_kind": "article",
  "url": "https://stripe.dev/blog/claimable-sandboxes-frictionless-stripe-accounts-for-agents",
  "published": "2026-11-02",
  "entities": {
    "stripe": [
      "Stripe",
      "organization",
      "Payments company operating the claimable sandbox system."
    ],
    "mathew-varughese": [
      "Mathew Varughese",
      "person",
      "Stripe engineer co-authoring the claimable sandbox article."
    ],
    "cara-mecozzi": [
      "Cara Mecozzi",
      "person",
      "Stripe technical writer co-authoring the claimable sandbox article."
    ],
    "stripe-claimable-sandbox": [
      "Stripe claimable sandbox",
      "environment",
      "Test payment account available before registration and claimable into a live Stripe account."
    ],
    "stripe-sandbox-provisioning": [
      "Stripe sandbox provisioning lifecycle",
      "process",
      "Pre-provision scoped test accounts, issue one from a matching pool, and later claim or expire it."
    ],
    "stripe-stock-pool": [
      "Stock ready sandbox pool",
      "step",
      "Provision sandboxes in advance using a scheduled workflow."
    ],
    "stripe-assign-sandbox": [
      "Assign matched sandbox",
      "step",
      "Select a prepared test account from a matching partition."
    ],
    "stripe-claim-sandbox": [
      "Claim sandbox",
      "step",
      "Attach the test account to the chosen live account, grant access and mark ownership."
    ],
    "stripe-expire-sandbox": [
      "Expire unclaimed sandbox",
      "step",
      "Sweep past-TTL sandbox resources and their test data."
    ],
    "stripe-tailored-onboarding": [
      "Tailored Stripe onboarding",
      "step",
      "Select onboarding after claim based on prior test-mode activity."
    ],
    "stripe-sandbox-pool": [
      "Partitioned Stripe sandbox pool",
      "state",
      "Ready accounts divided by country, use and partner."
    ],
    "stripe-test-mode-api-key": [
      "Scoped test-mode API key",
      "artifact",
      "Credential backed by normal service infrastructure but limited to test-mode objects and dedicated rate limits."
    ],
    "stripe-live-account": [
      "Stripe live account",
      "artifact",
      "The live-mode account that becomes the parent of a claimed sandbox."
    ],
    "stripe-sandbox-lifecycle-event": [
      "Stripe sandbox lifecycle event",
      "event",
      "Creation, impending expiry, expiry or successful claim communicated to platform partners."
    ],
    "stripe-claim-link": [
      "Sandbox claim link",
      "artifact",
      "Emailed pending account-claim link with expiration and refresh behavior."
    ],
    "stripe-cli-abuse-control": [
      "CLI provisioning abuse control",
      "rule",
      "Layered provenance and resource protections for registration-free test provisioning."
    ],
    "stripe-sandbox-adoption": [
      "Stripe sandbox adoption measurements",
      "result",
      "Provider-reported provision volume, business creation and payment volume."
    ],
    "integration-signup-friction": [
      "Integration signup friction",
      "problem",
      "Context switching imposed by account registration before an integration can be tested."
    ]
  },
  "claims": [
    [
      "stripe",
      "performs",
      "stripe-sandbox-provisioning",
      "reported",
      [
        "r03",
        "s01"
      ]
    ],
    [
      "stripe-claimable-sandbox",
      "mitigates",
      "integration-signup-friction",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r15",
        "r17",
        "s01"
      ],
      {
        "condition": "A one-minute signup interrupts integrations that agents reduce from roughly 40 min to a few minutes."
      }
    ],
    [
      "stripe-claimable-sandbox",
      "uses",
      "stripe-test-mode-api-key",
      "description",
      [
        "r03",
        "r06",
        "r07",
        "r11"
      ],
      {
        "surfaces": "Docs, API for platforms and CLI; production infrastructure serves test-only objects.",
        "isolation": "Dedicated key type and rate-limit tier."
      }
    ],
    [
      "stripe-sandbox-provisioning",
      "has_step",
      "stripe-stock-pool",
      "description",
      [
        "r08"
      ]
    ],
    [
      "stripe-sandbox-provisioning",
      "has_step",
      "stripe-assign-sandbox",
      "description",
      [
        "r08"
      ]
    ],
    [
      "stripe-sandbox-provisioning",
      "has_step",
      "stripe-claim-sandbox",
      "description",
      [
        "r05",
        "r13"
      ]
    ],
    [
      "stripe-sandbox-provisioning",
      "has_step",
      "stripe-expire-sandbox",
      "description",
      [
        "r09"
      ]
    ],
    [
      "stripe-sandbox-provisioning",
      "has_step",
      "stripe-tailored-onboarding",
      "description",
      [
        "r14"
      ]
    ],
    [
      "stripe-stock-pool",
      "uses",
      "temporal",
      "description",
      [
        "r08"
      ],
      {
        "role": "Scheduled pre-provisioning to avoid request-time latency."
      }
    ],
    [
      "stripe-stock-pool",
      "produces",
      "stripe-sandbox-pool",
      "description",
      [
        "r08",
        "r11"
      ],
      {
        "partition": "Country, use case and platform with independent quotas."
      }
    ],
    [
      "stripe-stock-pool",
      "precedes",
      "stripe-assign-sandbox",
      "description",
      [
        "r08"
      ],
      {
        "workflow": "stripe-sandbox-provisioning"
      }
    ],
    [
      "stripe-assign-sandbox",
      "consumes",
      "stripe-sandbox-pool",
      "description",
      [
        "r08"
      ]
    ],
    [
      "stripe-assign-sandbox",
      "branches_to",
      "stripe-claim-sandbox",
      "description",
      [
        "r05",
        "r13"
      ],
      {
        "workflow": "stripe-sandbox-provisioning",
        "condition": "User elects to claim after building and verifying integration."
      }
    ],
    [
      "stripe-assign-sandbox",
      "branches_to",
      "stripe-expire-sandbox",
      "description",
      [
        "r09"
      ],
      {
        "workflow": "stripe-sandbox-provisioning",
        "condition": "Sandbox remains unclaimed after TTL."
      }
    ],
    [
      "stripe-expire-sandbox",
      "uses",
      "temporal",
      "description",
      [
        "r09"
      ],
      {
        "purpose": "Bound ongoing storage cost with independent deletion workflow."
      }
    ],
    [
      "stripe-claim-sandbox",
      "uses",
      "stripe-live-account",
      "description",
      [
        "r13"
      ],
      {
        "changes": "Set new parent, claim state and both account access grants; copy settings sync or async as needed."
      }
    ],
    [
      "stripe-claim-sandbox",
      "precedes",
      "stripe-tailored-onboarding",
      "description",
      [
        "r14"
      ],
      {
        "workflow": "stripe-sandbox-provisioning"
      }
    ],
    [
      "stripe-tailored-onboarding",
      "consumes",
      "stripe-claimable-sandbox",
      "description",
      [
        "r14"
      ],
      {
        "selection": "Prior patterns such as subscription pricing inform the onboarding flow."
      }
    ],
    [
      "stripe-sandbox-provisioning",
      "produces",
      "stripe-sandbox-lifecycle-event",
      "description",
      [
        "r14"
      ],
      {
        "transport": "Partner webhooks across creation, warning, expiration and claim."
      }
    ],
    [
      "stripe-claim-sandbox",
      "uses",
      "stripe-claim-link",
      "description",
      [
        "r10",
        "r14"
      ],
      {
        "expires_days": 7,
        "renewal": "Generate a fresh link",
        "provenance": "Email shown during claim for CLI/API; docs use browser cookies."
      }
    ],
    [
      "stripe-sandbox-provisioning",
      "enforces",
      "stripe-cli-abuse-control",
      "description",
      [
        "r10",
        "r11",
        "r12",
        "r17"
      ],
      {
        "controls": "Claim provenance, isolated rate limits, server-validated expiring proof of work for terminal provisioning, and browser CAPTCHA for docs."
      }
    ],
    [
      "stripe-sandbox-adoption",
      "reported_by",
      "mathew-varughese",
      "reported",
      [
        "r02",
        "r03",
        "s01"
      ]
    ],
    [
      "stripe-sandbox-adoption",
      "reported_by",
      "cara-mecozzi",
      "reported",
      [
        "r02",
        "r03",
        "s01"
      ]
    ],
    [
      "stripe-sandbox-adoption",
      "has_value",
      {
        "value": 50000,
        "unit": "sandboxes/day",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "bound": "More than",
        "scope": "Provider-reported at article time"
      }
    ],
    [
      "stripe-sandbox-adoption",
      "has_value",
      {
        "value": 100000,
        "unit": "businesses started",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "bound": "More than",
        "scope": "Provider-reported at article time"
      }
    ],
    [
      "stripe-sandbox-adoption",
      "has_value",
      {
        "value": 3000000,
        "unit": "USD weekly payment volume",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "bound": "More than",
        "scope": "Provider-reported at article time"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification and source link."
    ],
    "r16": [
      "metadata",
      "Classification and source link."
    ],
    "s02": [
      "navigation",
      "Section outline and topic navigation."
    ],
    "s03": [
      "navigation",
      "Section outline and topic navigation."
    ],
    "s04": [
      "navigation",
      "Section outline and topic navigation."
    ],
    "s05": [
      "navigation",
      "Section outline and topic navigation."
    ],
    "s06": [
      "navigation",
      "Section outline and topic navigation."
    ],
    "s07": [
      "navigation",
      "Section outline and topic navigation."
    ]
  },
  "raw_sha256": "3cd09b967ceae7f1c258fda148aef6d1d9f15ca8ca06962115dcbbb85d1b8368",
  "summary_sha256": "2df4c159b8a2f65e74e2abe8ae663dd8966e82ad070a4f7a8c4a7f7f5305bfd0"
}
-->
