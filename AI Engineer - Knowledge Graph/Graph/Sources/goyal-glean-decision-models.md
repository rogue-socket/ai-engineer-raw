---
type: kg-source
kg_id: goyal-glean-decision-models
document_key: "youtube:K5_ST-kMrvY"
raw_sha256: bf0c2b33e912843467baaf2a4e7fdabf23c3bf7ffed32f7f1082e7259a1592b6
summary_sha256: 20fa153b1573359ccb1ac4ccba67b5ec2e8e6104bc1c7c66e869cb4cced8baab
source_kind: talk
tags: ["kg/source", "source/talk", "topic/model-serving", "topic/evaluation"]
source_url: "https://youtu.be/K5_ST-kMrvY"
published: "2026-11-28"
---
# Stop Paying LLM Prices for Yes-or-No Answers

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Raw note]] · [[AI Engineer - Structured/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Structured note]]

[Published source](https://youtu.be/K5_ST-kMrvY)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/chinmay-goyal|Chinmay Goyal]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-decisions-talk|Stop Paying LLM Prices for Yes-or-No Answers]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-fe238251f78e
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean|Glean]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-assistant|Glean Assistant]] · reported · [[#Evidence r03|r03]] ^a-32c5619f2a51
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-decisions-talk|Stop Paying LLM Prices for Yes-or-No Answers]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-model-decision|Bounded model decision]] · definition · examples = ['query intent', 'candidate ranking', 'citation support', 'expert routing'] · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r19|r19]] [[#Evidence s01|s01]] ^a-e1ffd818ea46
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · recommendation · tested approaches = ['general LLM', 'base open model', 'self-hosted fine-tuned open model', 'Jev'] · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r16|r16]] ^a-59ebb6ee3aaf
- [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-model-decision|Bounded model decision]] · reported · product = TypeSafe Jev · tradeoff = Prompt changes can update the decision taxonomy without retraining for each taxonomy. · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence s01|s01]] ^a-c7d6bc9a42be
- [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-choice-probabilities|Jev option probability output]] · reported · [[#Evidence r06|r06]] [[#Evidence r13|r13]] ^a-6d75fc7fbfe7
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-assistant|Glean Assistant]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] · reported · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r19|r19]] ^a-d7edfd4deaff
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-query-classification-test|Glean query classification comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · reported · compared = ['base Llama', 'fine-tuned Llama'] · [[#Evidence r09|r09]] ^a-b64ae591f3a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-expert-routing-test|Glean expert routing comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · reported · result = Higher reported precision. Infrastructure work was necessary and deemed worth the latency gain. · [[#Evidence r10|r10]] [[#Evidence r17|r17]] ^a-aa693d03e22a
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-expert-routing-test|Glean expert routing comparison]] **benchmarked against** [[AI Engineer - Knowledge Graph/Graph/Entities/general-generative-llm|General-purpose generative LLM]] · reported · [[#Evidence r10|r10]] ^a-dc842483bc29
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · reported · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-d2be31975cd6
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **benchmarked against** [[AI Engineer - Knowledge Graph/Graph/Entities/general-generative-llm|General-purpose generative LLM]] · reported · constraint = Near-identical prompt, programmatic checks for output language and format. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-d9d815774535
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-adaptive-thresholds|Glean deployment-level thresholds]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-choice-probabilities|Jev option probability output]] · description · [[#Evidence r13|r13]] ^a-bdd725e38de7
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-citation-consistency-test|Glean citation support consistency comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/citation-support-judgment|Citation support judgment]] · reported · [[#Evidence r14|r14]] ^a-b96624a06907
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-citation-consistency-test|Glean citation support consistency comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · reported · baseline = Comparison judge such as Luna, as reported. · effect = Speaker describes faster and more repeatable internal iteration. · [[#Evidence r14|r14]] ^a-630b00f1cdc2
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-safety-recall-test|Glean first-stage safety classifier comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · reported · scope = First recall-heavy safety detection stage replacing earlier tenant-specific T4 classifiers. · [[#Evidence r15|r15]] ^a-0a6f6560ec9f
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-decisions-talk|Stop Paying LLM Prices for Yes-or-No Answers]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · recommendation · [[#Evidence r16|r16]] [[#Evidence r19|r19]] ^a-dda073e303a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-llm|Use general generation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/general-generative-llm|General-purpose generative LLM]] · recommendation · [[#Evidence r16|r16]] ^a-6d1bb556644f
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-classifier|Use task-trained classifier]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fine-tuned-bounded-classifier|Fine-tuned bounded classifier]] · recommendation · [[#Evidence r16|r16]] ^a-8a12bd51826c
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-decision-model|Use flexible decision model]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · recommendation · hybrid = Use general generation for companion tasks needing dynamic text. · [[#Evidence r16|r16]] ^a-0a14e16b8747
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-run-golden-eval|Run task-specific golden eval]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-874ccd3a0a8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-soak-internal|Run internal soak]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-58c37ebcb7bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-test-customer|Run customer-facing A/B test]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-3e151604a195
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-run-golden-eval|Run task-specific golden eval]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-soak-internal|Run internal soak]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-acf8827a7559
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-soak-internal|Run internal soak]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/glean-test-customer|Run customer-facing A/B test]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-6ef53660db07
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-outcome-enumeration|Check whether outcomes are enumerable]] · recommendation · [[#Evidence r16|r16]] ^a-906e83788ef1
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] · recommendation · [[#Evidence r16|r16]] ^a-82da5c30b27f
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-llm|Use general generation]] · recommendation · [[#Evidence r16|r16]] ^a-1eff9364d2ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-classifier|Use task-trained classifier]] · recommendation · [[#Evidence r16|r16]] ^a-41c99a0ae4dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-decision-model|Use flexible decision model]] · recommendation · [[#Evidence r16|r16]] ^a-49ff92ca2cbd
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-outcome-enumeration|Check whether outcomes are enumerable]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-llm|Use general generation]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Output cannot be enumerated. · [[#Evidence r16|r16]] ^a-f67fba4fc893
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-outcome-enumeration|Check whether outcomes are enumerable]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Output can be enumerated. · [[#Evidence r16|r16]] ^a-7b298f69262d
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-classifier|Use task-trained classifier]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Labels are stable and volume supports a trained classifier. · [[#Evidence r16|r16]] ^a-436aa67551f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-taxonomy-stability|Assess label stability and traffic]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-route-decision-model|Use flexible decision model]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goyal-model-selection|Goyal bounded-task model selection procedure]] · condition = Taxonomy changes frequently. · [[#Evidence r16|r16]] ^a-4710ab5457bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has value** 1500 people · reported · metric = approximate internal instance size · approximate = True · [[#Evidence r08|r08]] ^a-1e63965f65c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-rollout-workflow|Glean multi-phase model rollout]] **has value** 2 weeks · reported · metric = approximate soak duration · approximate = True · [[#Evidence r08|r08]] ^a-8347e600590f
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-query-classification-test|Glean query classification comparison]] **has value** 2 times baseline quality · reported · metric = query classification quality · baseline = base Llama · comparison = nearly · [[#Evidence r09|r09]] ^a-fc40de75f8d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-query-classification-test|Glean query classification comparison]] **has value** 90 percent of baseline quality · reported · metric = query classification quality · baseline = fine-tuned Llama · approximate = True · [[#Evidence r09|r09]] ^a-e2e5f1129538
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-expert-routing-test|Glean expert routing comparison]] **has value** 8 times lower latency · reported · metric = routing latency · baseline = general LLM · approximate = True · [[#Evidence r10|r10]] ^a-90406045044f
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 10 suggestion sources · reported · metric = number of sources · bound = lower · [[#Evidence r11|r11]] ^a-4f5d7ac13580
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 15 suggestion sources · reported · metric = number of sources · bound = upper · [[#Evidence r11|r11]] ^a-b5958869ff56
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 1.5 seconds · reported · metric = latency target · bound = lower · [[#Evidence r11|r11]] ^a-8b5b2f28dd11
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 2 seconds · reported · metric = latency target · bound = upper · [[#Evidence r11|r11]] ^a-7d78bde9069e
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 99.2 percent · reported · metric = requests meeting target · model = Jev · [[#Evidence r11|r11]] ^a-46dff9a742a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 90 percent · reported · metric = requests meeting target · model = general LLM · approximate = True · [[#Evidence r11|r11]] ^a-fe72ae86c38e
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 90 percent · reported · metric = valid output · model = general LLM · approximate = True · [[#Evidence r12|r12]] ^a-715da794a3ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-followup-ranker-test|Glean follow-up ranker comparison]] **has value** 0 invalid outputs · reported · metric = invalid output count · model = Jev · scope = Same guardrail test; total trial count unavailable in the vault passage. · [[#Evidence r12|r12]] ^a-d7821d49ef31
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-citation-consistency-test|Glean citation support consistency comparison]] **has value** 1 cases · reported · metric = divergent Jev judgments · [[#Evidence r14|r14]] ^a-afc1b008c05e
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-citation-consistency-test|Glean citation support consistency comparison]] **has value** 28 cases · reported · metric = sample size · bound = approximate lower · [[#Evidence r14|r14]] ^a-14d8045991f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-citation-consistency-test|Glean citation support consistency comparison]] **has value** 30 cases · reported · metric = sample size · bound = approximate upper · [[#Evidence r14|r14]] ^a-f1aa0af33e32
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-safety-recall-test|Glean first-stage safety classifier comparison]] **has value** 31.5 percent · reported · metric = safety recall · phase = previous per-tenant classifier · [[#Evidence r15|r15]] ^a-88e5aa30bb94
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-safety-recall-test|Glean first-stage safety classifier comparison]] **has value** 90.2 percent · reported · metric = safety recall · phase = Jev first-stage replacement · [[#Evidence r15|r15]] ^a-c4379d4a896a
- [[AI Engineer - Knowledge Graph/Graph/Entities/glean-safety-recall-test|Glean first-stage safety classifier comparison]] **has value** 50 percent · reported · metric = reported cost savings · comparison = more than · scope = Quoted floor; exact cost accounting not given. · [[#Evidence r15|r15]] ^a-0734c3a7e23a

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-fe238251f78e|a-fe238251f78e]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-fe238251f78e|a-fe238251f78e]] [[#^a-32c5619f2a51|a-32c5619f2a51]] [[#^a-e1ffd818ea46|a-e1ffd818ea46]] [[#^a-c7d6bc9a42be|a-c7d6bc9a42be]]
- r04 · Raw 11–11 · 1. The Core Argument: Bounded Decisions vs. Generation · [[#Evidence r04|evidence]] for [[#^a-e1ffd818ea46|a-e1ffd818ea46]]
- r05 · Raw 13–13 · 1. The Core Argument: Bounded Decisions vs. Generation · [[#Evidence r05|evidence]] for [[#^a-59ebb6ee3aaf|a-59ebb6ee3aaf]]
- r06 · Raw 15–15 · 1. The Core Argument: Bounded Decisions vs. Generation · [[#Evidence r06|evidence]] for [[#^a-59ebb6ee3aaf|a-59ebb6ee3aaf]] [[#^a-c7d6bc9a42be|a-c7d6bc9a42be]] [[#^a-6d75fc7fbfe7|a-6d75fc7fbfe7]]
- r07 · Raw 20–20 · 2. Engineering Setups: Multi-Phase Evaluation & Rollout · [[#Evidence r07|evidence]] for [[#^a-d7edfd4deaff|a-d7edfd4deaff]] [[#^a-874ccd3a0a8d|a-874ccd3a0a8d]] [[#^a-58c37ebcb7bc|a-58c37ebcb7bc]] [[#^a-3e151604a195|a-3e151604a195]] [[#^a-acf8827a7559|a-acf8827a7559]] [[#^a-6ef53660db07|a-6ef53660db07]]
- r08 · Raw 22–22 · 2. Engineering Setups: Multi-Phase Evaluation & Rollout · [[#Evidence r08|evidence]] for [[#^a-d7edfd4deaff|a-d7edfd4deaff]] [[#^a-874ccd3a0a8d|a-874ccd3a0a8d]] [[#^a-58c37ebcb7bc|a-58c37ebcb7bc]] [[#^a-3e151604a195|a-3e151604a195]] [[#^a-acf8827a7559|a-acf8827a7559]] [[#^a-6ef53660db07|a-6ef53660db07]] [[#^a-1e63965f65c6|a-1e63965f65c6]] [[#^a-8347e600590f|a-8347e600590f]]
- r09 · Raw 27–27 · 3. Case Studies: Where Jev Replaced LLMs in Production · [[#Evidence r09|evidence]] for [[#^a-b64ae591f3a7|a-b64ae591f3a7]] [[#^a-fc40de75f8d2|a-fc40de75f8d2]] [[#^a-e2e5f1129538|a-e2e5f1129538]]
- r10 · Raw 29–29 · 3. Case Studies: Where Jev Replaced LLMs in Production · [[#Evidence r10|evidence]] for [[#^a-aa693d03e22a|a-aa693d03e22a]] [[#^a-dc842483bc29|a-dc842483bc29]] [[#^a-90406045044f|a-90406045044f]]
- r11 · Raw 31–31 · 3. Case Studies: Where Jev Replaced LLMs in Production · [[#Evidence r11|evidence]] for [[#^a-d2be31975cd6|a-d2be31975cd6]] [[#^a-d9d815774535|a-d9d815774535]] [[#^a-4f5d7ac13580|a-4f5d7ac13580]] [[#^a-b5958869ff56|a-b5958869ff56]] [[#^a-8b5b2f28dd11|a-8b5b2f28dd11]] [[#^a-7d78bde9069e|a-7d78bde9069e]] [[#^a-46dff9a742a5|a-46dff9a742a5]] [[#^a-fe72ae86c38e|a-fe72ae86c38e]]
- r12 · Raw 33–33 · 3. Case Studies: Where Jev Replaced LLMs in Production · [[#Evidence r12|evidence]] for [[#^a-d2be31975cd6|a-d2be31975cd6]] [[#^a-d9d815774535|a-d9d815774535]] [[#^a-715da794a3ce|a-715da794a3ce]] [[#^a-d7821d49ef31|a-d7821d49ef31]]
- r13 · Raw 35–35 · 3. Case Studies: Where Jev Replaced LLMs in Production · [[#Evidence r13|evidence]] for [[#^a-6d75fc7fbfe7|a-6d75fc7fbfe7]] [[#^a-bdd725e38de7|a-bdd725e38de7]]
- r14 · Raw 37–37 · 3. Case Studies: Where Jev Replaced LLMs in Production · [[#Evidence r14|evidence]] for [[#^a-b96624a06907|a-b96624a06907]] [[#^a-630b00f1cdc2|a-630b00f1cdc2]] [[#^a-afc1b008c05e|a-afc1b008c05e]] [[#^a-14d8045991f9|a-14d8045991f9]] [[#^a-f1aa0af33e32|a-f1aa0af33e32]]
- r15 · Raw 39–39 · 3. Case Studies: Where Jev Replaced LLMs in Production · [[#Evidence r15|evidence]] for [[#^a-0a6f6560ec9f|a-0a6f6560ec9f]] [[#^a-88e5aa30bb94|a-88e5aa30bb94]] [[#^a-c4379d4a896a|a-c4379d4a896a]] [[#^a-0734c3a7e23a|a-0734c3a7e23a]]
- r16 · Raw 44–44 · 4. Engineering Implications & When to Use a Decision Model · [[#Evidence r16|evidence]] for [[#^a-59ebb6ee3aaf|a-59ebb6ee3aaf]] [[#^a-dda073e303a3|a-dda073e303a3]] [[#^a-6d1bb556644f|a-6d1bb556644f]] [[#^a-8a12bd51826c|a-8a12bd51826c]] [[#^a-0a14e16b8747|a-0a14e16b8747]] [[#^a-906e83788ef1|a-906e83788ef1]] [[#^a-82da5c30b27f|a-82da5c30b27f]] [[#^a-1eff9364d2ee|a-1eff9364d2ee]] [[#^a-41c99a0ae4dc|a-41c99a0ae4dc]] [[#^a-49ff92ca2cbd|a-49ff92ca2cbd]] [[#^a-f67fba4fc893|a-f67fba4fc893]] [[#^a-7b298f69262d|a-7b298f69262d]] [[#^a-436aa67551f4|a-436aa67551f4]] [[#^a-4710ab5457bd|a-4710ab5457bd]]
- r17 · Raw 46–46 · 4. Engineering Implications & When to Use a Decision Model · [[#Evidence r17|evidence]] for [[#^a-aa693d03e22a|a-aa693d03e22a]]
- r18 · Raw 49–49 · 4. Engineering Implications & When to Use a Decision Model · metadata · Vault classification and direct source link.
- r19 · Raw 51–51 · 4. Engineering Implications & When to Use a Decision Model · [[#Evidence r19|evidence]] for [[#^a-e1ffd818ea46|a-e1ffd818ea46]] [[#^a-d7edfd4deaff|a-d7edfd4deaff]] [[#^a-dda073e303a3|a-dda073e303a3]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-e1ffd818ea46|a-e1ffd818ea46]] [[#^a-c7d6bc9a42be|a-c7d6bc9a42be]]
- s02 · Structured 17–17 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 24–24 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean** (`[https://youtu.be/K5_ST-kMrvY](https://youtu.be/K5_ST-kMrvY)`), published on **2026-11-28** by **AI Engineer** (~15m 45s), focusing on engineering setups, evaluation/rollout rigor, harnesses/guardrails, and how teams can use AI (and when to avoid LLMs) for bounded, production decision problems.

### Evidence r03

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · High-Level Overview · lines 7–7

> **Chinmay Goyal**, a software engineer on the product engineering side of **Glean Assistant**, argues that most steps inside an AI product aren't generation problems at all—they're **bounded decisions** (query intent classification, ranking a suggestion out of *n* options, validating a citation, routing to the right expert) that teams have been paying full LLM cost and latency to answer [​[00:35](https://youtu.be/K5_ST-kMrvY?t=35)], [​[00:43](https://youtu.be/K5_ST-kMrvY?t=43)], [​[01:01](https://youtu.be/K5_ST-kMrvY?t=61)]. He walks through how Glean moved several of these steps onto **Jev**, TypeSafe's decision model—a middle ground between general-purpose LLMs and fine-tuned classifiers—and shares the resulting metrics across five production use cases, closing with a simple decision rule for when a decision model (vs. an LLM or a fine-tuned classifier) is the right tool [​[01:07](https://youtu.be/K5_ST-kMrvY?t=67)], [​[14:45](https://youtu.be/K5_ST-kMrvY?t=885)].

### Evidence r04

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 1. The Core Argument: Bounded Decisions vs. Generation · lines 11–11

> - **Most AI product steps are classification, not generation:** Intent classification, ranking, citation validity checks, and expert/model routing are all bounded-output problems, yet teams default to paying for a full generative LLM call to answer them [​[00:35](https://youtu.be/K5_ST-kMrvY?t=35)], [​[00:51](https://youtu.be/K5_ST-kMrvY?t=51)].

### Evidence r05

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 1. The Core Argument: Bounded Decisions vs. Generation · lines 13–13

> - **Four approaches compared:** general-purpose LLM, an open model (e.g., Llama-class), that open model fine-tuned on Glean's own compute, or Jev—each with different cost/latency/maintenance trade-offs [​[01:21](https://youtu.be/K5_ST-kMrvY?t=81)], [​[01:34](https://youtu.be/K5_ST-kMrvY?t=94)].

### Evidence r06

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 1. The Core Argument: Bounded Decisions vs. Generation · lines 15–15

> - **Why Jev specifically:** A general LLM incurs heavy cost/latency and free-form text risk; a fine-tuned classifier needs data collection, retraining on every taxonomy change, and hosting/inference overhead. Jev needs no training, produces no free-text output, and can absorb a changing decision taxonomy via a prompt change alone [​[01:41](https://youtu.be/K5_ST-kMrvY?t=101)], [​[01:48](https://youtu.be/K5_ST-kMrvY?t=108)], [​[01:56](https://youtu.be/K5_ST-kMrvY?t=116)].

### Evidence r07

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 2. Engineering Setups: Multi-Phase Evaluation & Rollout · lines 20–20

> - **Golden eval sets for every intelligence surface:** Because Glean serves a large customer base, any place with generative AI or "intelligence" gets a dedicated golden eval set before a change ships [​[02:39](https://youtu.be/K5_ST-kMrvY?t=159)], [​[02:46](https://youtu.be/K5_ST-kMrvY?t=166)].

### Evidence r08

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 2. Engineering Setups: Multi-Phase Evaluation & Rollout · lines 22–22

> - **Internal soak before customer A/B:** Changes are soaked inside Glean's own ~1,500-person internal instance for a couple of weeks with an active feedback loop, and only then rolled into customer-facing A/B testing [​[02:53](https://youtu.be/K5_ST-kMrvY?t=173)], [​[03:10](https://youtu.be/K5_ST-kMrvY?t=190)].

### Evidence r09

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 3. Case Studies: Where Jev Replaced LLMs in Production · lines 27–27

> - **Query classification:** Tested open-source Llama, Jev, and a fine-tuned Llama side by side on the same test bed. Jev nearly doubled a base Llama model's output quality and reached ~90% of fine-tuned-model quality with no training pipeline at all [​[03:50](https://youtu.be/K5_ST-kMrvY?t=230)], [​[04:01](https://youtu.be/K5_ST-kMrvY?t=241)], [​[04:08](https://youtu.be/K5_ST-kMrvY?t=248)].

### Evidence r10

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 3. Case Studies: Where Jev Replaced LLMs in Production · lines 29–29

> - **Expert routing at ~8x lower latency:** Routing a user query to the best-fit expert previously used a general LLM; switching to Jev gave significantly higher precision and an ~8x latency reduction, justifying the infrastructure rework it required [​[04:45](https://youtu.be/K5_ST-kMrvY?t=285)], [​[05:08](https://youtu.be/K5_ST-kMrvY?t=308)], [​[05:18](https://youtu.be/K5_ST-kMrvY?t=318)].

### Evidence r11

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 3. Case Studies: Where Jev Replaced LLMs in Production · lines 31–31

> - **Ranking follow-up suggestions ("Q") within a hard time budget:** 10–15 independent sources generate natural-language follow-up suggestions; a ranker must pick the best one inside a strict 1.5–2s latency budget to stay "snappy." Jev hit the time budget in **99.2%** of cases versus ~90% for a general LLM, directly increasing user engagement [​[06:10](https://youtu.be/K5_ST-kMrvY?t=370)], [​[06:53](https://youtu.be/K5_ST-kMrvY?t=413)], [​[07:17](https://youtu.be/K5_ST-kMrvY?t=437)], [​[07:34](https://youtu.be/K5_ST-kMrvY?t=454)].

### Evidence r12

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 3. Case Studies: Where Jev Replaced LLMs in Production · lines 33–33

> - **Zero invalid outputs:** Against Glean's own programmatic guardrail checks (wrong language, malformed output, etc.), the general LLM produced a valid suggestion ~90% of the time; Jev produced **zero** invalid cases in the same test, using a near-identical prompt to keep the comparison fair [​[07:58](https://youtu.be/K5_ST-kMrvY?t=478)], [​[08:14](https://youtu.be/K5_ST-kMrvY?t=494)], [​[08:30](https://youtu.be/K5_ST-kMrvY?t=510)], [​[08:38](https://youtu.be/K5_ST-kMrvY?t=518)].

### Evidence r13

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 3. Case Studies: Where Jev Replaced LLMs in Production · lines 35–35

> - **Self-tuning thresholds:** Because Jev returns calibrated probabilities over options rather than a binary yes/no, Glean built a self-learning system that tunes acceptance thresholds per customer deployment based on that customer's usage patterns, instead of shipping one generic threshold for everyone [​[08:53](https://youtu.be/K5_ST-kMrvY?t=533)], [​[09:13](https://youtu.be/K5_ST-kMrvY?t=553)], [​[09:30](https://youtu.be/K5_ST-kMrvY?t=570)].

### Evidence r14

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 3. Case Studies: Where Jev Replaced LLMs in Production · lines 37–37

> - **Consistent LLM-as-judge for citation checks:** Glean's eval pipeline checks whether a cited document really supports a claim—normally an LLM-as-judge task repeated multiple times to account for response variance. Jev gave better latency/cost *and* much higher run-to-run consistency (only 1 divergent result across ~28–30 cases versus a comparison judge like Luna), which compounds: more consistent, faster judging lets ~300–500 engineers iterate and ship features several times faster, turning a linear quality gain into an exponential product improvement [​[10:16](https://youtu.be/K5_ST-kMrvY?t=616)], [​[11:11](https://youtu.be/K5_ST-kMrvY?t=671)], [​[11:34](https://youtu.be/K5_ST-kMrvY?t=694)], [​[12:10](https://youtu.be/K5_ST-kMrvY?t=730)].

### Evidence r15

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 3. Case Studies: Where Jev Replaced LLMs in Production · lines 39–39

> - **Security-classifier recall from 31.5% to 90.2%:** Glean previously hosted a per-customer "virtue" (safety) classifier on T4 GPUs for every single-tenant deployment—an expensive, engineer-heavy maintenance burden across hundreds/thousands of customer instances. Replacing the recall-heavy first phase of that pipeline with Jev lifted recall from **31.5% to 90.2%** while cutting both compute cost and the multiple full-time engineers previously needed to maintain those classifiers (savings "far more than 50%") [​[13:16](https://youtu.be/K5_ST-kMrvY?t=796)], [​[13:46](https://youtu.be/K5_ST-kMrvY?t=826)], [​[13:53](https://youtu.be/K5_ST-kMrvY?t=833)], [​[14:14](https://youtu.be/K5_ST-kMrvY?t=854)].

### Evidence r16

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 4. Engineering Implications & When to Use a Decision Model · lines 44–44

> - **A simple decision rule:** Can the output be enumerated in advance? If **no**, treat it as a free-form generative problem and use an LLM. If **yes**, ask whether labels are stable and volume is high—if labels are genuinely stable (rare in practice), fine-tuning a model is viable; if labels change frequently (the more common case), use a decision model like Jev instead. For cases needing dynamic text, hybrid approaches (Jev plus a free-form LLM) are reasonable [​[14:45](https://youtu.be/K5_ST-kMrvY?t=885)], [​[14:54](https://youtu.be/K5_ST-kMrvY?t=894)], [​[15:03](https://youtu.be/K5_ST-kMrvY?t=903)], [​[15:19](https://youtu.be/K5_ST-kMrvY?t=919)], [​[15:31](https://youtu.be/K5_ST-kMrvY?t=931)].

### Evidence r17

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 4. Engineering Implications & When to Use a Decision Model · lines 46–46

> - **Complexity is sometimes worth it:** Glean explicitly favors simple systems, but calls out expert routing as one of the rare places where the infrastructure rework needed to integrate Jev was worth the latency win it bought [​[05:27](https://youtu.be/K5_ST-kMrvY?t=327)], [​[05:37](https://youtu.be/K5_ST-kMrvY?t=337)].

### Evidence r19

[[AI Engineer - Raw/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · 4. Engineering Implications & When to Use a Decision Model · lines 51–51

> This video directly covers Chinmay Goyal's case for replacing LLM calls with a decision model (Jev) on bounded classification/ranking/routing/validation steps inside Glean Assistant, the evaluation rollout process behind those changes, and a concrete rule for choosing between LLMs, fine-tuned classifiers, and decision models.

### Evidence s01

[[AI Engineer - Structured/Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean|Source note]] · Overview · lines 13–13

> **Chinmay Goyal**, a software engineer on the product engineering side of **Glean Assistant**, argues that most steps inside an AI product aren't generation problems at all—they're **bounded decisions** (query intent classification, ranking a suggestion out of *n* options, validating a citation, routing to the right expert) that teams have been paying full LLM cost and latency to answer [​[00:35](https://youtu.be/K5_ST-kMrvY?t=35)], [​[00:43](https://youtu.be/K5_ST-kMrvY?t=43)], [​[01:01](https://youtu.be/K5_ST-kMrvY?t=61)]. He walks through how Glean moved several of these steps onto **Jev**, TypeSafe's decision model—a middle ground between general-purpose LLMs and fine-tuned classifiers—and shares the resulting metrics across five production use cases, closing with a simple decision rule for when a decision model (vs. an LLM or a fine-tuned classifier) is the right tool [​[01:07](https://youtu.be/K5_ST-kMrvY?t=67)], [​[14:45](https://youtu.be/K5_ST-kMrvY?t=885)].

<!-- kg-data
{
  "id": "goyal-glean-decision-models",
  "raw": "Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean.md",
  "title": "Stop Paying LLM Prices for Yes-or-No Answers",
  "source_kind": "talk",
  "url": "https://youtu.be/K5_ST-kMrvY",
  "published": "2026-11-28",
  "entities": {
    "chinmay-goyal": [
      "Chinmay Goyal",
      "person",
      "Glean product engineer presenting decision-model comparisons."
    ],
    "glean": [
      "Glean",
      "organization",
      "Organization operating Glean Assistant and reporting bounded-decision experiments."
    ],
    "glean-assistant": [
      "Glean Assistant",
      "implementation",
      "Product with classification, candidate ranking, routing and grounding checks."
    ],
    "goyal-decisions-talk": [
      "Stop Paying LLM Prices for Yes-or-No Answers",
      "artifact",
      "Goyal talk about choosing models for bounded decisions and evaluating replacements."
    ],
    "bounded-model-decision": [
      "Bounded model decision",
      "task",
      "Decision for which candidate outputs or labels can be enumerated before inference."
    ],
    "fine-tuned-bounded-classifier": [
      "Fine-tuned bounded classifier",
      "model",
      "Task-trained classifier for high-volume stable labels."
    ],
    "general-generative-llm": [
      "General-purpose generative LLM",
      "model",
      "Open-ended generative model used when an output cannot be listed ahead of time."
    ],
    "jev-choice-probabilities": [
      "Jev option probability output",
      "artifact",
      "Probabilities over predefined outcomes without generating free-form text."
    ],
    "glean-rollout-workflow": [
      "Glean multi-phase model rollout",
      "process",
      "Use a golden evaluation, internal usage and feedback, and customer-facing A/B before broad deployment."
    ],
    "glean-run-golden-eval": [
      "Run task-specific golden eval",
      "step",
      "Test the intelligence change with its dedicated evaluation set."
    ],
    "glean-soak-internal": [
      "Run internal soak",
      "step",
      "Release to the internal environment and collect active feedback."
    ],
    "glean-test-customer": [
      "Run customer-facing A/B test",
      "step",
      "Compare configurations with externally deployed traffic after internal validation."
    ],
    "glean-query-classification-test": [
      "Glean query classification comparison",
      "experiment",
      "Side-by-side classification from base Llama, fine-tuned Llama and Jev."
    ],
    "glean-expert-routing-test": [
      "Glean expert routing comparison",
      "experiment",
      "Replace general LLM-based expert selection with Jev and measure speed and precision."
    ],
    "glean-followup-ranker-test": [
      "Glean follow-up ranker comparison",
      "experiment",
      "Ranking generated suggestions under an explicit latency budget and output checks."
    ],
    "glean-adaptive-thresholds": [
      "Glean deployment-level thresholds",
      "method",
      "Adjust confidence acceptance using Jev choice probabilities and deployment-specific usage."
    ],
    "citation-support-judgment": [
      "Citation support judgment",
      "task",
      "Determine whether an attributed source document supports the claim."
    ],
    "glean-citation-consistency-test": [
      "Glean citation support consistency comparison",
      "experiment",
      "Repeated binary citation validation with a general judge and Jev."
    ],
    "glean-safety-recall-test": [
      "Glean first-stage safety classifier comparison",
      "experiment",
      "Compare previous per-tenant safety classifier with Jev on the first recall-focused stage."
    ],
    "goyal-model-selection": [
      "Goyal bounded-task model selection procedure",
      "process",
      "Choose an open-ended language model, fine-tuned classifier or decision model according to output form, taxonomy and volume."
    ],
    "goyal-outcome-enumeration": [
      "Check whether outcomes are enumerable",
      "step",
      "Determine if the task can be reduced to named alternatives."
    ],
    "goyal-taxonomy-stability": [
      "Assess label stability and traffic",
      "step",
      "Check whether labels change and whether training or hosting investment pays off."
    ],
    "goyal-route-llm": [
      "Use general generation",
      "step",
      "Route open-ended text production to a general model."
    ],
    "goyal-route-classifier": [
      "Use task-trained classifier",
      "step",
      "Use an existing or custom classifier for stable labels and enough traffic."
    ],
    "goyal-route-decision-model": [
      "Use flexible decision model",
      "step",
      "Constrain output to named alternatives while allowing taxonomy updates through instructions."
    ]
  },
  "claims": [
    [
      "chinmay-goyal",
      "author_of",
      "goyal-decisions-talk",
      "reported",
      [
        "r02",
        "r03"
      ]
    ],
    [
      "glean",
      "uses",
      "glean-assistant",
      "reported",
      [
        "r03"
      ]
    ],
    [
      "goyal-decisions-talk",
      "proposes",
      "bounded-model-decision",
      "definition",
      [
        "r03",
        "r04",
        "r19",
        "s01"
      ],
      {
        "examples": [
          "query intent",
          "candidate ranking",
          "citation support",
          "expert routing"
        ]
      }
    ],
    [
      "goyal-model-selection",
      "applies",
      "model-capability-routing",
      "recommendation",
      [
        "r05",
        "r06",
        "r16"
      ],
      {
        "tested_approaches": [
          "general LLM",
          "base open model",
          "self-hosted fine-tuned open model",
          "Jev"
        ]
      }
    ],
    [
      "jev-decision-model",
      "addresses",
      "bounded-model-decision",
      "reported",
      [
        "r03",
        "r06",
        "s01"
      ],
      {
        "product": "TypeSafe Jev",
        "tradeoff": "Prompt changes can update the decision taxonomy without retraining for each taxonomy."
      }
    ],
    [
      "jev-decision-model",
      "produces",
      "jev-choice-probabilities",
      "reported",
      [
        "r06",
        "r13"
      ]
    ],
    [
      "glean-assistant",
      "uses",
      "glean-rollout-workflow",
      "reported",
      [
        "r07",
        "r08",
        "r19"
      ]
    ],
    [
      "glean-query-classification-test",
      "evaluates",
      "jev-decision-model",
      "reported",
      [
        "r09"
      ],
      {
        "compared": [
          "base Llama",
          "fine-tuned Llama"
        ]
      }
    ],
    [
      "glean-expert-routing-test",
      "evaluates",
      "jev-decision-model",
      "reported",
      [
        "r10",
        "r17"
      ],
      {
        "result": "Higher reported precision. Infrastructure work was necessary and deemed worth the latency gain."
      }
    ],
    [
      "glean-expert-routing-test",
      "benchmarked_against",
      "general-generative-llm",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "glean-followup-ranker-test",
      "evaluates",
      "jev-decision-model",
      "reported",
      [
        "r11",
        "r12"
      ]
    ],
    [
      "glean-followup-ranker-test",
      "benchmarked_against",
      "general-generative-llm",
      "reported",
      [
        "r11",
        "r12"
      ],
      {
        "constraint": "Near-identical prompt, programmatic checks for output language and format."
      }
    ],
    [
      "glean-adaptive-thresholds",
      "consumes",
      "jev-choice-probabilities",
      "description",
      [
        "r13"
      ]
    ],
    [
      "glean-citation-consistency-test",
      "evaluates",
      "citation-support-judgment",
      "reported",
      [
        "r14"
      ]
    ],
    [
      "glean-citation-consistency-test",
      "uses",
      "jev-decision-model",
      "reported",
      [
        "r14"
      ],
      {
        "baseline": "Comparison judge such as Luna, as reported.",
        "effect": "Speaker describes faster and more repeatable internal iteration."
      }
    ],
    [
      "glean-safety-recall-test",
      "evaluates",
      "jev-decision-model",
      "reported",
      [
        "r15"
      ],
      {
        "scope": "First recall-heavy safety detection stage replacing earlier tenant-specific T4 classifiers."
      }
    ],
    [
      "goyal-decisions-talk",
      "proposes",
      "goyal-model-selection",
      "recommendation",
      [
        "r16",
        "r19"
      ]
    ],
    [
      "goyal-route-llm",
      "uses",
      "general-generative-llm",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "goyal-route-classifier",
      "uses",
      "fine-tuned-bounded-classifier",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "goyal-route-decision-model",
      "uses",
      "jev-decision-model",
      "recommendation",
      [
        "r16"
      ],
      {
        "hybrid": "Use general generation for companion tasks needing dynamic text."
      }
    ],
    [
      "glean-rollout-workflow",
      "has_step",
      "glean-run-golden-eval",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "glean-rollout-workflow",
      "has_step",
      "glean-soak-internal",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "glean-rollout-workflow",
      "has_step",
      "glean-test-customer",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "glean-run-golden-eval",
      "precedes",
      "glean-soak-internal",
      "description",
      [
        "r07",
        "r08"
      ],
      {
        "workflow": "glean-rollout-workflow"
      }
    ],
    [
      "glean-soak-internal",
      "precedes",
      "glean-test-customer",
      "description",
      [
        "r07",
        "r08"
      ],
      {
        "workflow": "glean-rollout-workflow"
      }
    ],
    [
      "goyal-model-selection",
      "has_step",
      "goyal-outcome-enumeration",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "goyal-model-selection",
      "has_step",
      "goyal-taxonomy-stability",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "goyal-model-selection",
      "has_step",
      "goyal-route-llm",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "goyal-model-selection",
      "has_step",
      "goyal-route-classifier",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "goyal-model-selection",
      "has_step",
      "goyal-route-decision-model",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "goyal-outcome-enumeration",
      "branches_to",
      "goyal-route-llm",
      "recommendation",
      [
        "r16"
      ],
      {
        "workflow": "goyal-model-selection",
        "condition": "Output cannot be enumerated."
      }
    ],
    [
      "goyal-outcome-enumeration",
      "branches_to",
      "goyal-taxonomy-stability",
      "recommendation",
      [
        "r16"
      ],
      {
        "workflow": "goyal-model-selection",
        "condition": "Output can be enumerated."
      }
    ],
    [
      "goyal-taxonomy-stability",
      "branches_to",
      "goyal-route-classifier",
      "recommendation",
      [
        "r16"
      ],
      {
        "workflow": "goyal-model-selection",
        "condition": "Labels are stable and volume supports a trained classifier."
      }
    ],
    [
      "goyal-taxonomy-stability",
      "branches_to",
      "goyal-route-decision-model",
      "recommendation",
      [
        "r16"
      ],
      {
        "workflow": "goyal-model-selection",
        "condition": "Taxonomy changes frequently."
      }
    ],
    [
      "glean-rollout-workflow",
      "has_value",
      {
        "value": 1500,
        "unit": "people",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "approximate internal instance size",
        "approximate": true
      }
    ],
    [
      "glean-rollout-workflow",
      "has_value",
      {
        "value": 2,
        "unit": "weeks",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "approximate soak duration",
        "approximate": true
      }
    ],
    [
      "glean-query-classification-test",
      "has_value",
      {
        "value": 2,
        "unit": "times baseline quality",
        "datatype": "integer"
      },
      "reported",
      [
        "r09"
      ],
      {
        "metric": "query classification quality",
        "baseline": "base Llama",
        "comparison": "nearly"
      }
    ],
    [
      "glean-query-classification-test",
      "has_value",
      {
        "value": 90,
        "unit": "percent of baseline quality",
        "datatype": "integer"
      },
      "reported",
      [
        "r09"
      ],
      {
        "metric": "query classification quality",
        "baseline": "fine-tuned Llama",
        "approximate": true
      }
    ],
    [
      "glean-expert-routing-test",
      "has_value",
      {
        "value": 8,
        "unit": "times lower latency",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "routing latency",
        "baseline": "general LLM",
        "approximate": true
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 10,
        "unit": "suggestion sources",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "number of sources",
        "bound": "lower"
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 15,
        "unit": "suggestion sources",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "number of sources",
        "bound": "upper"
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 1.5,
        "unit": "seconds",
        "datatype": "decimal"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "latency target",
        "bound": "lower"
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 2,
        "unit": "seconds",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "latency target",
        "bound": "upper"
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 99.2,
        "unit": "percent",
        "datatype": "decimal"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "requests meeting target",
        "model": "Jev"
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 90,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "requests meeting target",
        "model": "general LLM",
        "approximate": true
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 90,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "valid output",
        "model": "general LLM",
        "approximate": true
      }
    ],
    [
      "glean-followup-ranker-test",
      "has_value",
      {
        "value": 0,
        "unit": "invalid outputs",
        "datatype": "integer"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "invalid output count",
        "model": "Jev",
        "scope": "Same guardrail test; total trial count unavailable in the vault passage."
      }
    ],
    [
      "glean-citation-consistency-test",
      "has_value",
      {
        "value": 1,
        "unit": "cases",
        "datatype": "integer"
      },
      "reported",
      [
        "r14"
      ],
      {
        "metric": "divergent Jev judgments"
      }
    ],
    [
      "glean-citation-consistency-test",
      "has_value",
      {
        "value": 28,
        "unit": "cases",
        "datatype": "integer"
      },
      "reported",
      [
        "r14"
      ],
      {
        "metric": "sample size",
        "bound": "approximate lower"
      }
    ],
    [
      "glean-citation-consistency-test",
      "has_value",
      {
        "value": 30,
        "unit": "cases",
        "datatype": "integer"
      },
      "reported",
      [
        "r14"
      ],
      {
        "metric": "sample size",
        "bound": "approximate upper"
      }
    ],
    [
      "glean-safety-recall-test",
      "has_value",
      {
        "value": 31.5,
        "unit": "percent",
        "datatype": "decimal"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "safety recall",
        "phase": "previous per-tenant classifier"
      }
    ],
    [
      "glean-safety-recall-test",
      "has_value",
      {
        "value": 90.2,
        "unit": "percent",
        "datatype": "decimal"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "safety recall",
        "phase": "Jev first-stage replacement"
      }
    ],
    [
      "glean-safety-recall-test",
      "has_value",
      {
        "value": 50,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "reported cost savings",
        "comparison": "more than",
        "scope": "Quoted floor; exact cost accounting not given."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r18": [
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
    ]
  },
  "raw_sha256": "bf0c2b33e912843467baaf2a4e7fdabf23c3bf7ffed32f7f1082e7259a1592b6",
  "summary_sha256": "20fa153b1573359ccb1ac4ccba67b5ec2e8e6104bc1c7c66e869cb4cced8baab"
}
-->
