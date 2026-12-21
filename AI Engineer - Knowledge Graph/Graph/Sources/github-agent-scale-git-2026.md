---
type: kg-source
kg_id: github-agent-scale-git-2026
document_key: "github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development"
raw_sha256: 7a443fb3f33bb033de95dbee0ff9dbf4adf8f5ea534e1ee482df1b031cf918ef
summary_sha256: 4d3526fe1426b49a48f3d55c3e41ecdc321598f762ac8ac866c4fe2926b76358
source_kind: article
tags: ["kg/source", "source/article", "topic/infrastructure", "topic/orchestration"]
source_url: "https://github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development/"
published: "2026-10-06"
---
# Building Git Infrastructure for Agent-Scale Development

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Raw note]] · [[AI Engineer - Structured/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Structured note]]

[Published source](https://github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development/)

- [The bridge to agent-scale Git infrastructure](https://github.blog/engineering/architecture-optimization/the-bridge-to-agent-scale-git-infrastructure/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/brian-celenza|Brian Celenza]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-scale-part-one|Building Git infrastructure for agent-scale development]] · description · published = 2026-10-06 · updated = 2026-10-26 · [[#Evidence r02|r02]] [[#Evidence r19|r19]] ^a-b4128b65cefe
- [[AI Engineer - Knowledge Graph/Graph/Entities/eleanor-white|Eleanor White]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-scale-part-two|The bridge to agent-scale Git infrastructure]] · description · published = 2026-10-21 · [[#Evidence r02|r02]] [[#Evidence r19|r19]] ^a-7008c21ee955
- [[AI Engineer - Knowledge Graph/Graph/Entities/victoria-dye|Victoria Dye]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-scale-part-two|The bridge to agent-scale Git infrastructure]] · description · [[#Evidence r02|r02]] [[#Evidence r19|r19]] ^a-67756a17acc1
- [[AI Engineer - Knowledge Graph/Graph/Entities/github|GitHub]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] · reported · [[#Evidence r03|r03]] [[#Evidence r20|r20]] [[#Evidence s01|s01]] ^a-4a43fab5024c
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-checkpoint-loop|Agent commit and checkpoint loop]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/git-push-latency|Git push latency]] · description · reason = Many small checkpoint pushes; even single-agent progress depends on push turnaround. · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-64568e697db3
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-fanout-pressure|Git read fan-out and maintenance pressure]] · description · drivers = CI clone fan-out, merge contention, write growth and compaction/garbage collection. · [[#Evidence r06|r06]] ^a-2f35d49f5f83
- [[AI Engineer - Knowledge Graph/Graph/Entities/spokes|GitHub Spokes]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-write-quorum|Repository-wide write quorum]] · description · replicas = 5 · protocol = Three-phase commit · tradeoff = Slowest participating replica delays writes; losing quorum stops them. · [[#Evidence r07|r07]] ^a-ada66cd790ac
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/storage-compute-decoupling|Storage-compute decoupling]] · proposal · design = Run maintenance off the live request path; coordinate reference updates rather than parallelizable object storage, validation and scanning. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence s01|s01]] ^a-86d6f3899591
- [[AI Engineer - Knowledge Graph/Graph/Entities/storage-compute-decoupling|Storage-compute decoupling]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · description · [[#Evidence r09|r09]] ^a-356385bcfc64
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/github-repository-migration-step|Move repository replicas]] · reported · [[#Evidence r11|r11]] [[#Evidence s01|s01]] ^a-b6d53b8b2396
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/github-per-ref-migration-step|Switch to per-reference coordination]] · reported · [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-266fa9cc4a5d
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-repository-migration-step|Move repository replicas]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/github-per-ref-migration-step|Switch to per-reference coordination]] · reported · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] · [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-8dbef3f21fad
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-repository-migration-step|Move repository replicas]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · uncertain · scope = Migration is described as moving repository replicas to Azure; object storage is authoritative in the new design. · [[#Evidence r09|r09]] [[#Evidence r11|r11]] ^a-f0e13af32a6f
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-per-ref-migration-step|Switch to per-reference coordination]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/per-reference-quorum|Per-reference write quorum]] · reported · constraint = Accepted updates must not be followed by a stale value for the same reference. · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-8a1dada99390
- [[AI Engineer - Knowledge Graph/Graph/Entities/per-reference-quorum|Per-reference write quorum]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-reference|Git reference]] · definition · scope = Serialize competing writes for the same ref. Disjoint branches proceed in parallel. · [[#Evidence r13|r13]] ^a-1d837f8160a0
- [[AI Engineer - Knowledge Graph/Graph/Entities/repository-write-quorum|Repository-wide write quorum]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/git-push-latency|Git push latency]] · description · condition = Approximately 25 ms per round trip to distant replica; several round trips under the repository lock. · [[#Evidence r12|r12]] ^a-525ba35913b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-quorum-benchmark|GitHub per-reference quorum test]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/per-reference-quorum|Per-reference write quorum]] · reported · baseline = Repository-wide locking · condition = Realistic internal traffic and writes targeting different references. · [[#Evidence r14|r14]] ^a-7766fb7ff960
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-new-storage-benchmark|GitHub new storage architecture test]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/storage-compute-decoupling|Storage-compute decoupling]] · reported · condition = Separate internal results for wider redesign. · [[#Evidence r10|r10]] [[#Evidence s01|s01]] ^a-97d611d2b283
- [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-write-replica|Git virtual write replica]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · description · durability = Acknowledge after object-store persistence; batch I/O for transactions on distinct references; does not serve reads. · [[#Evidence r16|r16]] ^a-4315b16b4d13
- [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-read-replica|Git virtual read replica]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/azure-blob-storage|Azure Blob Storage]] · description · condition = Cache warms from object storage and read nodes stay outside write quorum. · ratio = Typically 100–1,000 reads per write. · [[#Evidence r15|r15]] [[#Evidence r17|r17]] ^a-d0217e22f01a
- [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-read-replica|Git virtual read replica]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/git-inline-read-reconciliation|Inline read reconciliation]] · description · condition = Read needs fresher data than background reconciliation supplies. · [[#Evidence r18|r18]] ^a-cf79fc4eba8b
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/per-reference-quorum|Per-reference write quorum]] · description · limit = The write quorum remains the limit for further push throughput. · [[#Evidence r18|r18]] ^a-5c40d874f692
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-new-storage-benchmark|GitHub new storage architecture test]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-read-replica|Git virtual read replica]] · reported · outcome = Internal load-testing harness limit reached before read architecture limit. · [[#Evidence r17|r17]] ^a-6377a0428f94
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-rearchitecture|GitHub agent-scale Git rearchitecture]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-write-replica|Git virtual write replica]] · uncertain · evidence limit = Series describes staged transition; exact rollout coverage of virtual replicas is unspecified in these notes. · [[#Evidence r16|r16]] [[#Evidence r20|r20]] ^a-1c8b800e3816
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-traffic-report|GitHub Git traffic measurements]] **has value** 218.2 billion events/month · reported · condition = September 2025 · [[#Evidence r05|r05]] ^a-b0fe8d1ebd54
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-traffic-report|GitHub Git traffic measurements]] **has value** 473.3 billion events/month · reported · condition = August 2026 · [[#Evidence r05|r05]] ^a-4a7b6963fff8
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-traffic-report|GitHub Git traffic measurements]] **has value** 0.69 billion pushes/month · reported · condition = Earlier baseline in reported year-over-year comparison · [[#Evidence r05|r05]] ^a-529f03a2e460
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-traffic-report|GitHub Git traffic measurements]] **has value** 3.35 billion pushes/month · reported · condition = Later value in reported 4.9× comparison · [[#Evidence r05|r05]] ^a-5abc85e03b5e
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-traffic-report|GitHub Git traffic measurements]] **has value** 7.38 billion commits · reported · condition = September 2026; reported over 5× year over year · [[#Evidence r05|r05]] ^a-c8716ba472d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-traffic-report|GitHub Git traffic measurements]] **has value** 3.26 billion Actions runs · reported · condition = September 2026; reported 4× year over year · [[#Evidence r05|r05]] ^a-431aa4464005
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-git-traffic-report|GitHub Git traffic measurements]] **has value** 1 billion requests · reported · condition = Single busiest repository in August 2026; approximate · [[#Evidence r05|r05]] ^a-8989b3e24efa
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-azure-bridge|GitHub Azure bridge migration]] **has value** 99.99999 % repositories · reported · condition = Two of five replicas in Azure at publication; Azure serving approximately half of Git traffic · [[#Evidence r11|r11]] ^a-2b3929fe693c
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-quorum-benchmark|GitHub per-reference quorum test]] **has value** 3 × write throughput · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/git-write-throughput|Git write throughput]] · upper bound = 4 · baseline = Repository-wide locking; lower latency for disjoint references · [[#Evidence r03|r03]] [[#Evidence r14|r14]] [[#Evidence r20|r20]] ^a-3ae7b0565c88
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-new-storage-benchmark|GitHub new storage architecture test]] **has value** 35 × write throughput · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/git-write-throughput|Git write throughput]] · bound = Up to · condition = Internal broader architecture benchmark · [[#Evidence r10|r10]] [[#Evidence r20|r20]] [[#Evidence s01|s01]] ^a-4afeb7006234
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-quorum-benchmark|GitHub per-reference quorum test]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/git-write-throughput|Git write throughput]] · reported · [[#Evidence r03|r03]] [[#Evidence r14|r14]] ^a-432e801e0e44
- [[AI Engineer - Knowledge Graph/Graph/Entities/github-new-storage-benchmark|GitHub new storage architecture test]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/git-write-throughput|Git write throughput]] · reported · [[#Evidence r10|r10]] [[#Evidence r20|r20]] ^a-6dce1b9006dd

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Article category.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-b4128b65cefe|a-b4128b65cefe]] [[#^a-7008c21ee955|a-7008c21ee955]] [[#^a-67756a17acc1|a-67756a17acc1]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-4a43fab5024c|a-4a43fab5024c]] [[#^a-3ae7b0565c88|a-3ae7b0565c88]] [[#^a-432e801e0e44|a-432e801e0e44]]
- r04 · Raw 11–11 · 1. The Scale Problem Agentic Development Creates · [[#Evidence r04|evidence]] for [[#^a-64568e697db3|a-64568e697db3]]
- r05 · Raw 13–13 · 1. The Scale Problem Agentic Development Creates · [[#Evidence r05|evidence]] for [[#^a-b0fe8d1ebd54|a-b0fe8d1ebd54]] [[#^a-4a7b6963fff8|a-4a7b6963fff8]] [[#^a-529f03a2e460|a-529f03a2e460]] [[#^a-5abc85e03b5e|a-5abc85e03b5e]] [[#^a-c8716ba472d3|a-c8716ba472d3]] [[#^a-431aa4464005|a-431aa4464005]] [[#^a-8989b3e24efa|a-8989b3e24efa]]
- r06 · Raw 15–15 · 1. The Scale Problem Agentic Development Creates · [[#Evidence r06|evidence]] for [[#^a-64568e697db3|a-64568e697db3]] [[#^a-2f35d49f5f83|a-2f35d49f5f83]]
- r07 · Raw 20–20 · 2. Why the Old Architecture Hits a Ceiling · [[#Evidence r07|evidence]] for [[#^a-ada66cd790ac|a-ada66cd790ac]]
- r08 · Raw 25–25 · 3. Two Guiding Design Principles for the New Architecture · [[#Evidence r08|evidence]] for [[#^a-86d6f3899591|a-86d6f3899591]]
- r09 · Raw 27–27 · 3. Two Guiding Design Principles for the New Architecture · [[#Evidence r09|evidence]] for [[#^a-86d6f3899591|a-86d6f3899591]] [[#^a-356385bcfc64|a-356385bcfc64]] [[#^a-f0e13af32a6f|a-f0e13af32a6f]]
- r10 · Raw 29–29 · 3. Two Guiding Design Principles for the New Architecture · [[#Evidence r10|evidence]] for [[#^a-97d611d2b283|a-97d611d2b283]] [[#^a-4afeb7006234|a-4afeb7006234]] [[#^a-6dce1b9006dd|a-6dce1b9006dd]]
- r11 · Raw 34–34 · 4. The Bridge Step Already Shipped: Per-Reference Quorums · [[#Evidence r11|evidence]] for [[#^a-b6d53b8b2396|a-b6d53b8b2396]] [[#^a-266fa9cc4a5d|a-266fa9cc4a5d]] [[#^a-8dbef3f21fad|a-8dbef3f21fad]] [[#^a-f0e13af32a6f|a-f0e13af32a6f]] [[#^a-2b3929fe693c|a-2b3929fe693c]]
- r12 · Raw 36–36 · 4. The Bridge Step Already Shipped: Per-Reference Quorums · [[#Evidence r12|evidence]] for [[#^a-8dbef3f21fad|a-8dbef3f21fad]] [[#^a-8a1dada99390|a-8a1dada99390]] [[#^a-525ba35913b9|a-525ba35913b9]]
- r13 · Raw 38–38 · 4. The Bridge Step Already Shipped: Per-Reference Quorums · [[#Evidence r13|evidence]] for [[#^a-266fa9cc4a5d|a-266fa9cc4a5d]] [[#^a-8dbef3f21fad|a-8dbef3f21fad]] [[#^a-8a1dada99390|a-8a1dada99390]] [[#^a-1d837f8160a0|a-1d837f8160a0]]
- r14 · Raw 40–40 · 4. The Bridge Step Already Shipped: Per-Reference Quorums · [[#Evidence r14|evidence]] for [[#^a-7766fb7ff960|a-7766fb7ff960]] [[#^a-3ae7b0565c88|a-3ae7b0565c88]] [[#^a-432e801e0e44|a-432e801e0e44]]
- r15 · Raw 45–45 · 5. Scaling Reads Independently via a "Virtual Replica" · [[#Evidence r15|evidence]] for [[#^a-d0217e22f01a|a-d0217e22f01a]]
- r16 · Raw 47–47 · 5. Scaling Reads Independently via a "Virtual Replica" · [[#Evidence r16|evidence]] for [[#^a-4315b16b4d13|a-4315b16b4d13]] [[#^a-1c8b800e3816|a-1c8b800e3816]]
- r17 · Raw 49–49 · 5. Scaling Reads Independently via a "Virtual Replica" · [[#Evidence r17|evidence]] for [[#^a-d0217e22f01a|a-d0217e22f01a]] [[#^a-6377a0428f94|a-6377a0428f94]]
- r18 · Raw 51–51 · 5. Scaling Reads Independently via a "Virtual Replica" · [[#Evidence r18|evidence]] for [[#^a-cf79fc4eba8b|a-cf79fc4eba8b]] [[#^a-5c40d874f692|a-5c40d874f692]]
- r19 · Raw 54–54 · 5. Scaling Reads Independently via a "Virtual Replica" · [[#Evidence r19|evidence]] for [[#^a-b4128b65cefe|a-b4128b65cefe]] [[#^a-7008c21ee955|a-7008c21ee955]] [[#^a-67756a17acc1|a-67756a17acc1]]
- r20 · Raw 56–56 · 5. Scaling Reads Independently via a "Virtual Replica" · [[#Evidence r20|evidence]] for [[#^a-4a43fab5024c|a-4a43fab5024c]] [[#^a-1c8b800e3816|a-1c8b800e3816]] [[#^a-3ae7b0565c88|a-3ae7b0565c88]] [[#^a-4afeb7006234|a-4afeb7006234]] [[#^a-6dce1b9006dd|a-6dce1b9006dd]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-4a43fab5024c|a-4a43fab5024c]] [[#^a-86d6f3899591|a-86d6f3899591]] [[#^a-b6d53b8b2396|a-b6d53b8b2396]] [[#^a-97d611d2b283|a-97d611d2b283]] [[#^a-4afeb7006234|a-4afeb7006234]]
- s02 · Structured 18–18 · Topics covered · navigation · Article sections and existing topic reference.
- s03 · Structured 19–19 · Topics covered · navigation · Article sections and existing topic reference.
- s04 · Structured 20–20 · Topics covered · navigation · Article sections and existing topic reference.
- s05 · Structured 21–21 · Topics covered · navigation · Article sections and existing topic reference.
- s06 · Structured 22–22 · Topics covered · navigation · Article sections and existing topic reference.
- s07 · Structured 26–26 · Knowledge graph · navigation · Article sections and existing topic reference.

### Evidence r02

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of GitHub's two-part series on rebuilding its Git infrastructure for the agentic era: **Building Git infrastructure for agent-scale development** (`[https://github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development/](https://github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development/)`), written by **Brian Celenza**, published **2026-10-06** (updated 2026-10-26), and **The bridge to agent-scale Git infrastructure** (`[https://github.blog/engineering/architecture-optimization/the-bridge-to-agent-scale-git-infrastructure/](https://github.blog/engineering/architecture-optimization/the-bridge-to-agent-scale-git-infrastructure/)`), written by **Eleanor White** and **Victoria Dye**, published **2026-10-21** — both on the GitHub Engineering blog, focusing on distributed-systems architecture for Git at the scale coding-agent fleets demand.

### Evidence r03

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · High-Level Overview · lines 7–7

> GitHub is rebuilding its core Git storage architecture—while the service keeps running—to handle the write/read volume generated by thousands of concurrent agents and developers pushing to the same repositories. Part 1 lays out the scaling problem and two guiding design principles (minimize coordination, decouple storage from compute); Part 2 covers the concrete bridge step already shipped: migrating nearly all repositories to Azure and moving from repository-wide write quorums to **per-reference quorums**, which unlocked 3–4x higher write throughput in internal testing and up to 35x in later benchmarks.

### Evidence r04

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 1. The Scale Problem Agentic Development Creates · lines 11–11

> - **Agent commit/checkpoint loops are latency-bound in a new way:** An agent in a tight loop commits or checkpoints after nearly every action, so its speed is bounded by how fast a single push completes—latency a human would never notice becomes the limiting factor for an agent (*"What comes next"* intro / problem framing*).

### Evidence r05

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 1. The Scale Problem Agentic Development Creates · lines 13–13

> - **Concrete growth numbers:** Total Git activity on GitHub more than doubled between September 2025 and August 2026 (218.2B → 473.3B events/month); pushes grew 4.9x year over year (0.69B → 3.35B/month); September alone saw 7.38 billion commits, over 5x the prior year; GitHub Actions ran 3.26 billion times in September, 4x year over year; the single busiest repository saw roughly a billion requests in August 2026 (*"Where today's architecture meets new demands"*).

### Evidence r06

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 1. The Scale Problem Agentic Development Creates · lines 15–15

> - **Five concrete architectural pressure points:** per-agent commit turnaround, exponentially growing write throughput demand, merge contention on a single reference (trunk-based dev, merge queues), each push fanning out into thousands of reads (CI/code-scanning cloning the same branch tip repeatedly), and continuous compaction/garbage-collection cost scaling with write volume (*"Where today's architecture meets new demands"*).

### Evidence r07

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 2. Why the Old Architecture Hits a Ceiling · lines 20–20

> - **Durability and scale were coupled, and that's the ceiling:** GitHub's existing system (**Spokes**) keeps a full repository copy on local disks across five fileservers by default; a three-phase commit protocol uses a quorum so CI, web, and API clients see a consistent state. The problem: every replica participates in every write, so a push is only as fast as the slowest replica—meaning adding read replicas to absorb load makes writes slower, not faster. At the highest activity levels this becomes a hard ceiling: losing quorum stops writes entirely (*"Where today's architecture meets new demands"*).

### Evidence r08

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 3. Two Guiding Design Principles for the New Architecture · lines 25–25

> - **Minimize coordination:** Only the reference update itself truly needs agreement across replicas—storing objects, validating connectivity, and secret scanning can happen in parallel. Maintenance (compaction, garbage collection) is moved off the live request-serving path entirely, onto separate workers operating directly against durable storage (*"The approach"*).

### Evidence r09

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 3. Two Guiding Design Principles for the New Architecture · lines 27–27

> - **Decouple storage from compute:** The authoritative copy of a repository lives in **Azure Blob Storage**; lightweight compute workers cache data to serve reads without needing to hold a full durable copy. This lets reads scale independently of writes, lets a failed compute worker recover like a cache miss (not a full repository rebuild), and lets capacity scale elastically with traffic bursts (a release, a new agent fleet coming online) rather than being provisioned for peak load in advance (*"The approach"*).

### Evidence r10

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 3. Two Guiding Design Principles for the New Architecture · lines 29–29

> - **Initial benchmark result:** In internal benchmarks, the new architecture delivered up to **35x higher write throughput**, with read capacity scaling independently to meet demand (*"What comes next"*).

### Evidence r11

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 4. The Bridge Step Already Shipped: Per-Reference Quorums · lines 34–34

> - **Migrating to Azure under time pressure:** Growing traffic plus hard power-capacity and supply-chain constraints on GitHub's own data centers forced a sequenced migration—move the data first (since Git is a Tier 0 service everything else depends on), then evolve the architecture once it landed. The first repository copy reached Azure's Central US region in August 2025; by the time of this writing, 99.99999% of repositories have two of five replicas in Azure, serving about half of all Git traffic (*"How we got here"*).

### Evidence r12

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 4. The Bridge Step Already Shipped: Per-Reference Quorums · lines 36–36

> - **Why the last 0.00001% of repositories were stuck:** Once a replica lived ~1,000 miles away in Azure, each network round trip took ~25ms, and a write requires multiple round trips while holding a repository-wide lock. For repositories already near their write throughput ceiling, this extra latency on every serialized write would make them fall further behind with every push (*"No repository left behind"*).

### Evidence r13

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 4. The Bridge Step Already Shipped: Per-Reference Quorums · lines 38–38

> - **The fix — scope the quorum to individual references, not the whole repository:** Git's consistency guarantee only requires that, once a reference update is accepted, no client later sees an older value for *that reference*. Most writes (e.g., agents and developers each pushing to their own branches) touch different references and don't actually depend on each other. Narrowing the quorum's scope from "the repository" to "the reference" means only writes contending on the *same* reference need to wait on each other—removing the single unordered-queue bottleneck that previously serialized every write in a repository (*"No repository left behind"*).

### Evidence r14

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 4. The Bridge Step Already Shipped: Per-Reference Quorums · lines 40–40

> - **Measured result:** In internal testing with realistic traffic, writes to different references saw **3–4x higher throughput at lower latency** under per-reference serialization versus repository-wide locking (*"No repository left behind"*).

### Evidence r15

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 5. Scaling Reads Independently via a "Virtual Replica" · lines 45–45

> - **Most repositories are heavily read-skewed:** Typically 100–1,000 reads per write, but reads and writes currently hit the same replicas and compete for the same resources (*"Scaling reads on their own"*).

### Evidence r16

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 5. Scaling Reads Independently via a "Virtual Replica" · lines 47–47

> - **The virtual write replica as the bridge to object storage:** A new, fully ephemeral compute node joins the quorum as a special member — it streams incoming writes into Azure Blob Storage and serves no reads itself, so a write isn't acknowledged until it's durable in object storage. It also coalesces transactions on disjoint references into a single set of network I/Os, so a busy repository pays for one round trip across many concurrent writes rather than one per write (*"Scaling reads on their own"*).

### Evidence r17

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 5. Scaling Reads Independently via a "Virtual Replica" · lines 49–49

> - **Virtual read replicas scale elastically on demand:** Once the virtual write replica exists, any number of virtual read replicas can be spun up, warming their cache from Azure Blob Storage and serving reads without joining the write quorum at all—reconciling their local state against object storage in the background. In internal load testing, this configuration pushed past the limits of GitHub's own distributed load-testing harness, rather than hitting an architectural ceiling first (*"Scaling reads on their own"*).

### Evidence r18

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 5. Scaling Reads Independently via a "Virtual Replica" · lines 51–51

> - **What's still unsolved as of this post:** Background reconciliation suits some read workloads but not all (some reads need to move reconciliation in-line, fetching only what changed since the replica last caught up); and the write quorum, even scoped per-reference, remains the bounding factor on pushing write throughput further (*"Scaling reads on their own"*).

### Evidence r19

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 5. Scaling Reads Independently via a "Virtual Replica" · lines 54–54

> [Part 1: Building Git infrastructure for agent-scale development](https://github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development/) · [Part 2: The bridge to agent-scale Git infrastructure](https://github.blog/engineering/architecture-optimization/the-bridge-to-agent-scale-git-infrastructure/)

### Evidence r20

[[AI Engineer - Raw/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · 5. Scaling Reads Independently via a "Virtual Replica" · lines 56–56

> This two-part series directly covers GitHub's live rebuild of its Git storage architecture for agent-scale write/read volume: the five concrete scaling pressures agentic development creates, the minimize-coordination/decouple-storage-from-compute design principles, and the per-reference quorum plus virtual-replica mechanisms already shipped to unlock 3–4x (and later up to 35x) higher write throughput without sacrificing existing governance and reliability guarantees.

### Evidence s01

[[AI Engineer - Structured/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Source note]] · Overview · lines 14–14

> GitHub is rebuilding its core Git storage architecture—while the service keeps running—to handle the write/read volume generated by thousands of concurrent agents and developers pushing to the same repositories. Part 1 lays out the scaling problem and two guiding design principles (minimize coordination, decouple storage from compute); Part 2 covers the concrete bridge step already shipped: migrating nearly all repositories to Azure and moving from repository-wide write quorums to **per-reference quorums**, which unlocked 3–4x higher write throughput in internal testing and up to 35x in later benchmarks.

<!-- kg-data
{
  "id": "github-agent-scale-git-2026",
  "raw": "Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub.md",
  "title": "Building Git Infrastructure for Agent-Scale Development",
  "source_kind": "article",
  "url": "https://github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development/",
  "published": "2026-10-06",
  "entities": {
    "github": [
      "GitHub",
      "organization",
      "Publisher and operator of the Git service described in the two-part series."
    ],
    "github-git-rearchitecture": [
      "GitHub agent-scale Git rearchitecture",
      "process",
      "Live migration and redesign of GitHub repository storage and serving for high concurrency."
    ],
    "github-git-scale-part-one": [
      "Building Git infrastructure for agent-scale development",
      "artifact",
      "October 6 GitHub article by Brian Celenza, updated October 26, on scaling and architecture."
    ],
    "github-git-scale-part-two": [
      "The bridge to agent-scale Git infrastructure",
      "artifact",
      "October 21 GitHub article by Eleanor White and Victoria Dye on migration and per-reference locking."
    ],
    "brian-celenza": [
      "Brian Celenza",
      "person",
      "Author of the first GitHub infrastructure article."
    ],
    "eleanor-white": [
      "Eleanor White",
      "person",
      "Co-author of the second GitHub Git infrastructure article."
    ],
    "victoria-dye": [
      "Victoria Dye",
      "person",
      "Co-author of the second GitHub Git infrastructure article."
    ],
    "agent-checkpoint-loop": [
      "Agent commit and checkpoint loop",
      "process",
      "Agent records intermediate code state in Git while iterating."
    ],
    "git-reference": [
      "Git reference",
      "artifact",
      "Named pointer such as a branch containing an object identifier."
    ],
    "git-push-latency": [
      "Git push latency",
      "metric",
      "Delay to complete a Git push and its durability or acknowledgment checks."
    ],
    "git-write-throughput": [
      "Git write throughput",
      "metric",
      "Git writes completed per unit time under a stated workload."
    ],
    "git-fanout-pressure": [
      "Git read fan-out and maintenance pressure",
      "problem",
      "Pushes trigger many reads for CI, scanning and dependent consumers while background maintenance grows with write volume."
    ],
    "spokes": [
      "GitHub Spokes",
      "system",
      "Previous design storing full local repository copies across file servers."
    ],
    "repository-write-quorum": [
      "Repository-wide write quorum",
      "rule",
      "Coordinate writes across replicas under a repository-level lock."
    ],
    "per-reference-quorum": [
      "Per-reference write quorum",
      "rule",
      "Limit coordination and ordering to writes contending for the same reference."
    ],
    "storage-compute-decoupling": [
      "Storage-compute decoupling",
      "method",
      "Keep the authoritative durable state in storage while independently scaling compute serving."
    ],
    "azure-blob-storage": [
      "Azure Blob Storage",
      "technology",
      "Object storage serving as authoritative durable repository storage in the proposed design."
    ],
    "virtual-write-replica": [
      "Git virtual write replica",
      "implementation",
      "Ephemeral coordinating member streaming writes to Azure Blob Storage before acknowledgment."
    ],
    "virtual-read-replica": [
      "Git virtual read replica",
      "implementation",
      "Elastic cache-backed read worker excluded from the write quorum."
    ],
    "git-inline-read-reconciliation": [
      "Inline read reconciliation",
      "activity",
      "Fetch new repository changes during a read when background reconciliation is insufficient."
    ],
    "github-azure-bridge": [
      "GitHub Azure bridge migration",
      "process",
      "Move replicas first and subsequently evolve the write coordination topology."
    ],
    "github-repository-migration-step": [
      "Move repository replicas",
      "step",
      "Move some repository replicas to Azure before migrating write coordination."
    ],
    "github-per-ref-migration-step": [
      "Switch to per-reference coordination",
      "step",
      "Scope quorums and serialization to independent references to permit remaining migrations."
    ],
    "github-git-traffic-report": [
      "GitHub Git traffic measurements",
      "result",
      "GitHub's published historical event, commit, push and Action volume measurements."
    ],
    "github-quorum-benchmark": [
      "GitHub per-reference quorum test",
      "experiment",
      "Internal throughput comparison of disjoint-reference writes against repository-wide locking."
    ],
    "github-new-storage-benchmark": [
      "GitHub new storage architecture test",
      "experiment",
      "Separate internal benchmarking of the broader storage and serving redesign."
    ]
  },
  "claims": [
    [
      "brian-celenza",
      "author_of",
      "github-git-scale-part-one",
      "description",
      [
        "r02",
        "r19"
      ],
      {
        "published": "2026-10-06",
        "updated": "2026-10-26"
      }
    ],
    [
      "eleanor-white",
      "author_of",
      "github-git-scale-part-two",
      "description",
      [
        "r02",
        "r19"
      ],
      {
        "published": "2026-10-21"
      }
    ],
    [
      "victoria-dye",
      "author_of",
      "github-git-scale-part-two",
      "description",
      [
        "r02",
        "r19"
      ]
    ],
    [
      "github",
      "performs",
      "github-git-rearchitecture",
      "reported",
      [
        "r03",
        "r20",
        "s01"
      ]
    ],
    [
      "agent-checkpoint-loop",
      "has_constraint",
      "git-push-latency",
      "description",
      [
        "r04",
        "r06"
      ],
      {
        "reason": "Many small checkpoint pushes; even single-agent progress depends on push turnaround."
      }
    ],
    [
      "github-git-rearchitecture",
      "addresses",
      "git-fanout-pressure",
      "description",
      [
        "r06"
      ],
      {
        "drivers": "CI clone fan-out, merge contention, write growth and compaction/garbage collection."
      }
    ],
    [
      "spokes",
      "uses",
      "repository-write-quorum",
      "description",
      [
        "r07"
      ],
      {
        "replicas": 5,
        "protocol": "Three-phase commit",
        "tradeoff": "Slowest participating replica delays writes; losing quorum stops them."
      }
    ],
    [
      "github-git-rearchitecture",
      "applies",
      "storage-compute-decoupling",
      "proposal",
      [
        "r08",
        "r09",
        "s01"
      ],
      {
        "design": "Run maintenance off the live request path; coordinate reference updates rather than parallelizable object storage, validation and scanning."
      }
    ],
    [
      "storage-compute-decoupling",
      "uses",
      "azure-blob-storage",
      "description",
      [
        "r09"
      ]
    ],
    [
      "github-azure-bridge",
      "has_step",
      "github-repository-migration-step",
      "reported",
      [
        "r11",
        "s01"
      ]
    ],
    [
      "github-azure-bridge",
      "has_step",
      "github-per-ref-migration-step",
      "reported",
      [
        "r11",
        "r13"
      ]
    ],
    [
      "github-repository-migration-step",
      "precedes",
      "github-per-ref-migration-step",
      "reported",
      [
        "r11",
        "r12",
        "r13"
      ],
      {
        "workflow": "github-azure-bridge"
      }
    ],
    [
      "github-repository-migration-step",
      "uses",
      "azure-blob-storage",
      "uncertain",
      [
        "r09",
        "r11"
      ],
      {
        "scope": "Migration is described as moving repository replicas to Azure; object storage is authoritative in the new design."
      }
    ],
    [
      "github-per-ref-migration-step",
      "enforces",
      "per-reference-quorum",
      "reported",
      [
        "r12",
        "r13"
      ],
      {
        "constraint": "Accepted updates must not be followed by a stale value for the same reference."
      }
    ],
    [
      "per-reference-quorum",
      "uses",
      "git-reference",
      "definition",
      [
        "r13"
      ],
      {
        "scope": "Serialize competing writes for the same ref. Disjoint branches proceed in parallel."
      }
    ],
    [
      "repository-write-quorum",
      "contributes_to",
      "git-push-latency",
      "description",
      [
        "r12"
      ],
      {
        "condition": "Approximately 25 ms per round trip to distant replica; several round trips under the repository lock."
      }
    ],
    [
      "github-quorum-benchmark",
      "evaluates",
      "per-reference-quorum",
      "reported",
      [
        "r14"
      ],
      {
        "baseline": "Repository-wide locking",
        "condition": "Realistic internal traffic and writes targeting different references."
      }
    ],
    [
      "github-new-storage-benchmark",
      "evaluates",
      "storage-compute-decoupling",
      "reported",
      [
        "r10",
        "s01"
      ],
      {
        "condition": "Separate internal results for wider redesign."
      }
    ],
    [
      "virtual-write-replica",
      "uses",
      "azure-blob-storage",
      "description",
      [
        "r16"
      ],
      {
        "durability": "Acknowledge after object-store persistence; batch I/O for transactions on distinct references; does not serve reads."
      }
    ],
    [
      "virtual-read-replica",
      "uses",
      "azure-blob-storage",
      "description",
      [
        "r15",
        "r17"
      ],
      {
        "condition": "Cache warms from object storage and read nodes stay outside write quorum.",
        "ratio": "Typically 100–1,000 reads per write."
      }
    ],
    [
      "virtual-read-replica",
      "requires",
      "git-inline-read-reconciliation",
      "description",
      [
        "r18"
      ],
      {
        "condition": "Read needs fresher data than background reconciliation supplies."
      }
    ],
    [
      "github-git-rearchitecture",
      "has_constraint",
      "per-reference-quorum",
      "description",
      [
        "r18"
      ],
      {
        "limit": "The write quorum remains the limit for further push throughput."
      }
    ],
    [
      "github-new-storage-benchmark",
      "evaluates",
      "virtual-read-replica",
      "reported",
      [
        "r17"
      ],
      {
        "outcome": "Internal load-testing harness limit reached before read architecture limit."
      }
    ],
    [
      "github-git-rearchitecture",
      "uses",
      "virtual-write-replica",
      "uncertain",
      [
        "r16",
        "r20"
      ],
      {
        "evidence_limit": "Series describes staged transition; exact rollout coverage of virtual replicas is unspecified in these notes."
      }
    ],
    [
      "github-git-traffic-report",
      "has_value",
      {
        "value": 218.2,
        "unit": "billion events/month",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "condition": "September 2025"
      }
    ],
    [
      "github-git-traffic-report",
      "has_value",
      {
        "value": 473.3,
        "unit": "billion events/month",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "condition": "August 2026"
      }
    ],
    [
      "github-git-traffic-report",
      "has_value",
      {
        "value": 0.69,
        "unit": "billion pushes/month",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "condition": "Earlier baseline in reported year-over-year comparison"
      }
    ],
    [
      "github-git-traffic-report",
      "has_value",
      {
        "value": 3.35,
        "unit": "billion pushes/month",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "condition": "Later value in reported 4.9× comparison"
      }
    ],
    [
      "github-git-traffic-report",
      "has_value",
      {
        "value": 7.38,
        "unit": "billion commits",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "condition": "September 2026; reported over 5× year over year"
      }
    ],
    [
      "github-git-traffic-report",
      "has_value",
      {
        "value": 3.26,
        "unit": "billion Actions runs",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "condition": "September 2026; reported 4× year over year"
      }
    ],
    [
      "github-git-traffic-report",
      "has_value",
      {
        "value": 1,
        "unit": "billion requests",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "condition": "Single busiest repository in August 2026; approximate"
      }
    ],
    [
      "github-azure-bridge",
      "has_value",
      {
        "value": 99.99999,
        "unit": "% repositories",
        "datatype": "decimal"
      },
      "reported",
      [
        "r11"
      ],
      {
        "condition": "Two of five replicas in Azure at publication; Azure serving approximately half of Git traffic"
      }
    ],
    [
      "github-quorum-benchmark",
      "has_value",
      {
        "value": 3,
        "unit": "× write throughput",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "r14",
        "r20"
      ],
      {
        "metric": "git-write-throughput",
        "upper_bound": 4,
        "baseline": "Repository-wide locking; lower latency for disjoint references"
      }
    ],
    [
      "github-new-storage-benchmark",
      "has_value",
      {
        "value": 35,
        "unit": "× write throughput",
        "datatype": "integer"
      },
      "reported",
      [
        "r10",
        "r20",
        "s01"
      ],
      {
        "metric": "git-write-throughput",
        "bound": "Up to",
        "condition": "Internal broader architecture benchmark"
      }
    ],
    [
      "github-quorum-benchmark",
      "has_metric",
      "git-write-throughput",
      "reported",
      [
        "r03",
        "r14"
      ]
    ],
    [
      "github-new-storage-benchmark",
      "has_metric",
      "git-write-throughput",
      "reported",
      [
        "r10",
        "r20"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Article category."
    ],
    "s02": [
      "navigation",
      "Article sections and existing topic reference."
    ],
    "s03": [
      "navigation",
      "Article sections and existing topic reference."
    ],
    "s04": [
      "navigation",
      "Article sections and existing topic reference."
    ],
    "s05": [
      "navigation",
      "Article sections and existing topic reference."
    ],
    "s06": [
      "navigation",
      "Article sections and existing topic reference."
    ],
    "s07": [
      "navigation",
      "Article sections and existing topic reference."
    ]
  },
  "related_sources": [
    {
      "title": "The bridge to agent-scale Git infrastructure",
      "url": "https://github.blog/engineering/architecture-optimization/the-bridge-to-agent-scale-git-infrastructure/"
    }
  ],
  "raw_sha256": "7a443fb3f33bb033de95dbee0ff9dbf4adf8f5ea534e1ee482df1b031cf918ef",
  "summary_sha256": "4d3526fe1426b49a48f3d55c3e41ecdc321598f762ac8ac866c4fe2926b76358"
}
-->
