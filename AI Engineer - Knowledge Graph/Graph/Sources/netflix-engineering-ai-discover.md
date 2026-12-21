---
type: kg-source
kg_id: netflix-engineering-ai-discover
document_key: "netflixtechblog.com/engineering-ai-discover-e244944cdc38"
raw_sha256: f918b3718b3aa74313a2b6c01687fa464e145f99d00de06997188c2c349b3cae
summary_sha256: 8c1d2834bd2cbaad88c5f50837efdc3fe92c861b2467e7317320773c8ced6e5a
source_kind: article
tags: ["kg/source", "source/article", "topic/search-recommendations", "topic/orchestration", "topic/agent-safety"]
source_url: "https://netflixtechblog.com/engineering-ai-discover-e244944cdc38"
published: "2026-11-17"
---
# Engineering AI Discover

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Raw note]] · [[AI Engineer - Structured/Engineering AI Discover — Netflix Technology Blog|Structured note]]

[Published source](https://netflixtechblog.com/engineering-ai-discover-e244944cdc38)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix|Netflix]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-b0bddb8918b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover|Netflix AI Discover]] · reported · [[#Evidence r03|r03]] [[#Evidence r20|r20]] [[#Evidence s01|s01]] ^a-063d10caa129
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover|Netflix AI Discover]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] · description · product = Theme-based discovery for governed, catalog-backed TV results. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r20|r20]] [[#Evidence s01|s01]] ^a-459b17d614f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-controller|AI Discover controller]] · definition · [[#Evidence r06|r06]] [[#Evidence r20|r20]] ^a-0849447e90ac
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-executor|AI Discover executor]] · definition · [[#Evidence r08|r08]] [[#Evidence r20|r20]] ^a-53532aad546f
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/plan-and-execute-agent-pattern|Plan-and-execute agent pattern]] · description · [[#Evidence r03|r03]] [[#Evidence r11|r11]] [[#Evidence r20|r20]] [[#Evidence s01|s01]] ^a-7edff44a230a
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] ^a-2a768e4ca4f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-plan|AI Discover capability plan]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-contract|AI Discover capability contract]] · definition · [[#Evidence r07|r07]] ^a-11b7d190ffed
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-plan|AI Discover capability plan]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-invariants|AI Discover plan invariants]] · definition · [[#Evidence r07|r07]] ^a-d77f857301e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-controller|AI Discover controller]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-invariants|AI Discover plan invariants]] · description · [[#Evidence r07|r07]] [[#Evidence r11|r11]] ^a-f6fb917551db
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-controller|AI Discover controller]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-plan|AI Discover capability plan]] · description · [[#Evidence r06|r06]] ^a-9747db9e411f
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-executor|AI Discover executor]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-plan|AI Discover capability plan]] · description · [[#Evidence r08|r08]] ^a-cd2364113045
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-executor|AI Discover executor]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-contract|AI Discover capability contract]] · description · execution = Typed transfers, deadlines, fallbacks, and parallel independent steps. · [[#Evidence r08|r08]] ^a-64750e24c704
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-contract|AI Discover capability contract]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/generative-recommendation|Generative recommendation]] · description · scope = Wrappers call proven search and ranking. Narrow LLM tasks generate themes, titles or explanations. · design tradeoff = Capability granularity balances composition against planner errors. · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-43ad4f6a1434
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover|Netflix AI Discover]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-ui-surface|AI Discover remote-only interaction]] · description · scope = Themes, selection and feedback. Generated labels and explanations were safety-evaluated before launch. · [[#Evidence r09|r09]] [[#Evidence r16|r16]] ^a-5b251aa706fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · scope = Common interface, interchangeable capability versions, server-side configuration, automatic checks and LLM judges before switching. · [[#Evidence r12|r12]] ^a-b137627d9359
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-async-delivery|Asynchronous AI Discover generation]] · description · [[#Evidence r13|r13]] ^a-a3321d6e39dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-controller|AI Discover controller]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-member-data-and-safety-rules|AI Discover member data and content rules]] · description · mechanism = Limited planner input and typed substitution after validation. Code applies maturity, opt-out and step-level access rules. · [[#Evidence r05|r05]] [[#Evidence r14|r14]] ^a-e82a1ea9cdaa
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-controller|AI Discover controller]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-record|AI Discover request evidence]] · description · [[#Evidence r08|r08]] [[#Evidence r14|r14]] ^a-3607f80d4579
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-executor|AI Discover executor]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-record|AI Discover request evidence]] · description · [[#Evidence r08|r08]] [[#Evidence r14|r14]] ^a-f6c725a276eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-replay|AI Discover offline request replay]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-record|AI Discover request evidence]] · description · [[#Evidence r14|r14]] [[#Evidence r18|r18]] ^a-2b56d574cc8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-replay|AI Discover offline request replay]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] · description · other checks = ['automated evaluators', 'human assessment'] · [[#Evidence r12|r12]] [[#Evidence r18|r18]] ^a-d0d9d3857131
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-memberllm|MemberLLM]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-member-taste-summary|Netflix member taste summary]] · description · timing = Before the request path, based on viewing. · [[#Evidence r06|r06]] [[#Evidence r15|r15]] ^a-7fff551f6991
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-memory-hub|Netflix Memory Hub]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-member-taste-summary|Netflix member taste summary]] · description · [[#Evidence r06|r06]] [[#Evidence r15|r15]] ^a-51066c660056
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-memory-hub|Netflix Memory Hub]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-explicit-member-feedback|Netflix explicit member feedback]] · description · timing = Feedback also applies immediately. · [[#Evidence r15|r15]] ^a-3d9b65fe1747
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-memory-hub|Netflix Memory Hub]] · description · scope = Retrieve only what the plan declares. · [[#Evidence r06|r06]] [[#Evidence r15|r15]] ^a-02f745088580
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-member-taste-summary|Netflix member taste summary]] · description · scope = Provided to theme or explanation steps when applicable. · [[#Evidence r15|r15]] ^a-91f94dd54e48
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-ui-surface|AI Discover remote-only interaction]] · uncertain · open questions = How often members prefer to steer, useful theme types, session-level evaluation, and cost, latency and errors at higher traffic. · [[#Evidence r17|r17]] ^a-4b76e56d46ef
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-replay|AI Discover offline request replay]] · proposal · future = Generate candidate improvements, replay safely, and retain only validated gains. Current process includes manually selected changes. · [[#Evidence r18|r18]] ^a-740917ae81ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/varun-khaitan|Varun Khaitan]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-df93da626ce1
- [[AI Engineer - Knowledge Graph/Graph/Entities/peng-ren|Peng Ren]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-1868ccef9d27
- [[AI Engineer - Knowledge Graph/Graph/Entities/gary-tang|Gary Tang]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-5f1ccae6a0d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/itay-teller|Itay Teller]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-db22787eb80b
- [[AI Engineer - Knowledge Graph/Graph/Entities/atif-faheem|Atif Faheem]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-0e3180066f70
- [[AI Engineer - Knowledge Graph/Graph/Entities/nipun-kumar|Nipun Kumar]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-81596ef65959
- [[AI Engineer - Knowledge Graph/Graph/Entities/donnie-deboer|Donnie DeBoer]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-4012bb89464f
- [[AI Engineer - Knowledge Graph/Graph/Entities/eduardo-lundgren|Eduardo Lundgren]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-2451e2db2838
- [[AI Engineer - Knowledge Graph/Graph/Entities/matteo-rinaldi|Matteo Rinaldi]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-484a7a5a43d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/raghav-bakshi|Raghav Bakshi]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-ai-discover-article|Engineering AI Discover]] · reported · [[#Evidence r02|r02]] ^a-6408b988efc7
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-capture|Gather request context]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-825db985a214
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-select|Select established or live plan]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-94f0c939f2c9
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-1ceeff6f9027
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-fallback|Use tested plan when live proposal fails]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-c13cf0a7ee7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-8ca872e846b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-acknowledge|Acknowledge a generation request]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-49f566baca9f
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-4ccefcd699d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-deliver|Present the resolved page]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-2d6ab0808c37
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-capture|Gather request context]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-select|Select established or live plan]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[#Evidence r06|r06]] ^a-d40368e2f5a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-select|Select established or live plan]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[#Evidence r06|r06]] [[#Evidence r11|r11]] ^a-45202940b30c
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-acknowledge|Acknowledge a generation request]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[#Evidence r13|r13]] ^a-a16eab84da3d
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-deliver|Present the resolved page]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · [[#Evidence r08|r08]] [[#Evidence r13|r13]] ^a-48af35368857
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-select|Select established or live plan]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-fallback|Use tested plan when live proposal fails]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Live planner exceeds its deadline. · [[#Evidence r11|r11]] ^a-63122ad7b55b
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-fallback|Use tested plan when live proposal fails]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Live planner output fails validation. · [[#Evidence r11|r11]] ^a-098614e9ac87
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = The plan passes validation. · [[#Evidence r06|r06]] [[#Evidence r11|r11]] ^a-ed0f0e1b178d
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-acknowledge|Acknowledge a generation request]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Generation is required. · [[#Evidence r13|r13]] ^a-9f4254eea4bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-memory-read|Load required member context]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = The accepted plan can execute inline without generation. · [[#Evidence r08|r08]] [[#Evidence r13|r13]] ^a-ca7feec82471
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-fallback|Use tested plan when live proposal fails]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Selected fallback plan is submitted to the same checks. · [[#Evidence r11|r11]] ^a-de2f7fc04be9

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-b0bddb8918b0|a-b0bddb8918b0]] [[#^a-df93da626ce1|a-df93da626ce1]] [[#^a-1868ccef9d27|a-1868ccef9d27]] [[#^a-5f1ccae6a0d5|a-5f1ccae6a0d5]] [[#^a-db22787eb80b|a-db22787eb80b]] [[#^a-0e3180066f70|a-0e3180066f70]] [[#^a-81596ef65959|a-81596ef65959]] [[#^a-4012bb89464f|a-4012bb89464f]] [[#^a-2451e2db2838|a-2451e2db2838]] [[#^a-484a7a5a43d3|a-484a7a5a43d3]] [[#^a-6408b988efc7|a-6408b988efc7]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-063d10caa129|a-063d10caa129]] [[#^a-459b17d614f4|a-459b17d614f4]] [[#^a-7edff44a230a|a-7edff44a230a]]
- r04 · Raw 11–11 · 1. Why an Intelligence Layer, Not a Bare LLM · [[#Evidence r04|evidence]] for [[#^a-459b17d614f4|a-459b17d614f4]]
- r05 · Raw 13–13 · 1. Why an Intelligence Layer, Not a Bare LLM · [[#Evidence r05|evidence]] for [[#^a-459b17d614f4|a-459b17d614f4]] [[#^a-e82a1ea9cdaa|a-e82a1ea9cdaa]]
- r06 · Raw 18–18 · 2. System Architecture: Controller + Executor · [[#Evidence r06|evidence]] for [[#^a-0849447e90ac|a-0849447e90ac]] [[#^a-2a768e4ca4f6|a-2a768e4ca4f6]] [[#^a-9747db9e411f|a-9747db9e411f]] [[#^a-7fff551f6991|a-7fff551f6991]] [[#^a-51066c660056|a-51066c660056]] [[#^a-02f745088580|a-02f745088580]] [[#^a-825db985a214|a-825db985a214]] [[#^a-94f0c939f2c9|a-94f0c939f2c9]] [[#^a-1ceeff6f9027|a-1ceeff6f9027]] [[#^a-c13cf0a7ee7b|a-c13cf0a7ee7b]] [[#^a-8ca872e846b7|a-8ca872e846b7]] [[#^a-49f566baca9f|a-49f566baca9f]] [[#^a-4ccefcd699d7|a-4ccefcd699d7]] [[#^a-2d6ab0808c37|a-2d6ab0808c37]] [[#^a-d40368e2f5a1|a-d40368e2f5a1]] [[#^a-45202940b30c|a-45202940b30c]] [[#^a-ed0f0e1b178d|a-ed0f0e1b178d]]
- r07 · Raw 20–20 · 2. System Architecture: Controller + Executor · [[#Evidence r07|evidence]] for [[#^a-2a768e4ca4f6|a-2a768e4ca4f6]] [[#^a-11b7d190ffed|a-11b7d190ffed]] [[#^a-d77f857301e7|a-d77f857301e7]] [[#^a-f6fb917551db|a-f6fb917551db]] [[#^a-825db985a214|a-825db985a214]] [[#^a-94f0c939f2c9|a-94f0c939f2c9]] [[#^a-1ceeff6f9027|a-1ceeff6f9027]] [[#^a-c13cf0a7ee7b|a-c13cf0a7ee7b]] [[#^a-8ca872e846b7|a-8ca872e846b7]] [[#^a-49f566baca9f|a-49f566baca9f]] [[#^a-4ccefcd699d7|a-4ccefcd699d7]] [[#^a-2d6ab0808c37|a-2d6ab0808c37]]
- r08 · Raw 22–22 · 2. System Architecture: Controller + Executor · [[#Evidence r08|evidence]] for [[#^a-53532aad546f|a-53532aad546f]] [[#^a-2a768e4ca4f6|a-2a768e4ca4f6]] [[#^a-cd2364113045|a-cd2364113045]] [[#^a-64750e24c704|a-64750e24c704]] [[#^a-3607f80d4579|a-3607f80d4579]] [[#^a-f6c725a276eb|a-f6c725a276eb]] [[#^a-825db985a214|a-825db985a214]] [[#^a-94f0c939f2c9|a-94f0c939f2c9]] [[#^a-1ceeff6f9027|a-1ceeff6f9027]] [[#^a-c13cf0a7ee7b|a-c13cf0a7ee7b]] [[#^a-8ca872e846b7|a-8ca872e846b7]] [[#^a-49f566baca9f|a-49f566baca9f]] [[#^a-4ccefcd699d7|a-4ccefcd699d7]] [[#^a-2d6ab0808c37|a-2d6ab0808c37]] [[#^a-48af35368857|a-48af35368857]] [[#^a-ca7feec82471|a-ca7feec82471]]
- r09 · Raw 27–27 · 3. Key Decision 1 & 2: Redesign Around LLMs, Make Existing Systems Composable · [[#Evidence r09|evidence]] for [[#^a-43ad4f6a1434|a-43ad4f6a1434]] [[#^a-5b251aa706fa|a-5b251aa706fa]]
- r10 · Raw 29–29 · 3. Key Decision 1 & 2: Redesign Around LLMs, Make Existing Systems Composable · [[#Evidence r10|evidence]] for [[#^a-43ad4f6a1434|a-43ad4f6a1434]]
- r11 · Raw 34–34 · 4. Key Decision 3 & 4: Plan-and-Execute, Stay Model-Agnostic · [[#Evidence r11|evidence]] for [[#^a-7edff44a230a|a-7edff44a230a]] [[#^a-2a768e4ca4f6|a-2a768e4ca4f6]] [[#^a-f6fb917551db|a-f6fb917551db]] [[#^a-825db985a214|a-825db985a214]] [[#^a-94f0c939f2c9|a-94f0c939f2c9]] [[#^a-1ceeff6f9027|a-1ceeff6f9027]] [[#^a-c13cf0a7ee7b|a-c13cf0a7ee7b]] [[#^a-8ca872e846b7|a-8ca872e846b7]] [[#^a-49f566baca9f|a-49f566baca9f]] [[#^a-4ccefcd699d7|a-4ccefcd699d7]] [[#^a-2d6ab0808c37|a-2d6ab0808c37]] [[#^a-45202940b30c|a-45202940b30c]] [[#^a-63122ad7b55b|a-63122ad7b55b]] [[#^a-098614e9ac87|a-098614e9ac87]] [[#^a-ed0f0e1b178d|a-ed0f0e1b178d]] [[#^a-de2f7fc04be9|a-de2f7fc04be9]]
- r12 · Raw 36–36 · 4. Key Decision 3 & 4: Plan-and-Execute, Stay Model-Agnostic · [[#Evidence r12|evidence]] for [[#^a-b137627d9359|a-b137627d9359]] [[#^a-d0d9d3857131|a-d0d9d3857131]]
- r13 · Raw 41–41 · 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory · [[#Evidence r13|evidence]] for [[#^a-a3321d6e39dd|a-a3321d6e39dd]] [[#^a-825db985a214|a-825db985a214]] [[#^a-94f0c939f2c9|a-94f0c939f2c9]] [[#^a-1ceeff6f9027|a-1ceeff6f9027]] [[#^a-c13cf0a7ee7b|a-c13cf0a7ee7b]] [[#^a-8ca872e846b7|a-8ca872e846b7]] [[#^a-49f566baca9f|a-49f566baca9f]] [[#^a-4ccefcd699d7|a-4ccefcd699d7]] [[#^a-2d6ab0808c37|a-2d6ab0808c37]] [[#^a-a16eab84da3d|a-a16eab84da3d]] [[#^a-48af35368857|a-48af35368857]] [[#^a-9f4254eea4bd|a-9f4254eea4bd]] [[#^a-ca7feec82471|a-ca7feec82471]]
- r14 · Raw 43–43 · 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory · [[#Evidence r14|evidence]] for [[#^a-e82a1ea9cdaa|a-e82a1ea9cdaa]] [[#^a-3607f80d4579|a-3607f80d4579]] [[#^a-f6c725a276eb|a-f6c725a276eb]] [[#^a-2b56d574cc8c|a-2b56d574cc8c]]
- r15 · Raw 45–45 · 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory · [[#Evidence r15|evidence]] for [[#^a-7fff551f6991|a-7fff551f6991]] [[#^a-51066c660056|a-51066c660056]] [[#^a-3d9b65fe1747|a-3d9b65fe1747]] [[#^a-02f745088580|a-02f745088580]] [[#^a-91f94dd54e48|a-91f94dd54e48]]
- r16 · Raw 50–50 · 6. Scope Discipline and What's Next · [[#Evidence r16|evidence]] for [[#^a-5b251aa706fa|a-5b251aa706fa]]
- r17 · Raw 52–52 · 6. Scope Discipline and What's Next · [[#Evidence r17|evidence]] for [[#^a-4b76e56d46ef|a-4b76e56d46ef]]
- r18 · Raw 54–54 · 6. Scope Discipline and What's Next · [[#Evidence r18|evidence]] for [[#^a-2b56d574cc8c|a-2b56d574cc8c]] [[#^a-d0d9d3857131|a-d0d9d3857131]] [[#^a-740917ae81ba|a-740917ae81ba]]
- r19 · Raw 57–57 · 6. Scope Discipline and What's Next · metadata · Vault classification and direct source link.
- r20 · Raw 59–59 · 6. Scope Discipline and What's Next · [[#Evidence r20|evidence]] for [[#^a-063d10caa129|a-063d10caa129]] [[#^a-459b17d614f4|a-459b17d614f4]] [[#^a-0849447e90ac|a-0849447e90ac]] [[#^a-53532aad546f|a-53532aad546f]] [[#^a-7edff44a230a|a-7edff44a230a]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-063d10caa129|a-063d10caa129]] [[#^a-459b17d614f4|a-459b17d614f4]] [[#^a-7edff44a230a|a-7edff44a230a]]
- s02 · Structured 17–17 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 21–21 · Topics covered · navigation · Section labels and topic links.
- s07 · Structured 22–22 · Topics covered · navigation · Section labels and topic links.
- s08 · Structured 26–26 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Engineering AI Discover** (`[https://netflixtechblog.com/engineering-ai-discover-e244944cdc38](https://netflixtechblog.com/engineering-ai-discover-e244944cdc38)`), written by **Varun Khaitan, Peng Ren, Gary Tang, Itay Teller, Atif Faheem, Nipun Kumar, Donnie DeBoer, Eduardo Lundgren, Matteo Rinaldi, and Raghav Bakshi**, published on **2026-11-17** on the Netflix Technology Blog, focusing on harnesses/scaffolding, verification, and agentic architecture for a production LLM-driven TV recommendation experience.

### Evidence r03

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · High-Level Overview · lines 7–7

> Netflix built **AI Discover**, a new TV-app tab where members pick a conversational theme (e.g., "Quick Watches") and get a steerable row of matching titles plus narrower sub-themes to explore. The engineering problem wasn't the UX—it was designing an **intelligence layer** (an "agent harness") that decides, per request, how to combine LLMs with Netflix's existing recommendation systems, without sacrificing the speed, reliability, and safety a TV-scale product requires. The post walks through seven design challenges and the architectural decisions made for each, centered on a **plan-and-execute agent** pattern rather than a free-running reasoning loop.

### Evidence r04

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 1. Why an Intelligence Layer, Not a Bare LLM · lines 11–11

> - **Governed results over probabilistic output:** Handing an entire request to an LLM to pick titles, write labels, and decide what happens next would leave Netflix relying on probabilistic output where governed results are required—every AI Discover turn ends on a screen in someone's living room, and at Netflix's scale even rare failures happen many times a day (*"Why an intelligence layer?"*).

### Evidence r05

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 1. Why an Intelligence Layer, Not a Bare LLM · lines 13–13

> - **Seven challenges that shaped the design:** fitting LLMs into a product/architecture built without them; keeping recommendations grounded in a real, changing catalog; working with slow/unpredictable LLM calls as untrusted input; adapting to fast-changing models/tools/prompts; building for TV's remote-only, no-release-cycle constraints; holding a safety/reliability bar at scale with structured failure records; and learning from explicit member feedback alongside implicit viewing behavior (*"Why an intelligence layer?"*).

### Evidence r06

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 2. System Architecture: Controller + Executor · lines 18–18

> - **Controller decides what to run:** It gathers request context (including real-time signals like time of day), settles on a **plan**—either an established, pre-tested plan or one drafted live by its planner—validates it, and retrieves only the member details that plan actually requires from **Memory Hub** (Netflix's per-member memory store), including taste summaries from **MemberLLM** (*"System Architecture"*).

### Evidence r07

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 2. System Architecture: Controller + Executor · lines 20–20

> - **A plan is a verifiable graph of capabilities:** A capability is a named, versioned unit of work (retrieval, ranking, generation, packaging) that declares its inputs, outputs, visible context, and failure behavior. Before execution, the controller checks that every step is approved, every input has a producer, nothing loops, and the plan ends in exactly one page (*"System Architecture"*).

### Evidence r08

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 2. System Architecture: Controller + Executor · lines 22–22

> - **Executor runs the validated plan:** Steps pass typed outputs through declared contracts; independent steps run in parallel with their own deadlines and fallbacks; some steps are narrow, single-task LLM calls (writing row titles, suggesting next themes) that act only within the validated plan. Both controller and executor write to request records used for offline evaluation (*"System Architecture"*).

### Evidence r09

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 3. Key Decision 1 & 2: Redesign Around LLMs, Make Existing Systems Composable · lines 27–27

> - **Design the product around LLMs, not bolt them onto the old stack:** Rather than dropping LLMs in as rankers under today's latency budgets, AI Discover is built around a steerable, theme-based back-and-forth specifically because that gives LLMs work only they can do (generating themes, explaining rows, summarizing taste), while members still interact purely via remote, never typing (*"1. Design the product and architecture around LLMs"*).

### Evidence r10

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 3. Key Decision 1 & 2: Redesign Around LLMs, Make Existing Systems Composable · lines 29–29

> - **Wrap proven systems as composable capabilities:** Keeping recommendations grounded meant building most capabilities as wrappers around existing, proven Netflix systems (search, large-scale ranking, catalog metadata)—a careful balance, since capabilities too fine-grained give the planner more ways to go wrong, while capabilities too coarse lose compositional richness (*"2. Make existing systems composable"*).

### Evidence r11

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 4. Key Decision 3 & 4: Plan-and-Execute, Stay Model-Agnostic · lines 34–34

> - **Plan-and-execute instead of reason-act-reason loops:** Rather than the familiar flexible-but-unbounded tool-use loop (reason, call a tool, read result, reason again), Netflix plans every request up front: an LLM can propose the path, but code decides whether it runs. Plans come from either tested, established sources or a live planner draft, routed by code the team controls, with the same validation checks either way—falling back to a tested plan if the live planner is slow or fails validation (*"3. Plan first, then execute"*).

### Evidence r12

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 4. Key Decision 3 & 4: Plan-and-Execute, Stay Model-Agnostic · lines 36–36

> - **Model- and capability-agnostic by design:** Because the best model for a task today may not be the best in a few months, every LLM sits behind one common interface, and each task is assigned to whichever model/capability version fits it—switchable live, scored beforehand by automated checks and LLM judges. Much of the system's behavior lives in server-side prompts/config, so models, tools, and capabilities can be swapped without new code or a TV app release (*"4. Stay model and capability agnostic"*).

### Evidence r13

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory · lines 41–41

> - **Asynchronous page generation as a first-class serving path:** Since holding a request open for many seconds across services would tie up too many threads, any request involving generation returns an immediate acknowledgement (the TV shows a "thinking" state) while the executor runs the plan in the background and notifies the TV when ready—so slow generation never slows anything else (*"5. Make page generation asynchronous"*).

### Evidence r14

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory · lines 43–43

> - **Safety enforced in code, not in prompts:** Content/maturity standards, per-step data access, and member opt-outs are enforced in code rather than left as prompt instructions, because prompt-based rules are probabilistic. The planner only sees a stripped-down request and uses placeholders for sensitive parameters (e.g., maturity rating), which the controller fills in after validation by declared type—doubling as prompt-injection protection. Every request leaves a structured record (plan, each step's outcome, which rules applied) enabling root-cause analysis and offline replay (*"6. Enforce safety in code"*).

### Evidence r15

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory · lines 45–45

> - **Agent memory via taste summaries and direct member feedback:** **MemberLLM** generates short taste-profile summaries ahead of time (off the request path) from viewing history, which theme/explanation-writing steps receive as context. Members can also directly tune recommendations (e.g., "don't recommend"), with those preferences applied immediately and persisted in **Memory Hub** alongside taste summaries, as a new signal layered on top of existing implicit personalization (*"7. Remember what members tell us"*).

### Evidence r16

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 6. Scope Discipline and What's Next · lines 50–50

> - **Deliberately narrow interaction surface:** Members interact only by selecting themes and tuning options (e.g., "don't recommend")—no free-text input or open-ended chat—keeping the LLM's job narrow by design, with generated text (theme labels, row titles, explanations) safety-evaluated before launch (*"The member holds the remote"*).

### Evidence r17

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 6. Scope Discipline and What's Next · lines 52–52

> - **Two open questions guiding future work:** how much members actually want to steer (vs. lean back) and which theme types help; and the cost/latency/error tradeoffs as traffic ramps, including how to evaluate multi-turn sessions differently from single requests (*"What's next"*).

### Evidence r18

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 6. Scope Discipline and What's Next · lines 54–54

> - **The long-term goal is a self-improving system:** Today, Netflix replays past requests against a new prompt/model/rule and judges changes via automated checks, LLM judges, and human evaluation. The eventual goal is a system that proposes its own improvements, tests them safely, and keeps only what proves better—with the intelligence layer letting the team deliberately move the line between code-enforced and model-driven behavior as LLMs improve (*"What's next"*).

### Evidence r20

[[AI Engineer - Raw/Engineering AI Discover — Netflix Technology Blog|Source note]] · 6. Scope Discipline and What's Next · lines 59–59

> This article directly covers Netflix's agent-harness architecture behind AI Discover: a controller/executor split built on verifiable, capability-based plans, a plan-and-execute pattern chosen over open-ended agent loops, model-agnostic routing, asynchronous generation for TV, code-enforced (not prompt-enforced) safety, and a per-member memory store combining taste summaries with explicit feedback.

### Evidence s01

[[AI Engineer - Structured/Engineering AI Discover — Netflix Technology Blog|Source note]] · Overview · lines 13–13

> Netflix built **AI Discover**, a new TV-app tab where members pick a conversational theme (e.g., "Quick Watches") and get a steerable row of matching titles plus narrower sub-themes to explore. The engineering problem wasn't the UX—it was designing an **intelligence layer** (an "agent harness") that decides, per request, how to combine LLMs with Netflix's existing recommendation systems, without sacrificing the speed, reliability, and safety a TV-scale product requires. The post walks through seven design challenges and the architectural decisions made for each, centered on a **plan-and-execute agent** pattern rather than a free-running reasoning loop.

<!-- kg-data
{
  "id": "netflix-engineering-ai-discover",
  "raw": "Engineering AI Discover — Netflix Technology Blog.md",
  "title": "Engineering AI Discover",
  "source_kind": "article",
  "url": "https://netflixtechblog.com/engineering-ai-discover-e244944cdc38",
  "published": "2026-11-17",
  "entities": {
    "netflix": [
      "Netflix",
      "organization",
      "Streaming service operating AI Discover."
    ],
    "netflix-ai-discover-article": [
      "Engineering AI Discover",
      "artifact",
      "Article on Netflix's recommendation harness and governed TV interaction."
    ],
    "netflix-ai-discover": [
      "Netflix AI Discover",
      "implementation",
      "TV application feature for selecting themes and exploring catalog suggestions."
    ],
    "netflix-discover-harness": [
      "Netflix AI Discover intelligence layer",
      "implementation",
      "Controller, validated plan, and executor coordinating recommendation and generation capabilities."
    ],
    "netflix-plan-controller": [
      "AI Discover controller",
      "implementation",
      "Gather context, select and validate a plan, and retrieve only needed member data."
    ],
    "netflix-plan-executor": [
      "AI Discover executor",
      "implementation",
      "Run typed steps with deadlines, fallbacks, and parallel execution of independent work."
    ],
    "netflix-capability-contract": [
      "AI Discover capability contract",
      "artifact",
      "Versioned unit declaring approved operation, typed inputs and outputs, permitted context, and failure behavior."
    ],
    "netflix-capability-plan": [
      "AI Discover capability plan",
      "artifact",
      "Directed acyclic graph of approved activities leading to precisely one TV page."
    ],
    "plan-and-execute-agent-pattern": [
      "Plan-and-execute agent pattern",
      "method",
      "Propose a plan before execution and let deterministic logic validate and supervise it."
    ],
    "netflix-plan-invariants": [
      "AI Discover plan invariants",
      "rule",
      "Approved capabilities, input producers, acyclic dependencies and exactly one page output."
    ],
    "netflix-memberllm": [
      "MemberLLM",
      "system",
      "Netflix system that generates precomputed member taste summaries."
    ],
    "netflix-memory-hub": [
      "Netflix Memory Hub",
      "implementation",
      "Per-member store of taste summaries and explicit preference feedback."
    ],
    "netflix-member-taste-summary": [
      "Netflix member taste summary",
      "artifact",
      "Precomputed short summary of viewing preferences."
    ],
    "netflix-explicit-member-feedback": [
      "Netflix explicit member feedback",
      "artifact",
      "User-selected steering signals such as do-not-recommend."
    ],
    "netflix-member-data-and-safety-rules": [
      "AI Discover member data and content rules",
      "rule",
      "Code-enforced maturity, data access, opt-out, and parameter-handling constraints."
    ],
    "netflix-discover-request-record": [
      "AI Discover request evidence",
      "artifact",
      "Recorded plan, step outputs, failures or chosen fallbacks and applied rules."
    ],
    "netflix-discover-async-delivery": [
      "Asynchronous AI Discover generation",
      "method",
      "Return acknowledgment while the executor generates and notifies the TV when ready."
    ],
    "netflix-discover-replay": [
      "AI Discover offline request replay",
      "method",
      "Re-run recorded requests against prompts, models or rules and evaluate behavior."
    ],
    "netflix-discover-ui-surface": [
      "AI Discover remote-only interaction",
      "rule",
      "Members select generated themes and feedback options using a remote, with no typed chat."
    ],
    "netflix-discover-request-workflow": [
      "AI Discover request workflow",
      "process",
      "Capture request context, choose and check plans, load required context, execute, and deliver a page."
    ],
    "netflix-discover-capture": [
      "Gather request context",
      "step",
      "Collect signals about the selected theme and current context."
    ],
    "netflix-discover-plan-select": [
      "Select established or live plan",
      "step",
      "Route to a tested plan or a planner's proposal."
    ],
    "netflix-discover-plan-validate": [
      "Validate plan and fill typed parameters",
      "step",
      "Check the plan's graph and substitute approved parameters under declared types."
    ],
    "netflix-discover-plan-fallback": [
      "Use tested plan when live proposal fails",
      "step",
      "Select a known plan when the live planner is slow or submitted an invalid proposal."
    ],
    "netflix-discover-memory-read": [
      "Load required member context",
      "step",
      "Fetch data needed by the accepted plan from Memory Hub."
    ],
    "netflix-discover-acknowledge": [
      "Acknowledge a generation request",
      "step",
      "Let the TV show a waiting state while generation proceeds."
    ],
    "netflix-discover-execute": [
      "Execute typed capabilities",
      "step",
      "Run dependent activities in order and independent activities concurrently."
    ],
    "netflix-discover-deliver": [
      "Present the resolved page",
      "step",
      "Return the grounded recommendations or notify the TV to fetch the generated page."
    ],
    "varun-khaitan": [
      "Varun Khaitan",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "peng-ren": [
      "Peng Ren",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "gary-tang": [
      "Gary Tang",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "itay-teller": [
      "Itay Teller",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "atif-faheem": [
      "Atif Faheem",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "nipun-kumar": [
      "Nipun Kumar",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "donnie-deboer": [
      "Donnie DeBoer",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "eduardo-lundgren": [
      "Eduardo Lundgren",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "matteo-rinaldi": [
      "Matteo Rinaldi",
      "person",
      "Listed co-author of Engineering AI Discover."
    ],
    "raghav-bakshi": [
      "Raghav Bakshi",
      "person",
      "Listed co-author of Engineering AI Discover."
    ]
  },
  "claims": [
    [
      "netflix",
      "publishes",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "netflix-ai-discover-article",
      "uses",
      "netflix-ai-discover",
      "reported",
      [
        "r03",
        "r20",
        "s01"
      ]
    ],
    [
      "netflix-ai-discover",
      "uses",
      "netflix-discover-harness",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r20",
        "s01"
      ],
      {
        "product": "Theme-based discovery for governed, catalog-backed TV results."
      }
    ],
    [
      "netflix-discover-harness",
      "has_part",
      "netflix-plan-controller",
      "definition",
      [
        "r06",
        "r20"
      ]
    ],
    [
      "netflix-discover-harness",
      "has_part",
      "netflix-plan-executor",
      "definition",
      [
        "r08",
        "r20"
      ]
    ],
    [
      "netflix-discover-harness",
      "implements",
      "plan-and-execute-agent-pattern",
      "description",
      [
        "r03",
        "r11",
        "r20",
        "s01"
      ]
    ],
    [
      "netflix-discover-harness",
      "implements",
      "netflix-discover-request-workflow",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11"
      ]
    ],
    [
      "netflix-capability-plan",
      "contains",
      "netflix-capability-contract",
      "definition",
      [
        "r07"
      ]
    ],
    [
      "netflix-capability-plan",
      "has_constraint",
      "netflix-plan-invariants",
      "definition",
      [
        "r07"
      ]
    ],
    [
      "netflix-plan-controller",
      "enforces",
      "netflix-plan-invariants",
      "description",
      [
        "r07",
        "r11"
      ]
    ],
    [
      "netflix-plan-controller",
      "uses",
      "netflix-capability-plan",
      "description",
      [
        "r06"
      ]
    ],
    [
      "netflix-plan-executor",
      "consumes",
      "netflix-capability-plan",
      "description",
      [
        "r08"
      ]
    ],
    [
      "netflix-plan-executor",
      "enforces",
      "netflix-capability-contract",
      "description",
      [
        "r08"
      ],
      {
        "execution": "Typed transfers, deadlines, fallbacks, and parallel independent steps."
      }
    ],
    [
      "netflix-capability-contract",
      "supports",
      "generative-recommendation",
      "description",
      [
        "r09",
        "r10"
      ],
      {
        "scope": "Wrappers call proven search and ranking. Narrow LLM tasks generate themes, titles or explanations.",
        "design_tradeoff": "Capability granularity balances composition against planner errors."
      }
    ],
    [
      "netflix-ai-discover",
      "enforces",
      "netflix-discover-ui-surface",
      "description",
      [
        "r09",
        "r16"
      ],
      {
        "scope": "Themes, selection and feedback. Generated labels and explanations were safety-evaluated before launch."
      }
    ],
    [
      "netflix-discover-harness",
      "applies",
      "model-capability-routing",
      "description",
      [
        "r12"
      ],
      {
        "scope": "Common interface, interchangeable capability versions, server-side configuration, automatic checks and LLM judges before switching."
      }
    ],
    [
      "netflix-discover-harness",
      "applies",
      "netflix-discover-async-delivery",
      "description",
      [
        "r13"
      ]
    ],
    [
      "netflix-plan-controller",
      "enforces",
      "netflix-member-data-and-safety-rules",
      "description",
      [
        "r05",
        "r14"
      ],
      {
        "mechanism": "Limited planner input and typed substitution after validation. Code applies maturity, opt-out and step-level access rules."
      }
    ],
    [
      "netflix-plan-controller",
      "records",
      "netflix-discover-request-record",
      "description",
      [
        "r08",
        "r14"
      ]
    ],
    [
      "netflix-plan-executor",
      "records",
      "netflix-discover-request-record",
      "description",
      [
        "r08",
        "r14"
      ]
    ],
    [
      "netflix-discover-replay",
      "consumes",
      "netflix-discover-request-record",
      "description",
      [
        "r14",
        "r18"
      ]
    ],
    [
      "netflix-discover-replay",
      "uses",
      "llm-judge",
      "description",
      [
        "r12",
        "r18"
      ],
      {
        "other_checks": [
          "automated evaluators",
          "human assessment"
        ]
      }
    ],
    [
      "netflix-memberllm",
      "produces",
      "netflix-member-taste-summary",
      "description",
      [
        "r06",
        "r15"
      ],
      {
        "timing": "Before the request path, based on viewing."
      }
    ],
    [
      "netflix-memory-hub",
      "contains",
      "netflix-member-taste-summary",
      "description",
      [
        "r06",
        "r15"
      ]
    ],
    [
      "netflix-memory-hub",
      "records",
      "netflix-explicit-member-feedback",
      "description",
      [
        "r15"
      ],
      {
        "timing": "Feedback also applies immediately."
      }
    ],
    [
      "netflix-discover-memory-read",
      "uses",
      "netflix-memory-hub",
      "description",
      [
        "r06",
        "r15"
      ],
      {
        "scope": "Retrieve only what the plan declares."
      }
    ],
    [
      "netflix-discover-execute",
      "consumes",
      "netflix-member-taste-summary",
      "description",
      [
        "r15"
      ],
      {
        "scope": "Provided to theme or explanation steps when applicable."
      }
    ],
    [
      "netflix-ai-discover-article",
      "evaluates",
      "netflix-discover-ui-surface",
      "uncertain",
      [
        "r17"
      ],
      {
        "open_questions": "How often members prefer to steer, useful theme types, session-level evaluation, and cost, latency and errors at higher traffic."
      }
    ],
    [
      "netflix-ai-discover-article",
      "proposes",
      "netflix-discover-replay",
      "proposal",
      [
        "r18"
      ],
      {
        "future": "Generate candidate improvements, replay safely, and retain only validated gains. Current process includes manually selected changes."
      }
    ],
    [
      "varun-khaitan",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "peng-ren",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "gary-tang",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "itay-teller",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "atif-faheem",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "nipun-kumar",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "donnie-deboer",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "eduardo-lundgren",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "matteo-rinaldi",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "raghav-bakshi",
      "author_of",
      "netflix-ai-discover-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-capture",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-plan-select",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-plan-validate",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-plan-fallback",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-memory-read",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-acknowledge",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-execute",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-request-workflow",
      "has_step",
      "netflix-discover-deliver",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r11",
        "r13"
      ]
    ],
    [
      "netflix-discover-capture",
      "precedes",
      "netflix-discover-plan-select",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "netflix-discover-request-workflow"
      }
    ],
    [
      "netflix-discover-plan-select",
      "precedes",
      "netflix-discover-plan-validate",
      "description",
      [
        "r06",
        "r11"
      ],
      {
        "workflow": "netflix-discover-request-workflow"
      }
    ],
    [
      "netflix-discover-acknowledge",
      "precedes",
      "netflix-discover-execute",
      "description",
      [
        "r13"
      ],
      {
        "workflow": "netflix-discover-request-workflow"
      }
    ],
    [
      "netflix-discover-execute",
      "precedes",
      "netflix-discover-deliver",
      "description",
      [
        "r08",
        "r13"
      ],
      {
        "workflow": "netflix-discover-request-workflow"
      }
    ],
    [
      "netflix-discover-plan-select",
      "branches_to",
      "netflix-discover-plan-fallback",
      "description",
      [
        "r11"
      ],
      {
        "workflow": "netflix-discover-request-workflow",
        "condition": "Live planner exceeds its deadline."
      }
    ],
    [
      "netflix-discover-plan-validate",
      "branches_to",
      "netflix-discover-plan-fallback",
      "description",
      [
        "r11"
      ],
      {
        "workflow": "netflix-discover-request-workflow",
        "condition": "Live planner output fails validation."
      }
    ],
    [
      "netflix-discover-plan-validate",
      "branches_to",
      "netflix-discover-memory-read",
      "description",
      [
        "r06",
        "r11"
      ],
      {
        "workflow": "netflix-discover-request-workflow",
        "condition": "The plan passes validation."
      }
    ],
    [
      "netflix-discover-memory-read",
      "branches_to",
      "netflix-discover-acknowledge",
      "description",
      [
        "r13"
      ],
      {
        "workflow": "netflix-discover-request-workflow",
        "condition": "Generation is required."
      }
    ],
    [
      "netflix-discover-memory-read",
      "branches_to",
      "netflix-discover-execute",
      "description",
      [
        "r08",
        "r13"
      ],
      {
        "workflow": "netflix-discover-request-workflow",
        "condition": "The accepted plan can execute inline without generation."
      }
    ],
    [
      "netflix-discover-plan-fallback",
      "repeats",
      "netflix-discover-plan-validate",
      "description",
      [
        "r11"
      ],
      {
        "workflow": "netflix-discover-request-workflow",
        "condition": "Selected fallback plan is submitted to the same checks."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r19": [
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
  "raw_sha256": "f918b3718b3aa74313a2b6c01687fa464e145f99d00de06997188c2c349b3cae",
  "summary_sha256": "8c1d2834bd2cbaad88c5f50837efdc3fe92c861b2467e7317320773c8ced6e5a"
}
-->
