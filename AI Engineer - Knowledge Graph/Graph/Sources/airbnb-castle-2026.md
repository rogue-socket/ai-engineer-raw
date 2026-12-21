---
type: kg-source
kg_id: airbnb-castle-2026
document_key: "medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828"
raw_sha256: c512c542ade1a5e9d57cbef931aa57b7d841459e406d6104abc38da2ac07d81d
summary_sha256: 0834e0e4cdfab248ba64703daae338ec43630bcc902926345229377b05835568
source_kind: article
tags: ["kg/source", "source/article", "topic/search-recommendations", "topic/evaluation"]
source_url: "https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828"
published: "2026-10-13"
---
# CASTLE: Training Natural Language Search Before the First Real Query

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Raw note]] · [[AI Engineer - Structured/CASTLE — Wendy Ran Wei, Airbnb|Structured note]]

[Published source](https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/airbnb|Airbnb]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r15|r15]] ^a-e059a8bb79c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/natural-language-search-cold-start|Natural-language search cold start]] · description · requirements = Representative synthetic queries and relevance labels at launch. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-b727d3bc195b
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-pair-listings|Select contrastive listing pair]] · description · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-74b17ff5aba8
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] · description · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-8c47a03e8289
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-pair-listings|Select contrastive listing pair]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/deidentified-airbnb-booking-sessions|De-identified booking sessions]] · description · [[#Evidence r06|r06]] ^a-de314bfa2e50
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-pair-listings|Select contrastive listing pair]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/implicit-booking-preference|Implicit booking preference]] · description · positive = Booked listing · negative = Randomly sampled from viewed but not booked alternatives · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-b14b18422b88
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-pair-listings|Select contrastive listing pair]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/contrastive-listing-pair|Contrastive listing pair]] · description · [[#Evidence r06|r06]] ^a-4b6cc8024d9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-pair-listings|Select contrastive listing pair]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-2c526d47fb54
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/contrastive-listing-pair|Contrastive listing pair]] · description · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-9fd0158966d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-search-query|Synthetic search query]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-9bdae2e6781f
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-labeled-triplet|CASTLE labeled search triplet]] · description · scope = Preference supplies construction label; human relevance agreement was measured separately. · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence s01|s01]] ^a-1f675c6eca86
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-query-generation-controls|CASTLE query generation controls]] · description · controls = Template variation, few-shot seeds, and distinguishing attributes; vary length and phrasing to avoid collapse. · [[#Evidence r07|r07]] ^a-6e0669490645
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/search-query-seed|Search query seed]] · description · examples = About 500 user research seeds. · [[#Evidence r07|r07]] ^a-ef3ec764eff9
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/virtual-judge|CASTLE Virtual Judge]] · description · condition = No contrastively grounded pair, including some new listings; label assigned directly by LLM. · [[#Evidence r08|r08]] ^a-046e59e4638a
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-r|CASTLE-R]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] · description · condition = Real query traffic is available for seeds. · [[#Evidence r08|r08]] ^a-1a0dcf204541
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/inpars|InPars]] · reported · limitation = Single-document generation and a separate judge add another error source. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r09|r09]] ^a-ae9bee34f1d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/promptagator|Promptagator]] · reported · limitation = Few-shot diversity does not ensure matching production distribution. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-d1fc6a7ca07b
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-search-query|Synthetic search query]] · reported · [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r15|r15]] ^a-788f2c6eac1b
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-human-label-eval|CASTLE independent rater evaluation]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-labeled-triplet|CASTLE labeled search triplet]] · reported · sample = 200 triplets, three independent domain reviewers · scope = Human validation outside the generation loop. · [[#Evidence r11|r11]] [[#Evidence r15|r15]] ^a-561b0e112104
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/long-tail-search-intent|Long-tail search intent]] · reported · mechanism = Condition generation on particular listing characteristics even after organic traffic accumulates. · [[#Evidence r08|r08]] [[#Evidence r12|r12]] ^a-84c7e2c89388
- [[AI Engineer - Knowledge Graph/Graph/Entities/wendy-ran-wei|Wendy Ran Wei]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/conversational-search|Conversational search]] · forecast · future work = Extend contrastive query generation to multi-turn refinements. · [[#Evidence r02|r02]] [[#Evidence r13|r13]] ^a-d5517428707b
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 9.33 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = Lower end of prior baselines; Promptagator in reported comparison · [[#Evidence r05|r05]] ^a-f55d77834d13
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 26.2 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = Upper end of prior baselines · [[#Evidence r05|r05]] ^a-8b6e61923874
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 1.01 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = CASTLE overall field distribution relative to observed queries · [[#Evidence r10|r10]] ^a-6dfe4255b498
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 0.08 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = CASTLE attribute types · [[#Evidence r10|r10]] ^a-616e4477e0ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 0.09 KL · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · condition = Human survey seeds' attribute types · [[#Evidence r10|r10]] ^a-13331e133893
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 2.48 words · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · condition = CASTLE combined prompts · [[#Evidence r09|r09]] ^a-7d8f4e613833
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 2.49 words · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · condition = Real users, typically concise 4–8 words · [[#Evidence r09|r09]] ^a-e685ad866cce
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has value** 0.99 words · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · condition = Unseeded baseline · [[#Evidence r09|r09]] ^a-a45da2401001
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-human-label-eval|CASTLE independent rater evaluation]] **has value** 91 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/human-label-agreement|Human agreement with assigned labels]] · upper bound = 93 · raters = 3 · sample size = 200 · [[#Evidence r11|r11]] [[#Evidence r15|r15]] ^a-f294e6561a97
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-human-label-eval|CASTLE independent rater evaluation]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/human-label-agreement|Human agreement with assigned labels]] · reported · [[#Evidence r11|r11]] [[#Evidence r15|r15]] ^a-f15e3b570d6e
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/query-distribution-kl|Query distribution KL divergence]] · reported · [[#Evidence r05|r05]] [[#Evidence r10|r10]] ^a-ababd484e46a
- [[AI Engineer - Knowledge Graph/Graph/Entities/castle-distribution-eval|CASTLE distribution evaluation]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/query-word-count-std|Query word count standard deviation]] · reported · [[#Evidence r09|r09]] ^a-dcf263137019

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification and source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-e059a8bb79c6|a-e059a8bb79c6]] [[#^a-d5517428707b|a-d5517428707b]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-e059a8bb79c6|a-e059a8bb79c6]] [[#^a-b727d3bc195b|a-b727d3bc195b]] [[#^a-74b17ff5aba8|a-74b17ff5aba8]] [[#^a-8c47a03e8289|a-8c47a03e8289]] [[#^a-b14b18422b88|a-b14b18422b88]] [[#^a-2c526d47fb54|a-2c526d47fb54]] [[#^a-9fd0158966d7|a-9fd0158966d7]] [[#^a-1f675c6eca86|a-1f675c6eca86]]
- r04 · Raw 11–11 · 1. The Cold-Start Problem and Why Prior Approaches Fall Short · [[#Evidence r04|evidence]] for [[#^a-b727d3bc195b|a-b727d3bc195b]] [[#^a-ae9bee34f1d9|a-ae9bee34f1d9]] [[#^a-d1fc6a7ca07b|a-d1fc6a7ca07b]]
- r05 · Raw 13–13 · 1. The Cold-Start Problem and Why Prior Approaches Fall Short · [[#Evidence r05|evidence]] for [[#^a-ae9bee34f1d9|a-ae9bee34f1d9]] [[#^a-d1fc6a7ca07b|a-d1fc6a7ca07b]] [[#^a-f55d77834d13|a-f55d77834d13]] [[#^a-8b6e61923874|a-8b6e61923874]] [[#^a-ababd484e46a|a-ababd484e46a]]
- r06 · Raw 18–18 · 2. CASTLE's Core Mechanism: Contrastive Listing Pairs · [[#Evidence r06|evidence]] for [[#^a-74b17ff5aba8|a-74b17ff5aba8]] [[#^a-8c47a03e8289|a-8c47a03e8289]] [[#^a-de314bfa2e50|a-de314bfa2e50]] [[#^a-b14b18422b88|a-b14b18422b88]] [[#^a-4b6cc8024d9b|a-4b6cc8024d9b]] [[#^a-2c526d47fb54|a-2c526d47fb54]] [[#^a-9fd0158966d7|a-9fd0158966d7]] [[#^a-9bdae2e6781f|a-9bdae2e6781f]] [[#^a-1f675c6eca86|a-1f675c6eca86]]
- r07 · Raw 20–20 · 2. CASTLE's Core Mechanism: Contrastive Listing Pairs · [[#Evidence r07|evidence]] for [[#^a-9bdae2e6781f|a-9bdae2e6781f]] [[#^a-6e0669490645|a-6e0669490645]] [[#^a-ef3ec764eff9|a-ef3ec764eff9]]
- r08 · Raw 22–22 · 2. CASTLE's Core Mechanism: Contrastive Listing Pairs · [[#Evidence r08|evidence]] for [[#^a-046e59e4638a|a-046e59e4638a]] [[#^a-1a0dcf204541|a-1a0dcf204541]] [[#^a-84c7e2c89388|a-84c7e2c89388]]
- r09 · Raw 27–27 · 3. Results: Matching the Real Query Distribution · [[#Evidence r09|evidence]] for [[#^a-ae9bee34f1d9|a-ae9bee34f1d9]] [[#^a-d1fc6a7ca07b|a-d1fc6a7ca07b]] [[#^a-788f2c6eac1b|a-788f2c6eac1b]] [[#^a-7d8f4e613833|a-7d8f4e613833]] [[#^a-e685ad866cce|a-e685ad866cce]] [[#^a-a45da2401001|a-a45da2401001]] [[#^a-dcf263137019|a-dcf263137019]]
- r10 · Raw 29–29 · 3. Results: Matching the Real Query Distribution · [[#Evidence r10|evidence]] for [[#^a-d1fc6a7ca07b|a-d1fc6a7ca07b]] [[#^a-788f2c6eac1b|a-788f2c6eac1b]] [[#^a-6dfe4255b498|a-6dfe4255b498]] [[#^a-616e4477e0ea|a-616e4477e0ea]] [[#^a-13331e133893|a-13331e133893]] [[#^a-ababd484e46a|a-ababd484e46a]]
- r11 · Raw 31–31 · 3. Results: Matching the Real Query Distribution · [[#Evidence r11|evidence]] for [[#^a-561b0e112104|a-561b0e112104]] [[#^a-f294e6561a97|a-f294e6561a97]] [[#^a-f15e3b570d6e|a-f15e3b570d6e]]
- r12 · Raw 33–33 · 3. Results: Matching the Real Query Distribution · [[#Evidence r12|evidence]] for [[#^a-84c7e2c89388|a-84c7e2c89388]]
- r13 · Raw 38–38 · 4. What's Next · [[#Evidence r13|evidence]] for [[#^a-d5517428707b|a-d5517428707b]]
- r14 · Raw 41–41 · 4. What's Next · metadata · Classification and source link.
- r15 · Raw 43–43 · 4. What's Next · [[#Evidence r15|evidence]] for [[#^a-e059a8bb79c6|a-e059a8bb79c6]] [[#^a-788f2c6eac1b|a-788f2c6eac1b]] [[#^a-561b0e112104|a-561b0e112104]] [[#^a-f294e6561a97|a-f294e6561a97]] [[#^a-f15e3b570d6e|a-f15e3b570d6e]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-b727d3bc195b|a-b727d3bc195b]] [[#^a-1f675c6eca86|a-1f675c6eca86]]
- s02 · Structured 17–17 · Topics covered · navigation · Section outline and topic-index links.
- s03 · Structured 18–18 · Topics covered · navigation · Section outline and topic-index links.
- s04 · Structured 19–19 · Topics covered · navigation · Section outline and topic-index links.
- s05 · Structured 20–20 · Topics covered · navigation · Section outline and topic-index links.
- s06 · Structured 24–24 · Knowledge graph · navigation · Section outline and topic-index links.

### Evidence r02

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **CASTLE: training natural language search before the first real query** (`[https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828](https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828)`), written by **Wendy Ran Wei** (with Hao Li, Weiwei Guo, Xiaowei Liu, Xueyin Chen, Chun How Tan, Malay Haldar, Soumyadip Banerjee, Kedar Bellare, Huiji Gao, Sanjeev Katariya, Stephanie Moyerman), published on **2026-10-13** on The Airbnb Tech Blog, also accepted as a full research paper at **CIKM 2026**, focusing on synthetic training data generation, LLM evaluation methodology, and solving the cold-start problem for a new search system.

### Evidence r03

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · High-Level Overview · lines 7–7

> Airbnb needed to launch natural language search (e.g., "romantic cabin near skiing") to work well from day one, with no existing user queries to train on and no relevance labels. **CASTLE** (Contrastive And Seed-guided Training for natural Language sEarch) solves this cold-start problem with a single mechanism: deriving contrastive (positive, negative) listing pairs from de-identified booking sessions — where a booked listing is positive and an unbooked-but-viewed alternative is negative — then using an LLM to generate a query that's satisfied by the positive listing but not the negative. Because the positive/negative labeling comes from real past user behavior rather than the LLM itself, the relevance label is correct by construction, with no post-hoc judgment step needed.

### Evidence r04

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 1. The Cold-Start Problem and Why Prior Approaches Fall Short · lines 11–11

> - **Two separate hard problems, usually solved independently:** You need both a body of synthetic queries that matches real user search patterns, and relevance labels connecting those queries to the right listings. Passage-based methods like InPars generate a query from a single document then need a second LLM-judgment pass for relevance labels (introducing a second error source); Promptagator improves query diversity with few-shot examples but is still limited by the gap between its generation distribution and real user behavior (*"Challenges"*).

### Evidence r05

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 1. The Cold-Start Problem and Why Prior Approaches Fall Short · lines 13–13

> - **Measuring the distribution mismatch with KL divergence:** Prior approaches scored 9.33–26.2 on KL divergence against the real query distribution (measured over both surface-level query statistics and attribute types like property type/amenity/location) — far from matching real guest search patterns (*"Challenges"*).

### Evidence r06

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 2. CASTLE's Core Mechanism: Contrastive Listing Pairs · lines 18–18

> - **Deriving labels from real booking behavior, not the LLM:** When a guest books a specific listing after viewing several alternatives, that's an implicit preference signal. CASTLE samples (positive, negative) listing pairs from this behavior — the negative randomly drawn from viewed-but-not-booked alternatives — strips personal identifying information, and instructs the LLM to generate a query satisfied by the positive listing but not the negative. Because "positive" and "negative" come from actual prior user behavior rather than the LLM's own judgment, there's no circularity in the resulting relevance labels (*"Solution"*).

### Evidence r07

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 2. CASTLE's Core Mechanism: Contrastive Listing Pairs · lines 20–20

> - **Three combined prompt variants for query generation:** Template-based prompts for structural diversity across common query patterns; few-shot prompts using ~500 seed queries from targeted user research as linguistic exemplars; attribute-grounded prompts that focus the query on specific distinguishing attributes between the two listings (e.g., a fireplace, proximity to a ski resort). An explicit variety mechanism varies query length/phrasing across samples to prevent "query collapse," where an unconditioned LLM converges on the same short phrase repeatedly (*"Solution"*).

### Evidence r08

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 2. CASTLE's Core Mechanism: Contrastive Listing Pairs · lines 22–22

> - **Flexible input design for edge cases:** For listing pairs without contrastive grounding (e.g., newly listed properties with no booking history), a **Virtual Judge (VJ)** — an LLM evaluator — assigns relevance labels directly, extending coverage to long-tail intents without sacrificing the quality guarantee of the core contrastive-constructed training set. A real-query-seed variant, **CASTLE-R**, supports production settings once some real traffic has accumulated (*"Solution"*).

### Evidence r09

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 3. Results: Matching the Real Query Distribution · lines 27–27

> - **Query length distribution nearly matches real users:** CASTLE's combined prompt variants produce a word-count standard deviation of σ = 2.48, closely matching real users' σ = 2.49, versus σ = 0.99 for baselines (InPars/Promptagator) without the seed-guided mechanism — and real Airbnb guests tend to search with concise, 4–8-word, intent-focused phrases rather than long sentences, which CASTLE is specifically designed to match rather than generate artificially verbose queries (*"Results"*).

### Evidence r10

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 3. Results: Matching the Real Query Distribution · lines 29–29

> - **A 9.2x improvement in distributional alignment:** CASTLE achieves 1.01 on KL divergence against real user queries, versus 9.33 for the best baseline (Promptagator). At the attribute-type level, CASTLE's KL of 0.08 is lower than even the hand-curated survey seed queries (0.09) — meaning the generated queries capture real guest intent diversity more faithfully than the human-written seeds themselves (*"Results"*).

### Evidence r11

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 3. Results: Matching the Real Query Distribution · lines 31–31

> - **Label quality validated by human evaluation:** Three independent subject matter experts reviewed 200 sampled triplets and agreed with CASTLE's relevance assignments at 91–93% across all three raters — confirming high-quality relevance labels with no human annotation required in the generation loop itself (*"Results"*).

### Evidence r12

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 3. Results: Matching the Real Query Distribution · lines 33–33

> - **Continued value past cold-start:** Because generation is conditioned on specific listing characteristics, CASTLE naturally oversamples long-tail intents (property types or amenity combinations guests search for only occasionally but that matter a lot when they do) that appear rarely in organic traffic even once real traffic accumulates (*"Results"*).

### Evidence r13

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 4. What's Next · lines 38–38

> - **Multi-turn conversational search:** Extending the approach to settings where a guest refines an initial query ("cabin near skiing" → "one that allows dogs")— an even harder cold-start data generation problem where the contrastive grounding approach may need to generalize further (*"Conclusion"*).

### Evidence r15

[[AI Engineer - Raw/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · 4. What's Next · lines 43–43

> This article directly covers Airbnb's CASTLE framework (also a CIKM 2026 paper) for jointly generating synthetic search queries and correct-by-construction relevance labels from de-identified booking behavior — solving natural language search's cold-start problem with a 9.2x improvement in query-distribution alignment over prior methods and 91–93% human-validated label accuracy.

### Evidence s01

[[AI Engineer - Structured/CASTLE — Wendy Ran Wei, Airbnb|Source note]] · Overview · lines 13–13

> Airbnb needed to launch natural language search (e.g., "romantic cabin near skiing") to work well from day one, with no existing user queries to train on and no relevance labels. **CASTLE** (Contrastive And Seed-guided Training for natural Language sEarch) solves this cold-start problem with a single mechanism: deriving contrastive (positive, negative) listing pairs from de-identified booking sessions — where a booked listing is positive and an unbooked-but-viewed alternative is negative — then using an LLM to generate a query that's satisfied by the positive listing but not the negative. Because the positive/negative labeling comes from real past user behavior rather than the LLM itself, the relevance label is correct by construction, with no post-hoc judgment step needed.

<!-- kg-data
{
  "id": "airbnb-castle-2026",
  "raw": "CASTLE — Wendy Ran Wei, Airbnb.md",
  "title": "CASTLE: Training Natural Language Search Before the First Real Query",
  "source_kind": "article",
  "url": "https://medium.com/airbnb-engineering/castle-training-natural-language-search-before-the-first-real-query-3818ef8b4828",
  "published": "2026-10-13",
  "entities": {
    "airbnb": [
      "Airbnb",
      "organization",
      "Organization behind the CASTLE natural-language search research."
    ],
    "wendy-ran-wei": [
      "Wendy Ran Wei",
      "person",
      "Lead author identified in the source for the CASTLE case."
    ],
    "castle": [
      "CASTLE",
      "method",
      "Generate natural-language search data by combining observed listing preferences with LLM-authored contrastive queries."
    ],
    "natural-language-search-cold-start": [
      "Natural-language search cold start",
      "problem",
      "A new search surface has insufficient real queries and associated relevance labels."
    ],
    "deidentified-airbnb-booking-sessions": [
      "De-identified booking sessions",
      "dataset",
      "Historical listing views and bookings with identifying information removed."
    ],
    "contrastive-listing-pair": [
      "Contrastive listing pair",
      "artifact",
      "Booked listing and viewed but unbooked listing from a historical session."
    ],
    "implicit-booking-preference": [
      "Implicit booking preference",
      "result",
      "Observed behavioral signal favoring the booked listing over a viewed alternative from the same session."
    ],
    "castle-pair-listings": [
      "Select contrastive listing pair",
      "step",
      "Choose a booked listing and sample a viewed unbooked alternative from the session."
    ],
    "castle-generate-query": [
      "Generate distinguishing search query",
      "step",
      "Prompt an LLM for a query the positive listing satisfies and the negative listing does not."
    ],
    "synthetic-search-query": [
      "Synthetic search query",
      "artifact",
      "Generated natural-language request used to train or evaluate search."
    ],
    "search-query-seed": [
      "Search query seed",
      "dataset",
      "Real or user-researched sample queries provided as exemplars of intent and language."
    ],
    "castle-query-generation-controls": [
      "CASTLE query generation controls",
      "rule",
      "Combine templates, few-shot query seeds and contrasting listing attributes, and vary wording and length."
    ],
    "virtual-judge": [
      "CASTLE Virtual Judge",
      "implementation",
      "Fallback LLM relevance grader for cases without a contrastively grounded listing pair."
    ],
    "castle-r": [
      "CASTLE-R",
      "implementation",
      "CASTLE variant using real query seeds after traffic accumulates."
    ],
    "inpars": [
      "InPars",
      "method",
      "Baseline generating queries from single passages and performing separate relevance assignment."
    ],
    "promptagator": [
      "Promptagator",
      "method",
      "Few-shot baseline for generating queries."
    ],
    "query-word-count-std": [
      "Query word count standard deviation",
      "metric",
      "Spread of the number of words per query in the relevant set."
    ],
    "query-distribution-kl": [
      "Query distribution KL divergence",
      "metric",
      "Divergence between synthetic and observed search query distributions under stated features."
    ],
    "castle-distribution-eval": [
      "CASTLE distribution evaluation",
      "experiment",
      "Reported comparison of generated and real search queries by text statistics and typed attributes."
    ],
    "castle-human-label-eval": [
      "CASTLE independent rater evaluation",
      "experiment",
      "Human examination of 200 claimed relevance triplets by three independent subject matter experts."
    ],
    "human-label-agreement": [
      "Human agreement with assigned labels",
      "metric",
      "Fraction of evaluated labels that each reviewer agrees with."
    ],
    "long-tail-search-intent": [
      "Long-tail search intent",
      "concept",
      "Rare or underrepresented natural-language query intent."
    ],
    "conversational-search": [
      "Conversational search",
      "process",
      "Refine search constraints across multiple user turns."
    ],
    "castle-labeled-triplet": [
      "CASTLE labeled search triplet",
      "artifact",
      "Generated query with its candidate listings and assigned relevance derived from the contrastive construction."
    ]
  },
  "claims": [
    [
      "airbnb",
      "performs",
      "castle",
      "reported",
      [
        "r02",
        "r03",
        "r15"
      ]
    ],
    [
      "castle",
      "addresses",
      "natural-language-search-cold-start",
      "description",
      [
        "r03",
        "r04",
        "s01"
      ],
      {
        "requirements": "Representative synthetic queries and relevance labels at launch."
      }
    ],
    [
      "castle",
      "has_step",
      "castle-pair-listings",
      "description",
      [
        "r03",
        "r06"
      ]
    ],
    [
      "castle",
      "has_step",
      "castle-generate-query",
      "description",
      [
        "r03",
        "r06"
      ]
    ],
    [
      "castle-pair-listings",
      "consumes",
      "deidentified-airbnb-booking-sessions",
      "description",
      [
        "r06"
      ]
    ],
    [
      "castle-pair-listings",
      "uses",
      "implicit-booking-preference",
      "description",
      [
        "r03",
        "r06"
      ],
      {
        "positive": "Booked listing",
        "negative": "Randomly sampled from viewed but not booked alternatives"
      }
    ],
    [
      "castle-pair-listings",
      "produces",
      "contrastive-listing-pair",
      "description",
      [
        "r06"
      ]
    ],
    [
      "castle-pair-listings",
      "precedes",
      "castle-generate-query",
      "description",
      [
        "r03",
        "r06"
      ],
      {
        "workflow": "castle"
      }
    ],
    [
      "castle-generate-query",
      "consumes",
      "contrastive-listing-pair",
      "description",
      [
        "r03",
        "r06"
      ]
    ],
    [
      "castle-generate-query",
      "produces",
      "synthetic-search-query",
      "description",
      [
        "r06",
        "r07"
      ]
    ],
    [
      "castle-generate-query",
      "produces",
      "castle-labeled-triplet",
      "description",
      [
        "r03",
        "r06",
        "s01"
      ],
      {
        "scope": "Preference supplies construction label; human relevance agreement was measured separately."
      }
    ],
    [
      "castle-generate-query",
      "uses",
      "castle-query-generation-controls",
      "description",
      [
        "r07"
      ],
      {
        "controls": "Template variation, few-shot seeds, and distinguishing attributes; vary length and phrasing to avoid collapse."
      }
    ],
    [
      "castle-generate-query",
      "uses",
      "search-query-seed",
      "description",
      [
        "r07"
      ],
      {
        "examples": "About 500 user research seeds."
      }
    ],
    [
      "castle",
      "uses",
      "virtual-judge",
      "description",
      [
        "r08"
      ],
      {
        "condition": "No contrastively grounded pair, including some new listings; label assigned directly by LLM."
      }
    ],
    [
      "castle-r",
      "implements",
      "castle",
      "description",
      [
        "r08"
      ],
      {
        "condition": "Real query traffic is available for seeds."
      }
    ],
    [
      "castle-distribution-eval",
      "compares",
      "inpars",
      "reported",
      [
        "r04",
        "r05",
        "r09"
      ],
      {
        "limitation": "Single-document generation and a separate judge add another error source."
      }
    ],
    [
      "castle-distribution-eval",
      "compares",
      "promptagator",
      "reported",
      [
        "r04",
        "r05",
        "r09",
        "r10"
      ],
      {
        "limitation": "Few-shot diversity does not ensure matching production distribution."
      }
    ],
    [
      "castle-distribution-eval",
      "evaluates",
      "synthetic-search-query",
      "reported",
      [
        "r09",
        "r10",
        "r15"
      ]
    ],
    [
      "castle-human-label-eval",
      "evaluates",
      "castle-labeled-triplet",
      "reported",
      [
        "r11",
        "r15"
      ],
      {
        "sample": "200 triplets, three independent domain reviewers",
        "scope": "Human validation outside the generation loop."
      }
    ],
    [
      "castle",
      "supports",
      "long-tail-search-intent",
      "reported",
      [
        "r08",
        "r12"
      ],
      {
        "mechanism": "Condition generation on particular listing characteristics even after organic traffic accumulates."
      }
    ],
    [
      "wendy-ran-wei",
      "proposes",
      "conversational-search",
      "forecast",
      [
        "r02",
        "r13"
      ],
      {
        "future_work": "Extend contrastive query generation to multi-turn refinements."
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 9.33,
        "unit": "KL",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "query-distribution-kl",
        "condition": "Lower end of prior baselines; Promptagator in reported comparison"
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 26.2,
        "unit": "KL",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "query-distribution-kl",
        "condition": "Upper end of prior baselines"
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 1.01,
        "unit": "KL",
        "datatype": "decimal"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "query-distribution-kl",
        "condition": "CASTLE overall field distribution relative to observed queries"
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 0.08,
        "unit": "KL",
        "datatype": "decimal"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "query-distribution-kl",
        "condition": "CASTLE attribute types"
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 0.09,
        "unit": "KL",
        "datatype": "decimal"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "query-distribution-kl",
        "condition": "Human survey seeds' attribute types"
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 2.48,
        "unit": "words",
        "datatype": "decimal"
      },
      "reported",
      [
        "r09"
      ],
      {
        "metric": "query-word-count-std",
        "condition": "CASTLE combined prompts"
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 2.49,
        "unit": "words",
        "datatype": "decimal"
      },
      "reported",
      [
        "r09"
      ],
      {
        "metric": "query-word-count-std",
        "condition": "Real users, typically concise 4–8 words"
      }
    ],
    [
      "castle-distribution-eval",
      "has_value",
      {
        "value": 0.99,
        "unit": "words",
        "datatype": "decimal"
      },
      "reported",
      [
        "r09"
      ],
      {
        "metric": "query-word-count-std",
        "condition": "Unseeded baseline"
      }
    ],
    [
      "castle-human-label-eval",
      "has_value",
      {
        "value": 91,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r11",
        "r15"
      ],
      {
        "metric": "human-label-agreement",
        "upper_bound": 93,
        "raters": 3,
        "sample_size": 200
      }
    ],
    [
      "castle-human-label-eval",
      "has_metric",
      "human-label-agreement",
      "reported",
      [
        "r11",
        "r15"
      ]
    ],
    [
      "castle-distribution-eval",
      "has_metric",
      "query-distribution-kl",
      "reported",
      [
        "r05",
        "r10"
      ]
    ],
    [
      "castle-distribution-eval",
      "has_metric",
      "query-word-count-std",
      "reported",
      [
        "r09"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification and source link."
    ],
    "r14": [
      "metadata",
      "Classification and source link."
    ],
    "s02": [
      "navigation",
      "Section outline and topic-index links."
    ],
    "s03": [
      "navigation",
      "Section outline and topic-index links."
    ],
    "s04": [
      "navigation",
      "Section outline and topic-index links."
    ],
    "s05": [
      "navigation",
      "Section outline and topic-index links."
    ],
    "s06": [
      "navigation",
      "Section outline and topic-index links."
    ]
  },
  "raw_sha256": "c512c542ade1a5e9d57cbef931aa57b7d841459e406d6104abc38da2ac07d81d",
  "summary_sha256": "0834e0e4cdfab248ba64703daae338ec43630bcc902926345229377b05835568"
}
-->
