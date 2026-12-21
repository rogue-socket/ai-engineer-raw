---
type: kg-source
kg_id: pinterest-activity-to-intent
document_key: "medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626"
raw_sha256: fd75ea8f4e2cf658c6417a6667168081070657cd56c24221440a1d69083d0fac
summary_sha256: 1b9dc5d05a144f7ceb6d8301750dc13ccbc472d6ce51c16638f0c5b2c6a726f8
source_kind: article
tags: ["kg/source", "source/article", "topic/search-recommendations", "topic/post-training", "topic/model-serving"]
source_url: "https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626"
published: "2026-10-09"
---
# From Activity to Intent

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Raw note]] · [[AI Engineer - Structured/From Activity to Intent — Pinterest Engineering|Structured note]]

[Published source](https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest|Pinterest]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-8c67da01e282
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] · reported · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence r22|r22]] [[#Evidence s01|s01]] ^a-3d6e4b580c80
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] · definition · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence s01|s01]] ^a-038df6e796d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-user-journey|Pinterest user journey]] · definition · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-e790ce6ac985
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-fragmentation|Journey fragmentation]] · observation · examples = Kitchen-remodel aspects split across labels, overly generic cluster names, and incidental event noise. · [[#Evidence r05|r05]] ^a-0de30e30af66
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-notifications-test|Legacy journey vs interest notification evaluation]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · reported · baseline = Interest-based notifications. · [[#Evidence r04|r04]] ^a-0c0c496c88dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-model|Pinterest Qwen3 journey student]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · description · [[#Evidence r03|r03]] [[#Evidence r10|r10]] ^a-973fb875a910
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-model|Pinterest Qwen3 journey student]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] · description · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-9184898dd0a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-activity-log|Pinterest chronological activity log]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-158bda8d22d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-prompt|Pinterest journey policy prompt]] · description · input design = Date/action groups, explicit action strength, dislikes, and compressed formatting. · parameters = Temperature zero and reasoning tokens disabled. · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-0d617dda384d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-prompt|Pinterest journey policy prompt]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] · description · scope = Treat prompt edits as reviewed production launches. Include diversity, negative signals, and tag-noise guidance. · [[#Evidence r08|r08]] ^a-e427babe2ad8
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-model|Pinterest Qwen3 journey student]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-training-pairs|Pinterest synthetic journey supervision]] · reported · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-db8d0c776f69
- [[AI Engineer - Knowledge Graph/Graph/Entities/distillation|Distillation]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-training-pairs|Pinterest synthetic journey supervision]] · reported · [[#Evidence r09|r09]] ^a-f0f00b3f3120
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-student-selection|Pinterest Qwen3 journey student selection]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/lora|Low-rank adaptation]] · reported · method = Supervised fine-tuning with LoRA across 0.6B, 1.7B, 4B, 8B Qwen3 sizes. · finding = Early examples gave larger gains. Diverse consolidation and multilingual cases mattered more than repetition. · [[#Evidence r10|r10]] ^a-dcc4f8304e70
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-student-selection|Pinterest Qwen3 journey student selection]] **selects** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-model|Pinterest Qwen3 journey student]] · reported · [[#Evidence r10|r10]] ^a-d5779b064df3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/nvidia-dynamo|NVIDIA Dynamo]] · description · [[#Evidence r11|r11]] ^a-5735e1555575
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/vllm|vLLM]] · description · environment = L40S GPUs. PagedAttention, continuous batching, KV-aware routing, prefix caching, and chunked prefill reuse a stable prompt. · [[#Evidence r11|r11]] ^a-21729721fc9c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-production-metrics|Pinterest online journey serving measurements]] · reported · [[#Evidence r11|r11]] ^a-4cfdfe706915
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-refresh-policy|Journey refresh cadence policy]] · reported · [[#Evidence r12|r12]] ^a-d6a75f828ce9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-decode-gate|Pinterest journey decode gate]] · description · valid empty list = True · persist partial = False · on failed decode = retry · [[#Evidence r13|r13]] ^a-c576a01d74e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-privacy-policy|Pinterest journey data and output safety policy]] · description · scope = Block sensitive-trait inference, bucket ages, filter terms at both ends, exclude under-18 EEA, Swiss and UK users. · [[#Evidence r13|r13]] ^a-0deca0adfddf
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-same-user-inspection|Pinterest same-user journey inspection]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · reported · [[#Evidence r14|r14]] ^a-1651e722ee2f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-same-user-inspection|Pinterest same-user journey inspection]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] · reported · failure examples = Over-generalization and too few outputs. · [[#Evidence r14|r14]] ^a-e2cf9f2157eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-rubric|Pinterest supported journey evaluation rubric]] · reported · scope = Independent evaluation prioritizes whether the activity log supports the label. · [[#Evidence r15|r15]] ^a-495c780ff757
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-online-test|Pinterest generative journey rollout comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · reported · role = Control in initial US and Canada rollout. · [[#Evidence r16|r16]] ^a-b974f222279d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-online-test|Pinterest generative journey rollout comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] · reported · role = Treatment; accompanying significant sitewide engagement and retention lift. · [[#Evidence r16|r16]] ^a-71e5ac152ffd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-multilingual-rollout|Pinterest international multilingual rollout]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] · reported · result = Replicated directional improvement and lift in DAU, WAU and MAU. · [[#Evidence r16|r16]] ^a-7d3430cefcce
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-pin-sid|Pinterest Pin semantic ID]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-item-id|Semantic item identifier]] · definition · [[#Evidence r17|r17]] ^a-534213d58e08
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-pin-encoding-policy|Pinterest Pin history encoding policy]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-pin-sid|Pinterest Pin semantic ID]] · description · method = Residual-quantized VAE and continued pretraining; tokens sacrifice direct prompt interpretability. · fallback = Keep tags for sparse engagement and literal text for search queries. · [[#Evidence r17|r17]] ^a-018768aaac62
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-offsite-signal-policy|Pinterest offsite signal weighting]] · proposal · weighting = Onsite outweighs offsite. Checkout outweighs cart add and visit. An offsite-only journey cannot lead. · [[#Evidence r18|r18]] ^a-85544d3f0ff0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-copy-workflow|Pinterest journey-first copy generation]] · proposal · other output = Journey labels at multiple granularities in one call. · [[#Evidence r19|r19]] ^a-d805c6f02dcc
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-generate-copy|Generate notification copy]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] · proposal · invariant = Copy generation cannot alter the finalized names. · [[#Evidence r19|r19]] ^a-4a84b6b2754c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-model|Pinterest Qwen3 journey student]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-feedback-training|Pinterest journey preference training]] · proposal · signal = Explicit yes/no and implicit engagement complement teacher data. · [[#Evidence r20|r20]] ^a-d7be02653ae3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-optimize-single-journey|Optimize individual journey preference]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/preference-optimization|Preference optimization]] · proposal · [[#Evidence r20|r20]] ^a-529980732e78
- [[AI Engineer - Knowledge Graph/Graph/Entities/lin-zhu|Lin Zhu]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-93c33a876fae
- [[AI Engineer - Knowledge Graph/Graph/Entities/manan-kalra|Manan Kalra]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-3d918505aa3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/byung-eun-jeon|Byung Eun Jeon]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-5fe19992fb47
- [[AI Engineer - Knowledge Graph/Graph/Entities/ye-liu|Ye Liu]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-ed9fc12b3c32
- [[AI Engineer - Knowledge Graph/Graph/Entities/xiangyi-chen|Xiangyi Chen]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-78e859494fb4
- [[AI Engineer - Knowledge Graph/Graph/Entities/jaewon-yang|Jaewon Yang]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-6f629a16a39e
- [[AI Engineer - Knowledge Graph/Graph/Entities/jinwen-xu|Jinwen Xu]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-8deac1034a83
- [[AI Engineer - Knowledge Graph/Graph/Entities/tingting-zhu|Tingting Zhu]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-d6958728f55e
- [[AI Engineer - Knowledge Graph/Graph/Entities/sudarshan-lamkhede|Sudarshan Lamkhede]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] · reported · [[#Evidence r02|r02]] ^a-e98336238b68
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-extract|Extract action keywords]] · description · [[#Evidence r04|r04]] ^a-6f765ee13f5f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-cluster|Embed and cluster terms]] · description · [[#Evidence r04|r04]] ^a-92c1233509d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-name|Name the cluster]] · description · [[#Evidence r04|r04]] ^a-186058426a72
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-rank|Rank and diversify journeys]] · description · [[#Evidence r04|r04]] ^a-be776d753368
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-classify|Infer journey lifecycle stage]] · description · [[#Evidence r04|r04]] ^a-71bc7678d43d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-extract|Extract action keywords]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-cluster|Embed and cluster terms]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[#Evidence r04|r04]] ^a-67f54d4133e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-cluster|Embed and cluster terms]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-name|Name the cluster]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[#Evidence r04|r04]] ^a-c16dc36e653c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-name|Name the cluster]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-rank|Rank and diversify journeys]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[#Evidence r04|r04]] ^a-2502d816676e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-rank|Rank and diversify journeys]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-classify|Infer journey lifecycle stage]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-clustering|Pinterest legacy journey clustering]] · [[#Evidence r04|r04]] ^a-7d2cf1f815d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-copy-workflow|Pinterest journey-first copy generation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-finalize-journeys|Finalize journey names]] · proposal · [[#Evidence r19|r19]] ^a-8c3d88093f0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-copy-workflow|Pinterest journey-first copy generation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-generate-copy|Generate notification copy]] · proposal · [[#Evidence r19|r19]] ^a-2add42b00a4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-finalize-journeys|Finalize journey names]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-generate-copy|Generate notification copy]] · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-copy-workflow|Pinterest journey-first copy generation]] · [[#Evidence r19|r19]] ^a-44efbc11a70e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-feedback-training|Pinterest journey preference training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-optimize-single-journey|Optimize individual journey preference]] · proposal · [[#Evidence r20|r20]] ^a-3e3b97ce2974
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-feedback-training|Pinterest journey preference training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-feedback-as-edit|Fine-tune using feedback as edits]] · proposal · [[#Evidence r20|r20]] ^a-fc6ef160dfe5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-optimize-single-journey|Optimize individual journey preference]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-feedback-as-edit|Fine-tune using feedback as edits]] · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-feedback-training|Pinterest journey preference training]] · [[#Evidence r20|r20]] ^a-3078e0d6f0fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-notifications-test|Legacy journey vs interest notification evaluation]] **has value** 88 percent change · reported · metric = email click rate · scope = Legacy clustering journeys contrasted with interest-based notifications. · [[#Evidence r04|r04]] ^a-60f2bb33fbe6
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-notifications-test|Legacy journey vs interest notification evaluation]] **has value** 32 percent change · reported · metric = push open rate · scope = Legacy clustering journeys contrasted with interest-based notifications. · [[#Evidence r04|r04]] ^a-caf2f4800c58
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-notifications-test|Legacy journey vs interest notification evaluation]] **has value** 23 percent change · reported · metric = positive survey feedback · scope = Legacy clustering journeys contrasted with interest-based notifications. · [[#Evidence r04|r04]] ^a-e08d095550d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] **has value** 12 journey names · reported · metric = maximum list length · scope = Output schema. · approximate = True · [[#Evidence r06|r06]] ^a-a48ec2522609
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] **has value** 1 words · reported · metric = journey name length · scope = Output schema. · bound = lower · [[#Evidence r06|r06]] ^a-c81514da65b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] **has value** 5 words · reported · metric = journey name length · scope = Output schema. · bound = upper · [[#Evidence r06|r06]] ^a-ec0c108682d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-activity-log|Pinterest chronological activity log]] **has value** 360 days · reported · metric = lookback · scope = Input prompt policy. · [[#Evidence r07|r07]] ^a-1eb3f14379df
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-activity-log|Pinterest chronological activity log]] **has value** 150 events · reported · metric = maximum event count · scope = Input prompt policy. · [[#Evidence r07|r07]] ^a-a379d55e3b4a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-production-metrics|Pinterest online journey serving measurements]] **has value** 100 GPUs · reported · metric = hardware footprint · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[#Evidence r11|r11]] ^a-962d00200083
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-production-metrics|Pinterest online journey serving measurements]] **has value** 775 requests per second · reported · metric = sustained requests · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[#Evidence r11|r11]] ^a-cb050f387c2f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-production-metrics|Pinterest online journey serving measurements]] **has value** 1.2 seconds · reported · metric = median latency · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[#Evidence r11|r11]] ^a-d947e16de485
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-production-metrics|Pinterest online journey serving measurements]] **has value** 3 seconds · reported · metric = p95 latency · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[#Evidence r11|r11]] ^a-98eba5a0df9a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-online-test|Pinterest generative journey rollout comparison]] **has value** 1.1 percent change · reported · metric = email click-through · scope = US/Canada initial rollout, legacy clustering control. · [[#Evidence r16|r16]] ^a-c55870d2ce91
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-online-test|Pinterest generative journey rollout comparison]] **has value** 1.3 percent change · reported · metric = push opens · scope = US/Canada initial rollout, legacy clustering control. · [[#Evidence r16|r16]] ^a-01b02223bf0d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-pin-sid|Pinterest Pin semantic ID]] **has value** 64 bits · reported · metric = identifier width · [[#Evidence r17|r17]] ^a-2c404f2c3da6

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-8c67da01e282|a-8c67da01e282]] [[#^a-93c33a876fae|a-93c33a876fae]] [[#^a-3d918505aa3c|a-3d918505aa3c]] [[#^a-5fe19992fb47|a-5fe19992fb47]] [[#^a-ed9fc12b3c32|a-ed9fc12b3c32]] [[#^a-78e859494fb4|a-78e859494fb4]] [[#^a-6f629a16a39e|a-6f629a16a39e]] [[#^a-8deac1034a83|a-8deac1034a83]] [[#^a-d6958728f55e|a-d6958728f55e]] [[#^a-e98336238b68|a-e98336238b68]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-3d6e4b580c80|a-3d6e4b580c80]] [[#^a-038df6e796d0|a-038df6e796d0]] [[#^a-e790ce6ac985|a-e790ce6ac985]] [[#^a-973fb875a910|a-973fb875a910]] [[#^a-9184898dd0a8|a-9184898dd0a8]]
- r04 · Raw 11–11 · 1. Why the Legacy Clustering Pipeline Broke Down · [[#Evidence r04|evidence]] for [[#^a-0c0c496c88dd|a-0c0c496c88dd]] [[#^a-6f765ee13f5f|a-6f765ee13f5f]] [[#^a-92c1233509d2|a-92c1233509d2]] [[#^a-186058426a72|a-186058426a72]] [[#^a-be776d753368|a-be776d753368]] [[#^a-71bc7678d43d|a-71bc7678d43d]] [[#^a-67f54d4133e7|a-67f54d4133e7]] [[#^a-c16dc36e653c|a-c16dc36e653c]] [[#^a-2502d816676e|a-2502d816676e]] [[#^a-7d2cf1f815d6|a-7d2cf1f815d6]] [[#^a-60f2bb33fbe6|a-60f2bb33fbe6]] [[#^a-caf2f4800c58|a-caf2f4800c58]] [[#^a-e08d095550d5|a-e08d095550d5]]
- r05 · Raw 13–13 · 1. Why the Legacy Clustering Pipeline Broke Down · [[#Evidence r05|evidence]] for [[#^a-0de30e30af66|a-0de30e30af66]]
- r06 · Raw 18–18 · 2. Journey Inference as Generation · [[#Evidence r06|evidence]] for [[#^a-3d6e4b580c80|a-3d6e4b580c80]] [[#^a-038df6e796d0|a-038df6e796d0]] [[#^a-e790ce6ac985|a-e790ce6ac985]] [[#^a-9184898dd0a8|a-9184898dd0a8]] [[#^a-158bda8d22d9|a-158bda8d22d9]] [[#^a-0d617dda384d|a-0d617dda384d]] [[#^a-a48ec2522609|a-a48ec2522609]] [[#^a-c81514da65b0|a-c81514da65b0]] [[#^a-ec0c108682d7|a-ec0c108682d7]]
- r07 · Raw 20–20 · 2. Journey Inference as Generation · [[#Evidence r07|evidence]] for [[#^a-158bda8d22d9|a-158bda8d22d9]] [[#^a-0d617dda384d|a-0d617dda384d]] [[#^a-1eb3f14379df|a-1eb3f14379df]] [[#^a-a379d55e3b4a|a-a379d55e3b4a]]
- r08 · Raw 22–22 · 2. Journey Inference as Generation · [[#Evidence r08|evidence]] for [[#^a-0d617dda384d|a-0d617dda384d]] [[#^a-e427babe2ad8|a-e427babe2ad8]]
- r09 · Raw 27–27 · 3. Distilling a Frontier Teacher Into a 4B Student · [[#Evidence r09|evidence]] for [[#^a-db8d0c776f69|a-db8d0c776f69]] [[#^a-f0f00b3f3120|a-f0f00b3f3120]]
- r10 · Raw 29–29 · 3. Distilling a Frontier Teacher Into a 4B Student · [[#Evidence r10|evidence]] for [[#^a-973fb875a910|a-973fb875a910]] [[#^a-db8d0c776f69|a-db8d0c776f69]] [[#^a-dcc4f8304e70|a-dcc4f8304e70]] [[#^a-d5779b064df3|a-d5779b064df3]]
- r11 · Raw 34–34 · 4. Serving at Notification Scale · [[#Evidence r11|evidence]] for [[#^a-5735e1555575|a-5735e1555575]] [[#^a-21729721fc9c|a-21729721fc9c]] [[#^a-4cfdfe706915|a-4cfdfe706915]] [[#^a-962d00200083|a-962d00200083]] [[#^a-cb050f387c2f|a-cb050f387c2f]] [[#^a-d947e16de485|a-d947e16de485]] [[#^a-98eba5a0df9a|a-98eba5a0df9a]]
- r12 · Raw 36–36 · 4. Serving at Notification Scale · [[#Evidence r12|evidence]] for [[#^a-d6a75f828ce9|a-d6a75f828ce9]]
- r13 · Raw 38–38 · 4. Serving at Notification Scale · [[#Evidence r13|evidence]] for [[#^a-c576a01d74e3|a-c576a01d74e3]] [[#^a-0deca0adfddf|a-0deca0adfddf]]
- r14 · Raw 43–43 · 5. Evaluation: Three Levels, From Inspection to a Causal Test · [[#Evidence r14|evidence]] for [[#^a-1651e722ee2f|a-1651e722ee2f]] [[#^a-e2cf9f2157eb|a-e2cf9f2157eb]]
- r15 · Raw 45–45 · 5. Evaluation: Three Levels, From Inspection to a Causal Test · [[#Evidence r15|evidence]] for [[#^a-495c780ff757|a-495c780ff757]]
- r16 · Raw 47–47 · 5. Evaluation: Three Levels, From Inspection to a Causal Test · [[#Evidence r16|evidence]] for [[#^a-b974f222279d|a-b974f222279d]] [[#^a-71e5ac152ffd|a-71e5ac152ffd]] [[#^a-7d3430cefcce|a-7d3430cefcce]] [[#^a-c55870d2ce91|a-c55870d2ce91]] [[#^a-01b02223bf0d|a-01b02223bf0d]]
- r17 · Raw 52–52 · 6. What's Being Built Next · [[#Evidence r17|evidence]] for [[#^a-534213d58e08|a-534213d58e08]] [[#^a-018768aaac62|a-018768aaac62]] [[#^a-2c404f2c3da6|a-2c404f2c3da6]]
- r18 · Raw 54–54 · 6. What's Being Built Next · [[#Evidence r18|evidence]] for [[#^a-85544d3f0ff0|a-85544d3f0ff0]]
- r19 · Raw 56–56 · 6. What's Being Built Next · [[#Evidence r19|evidence]] for [[#^a-d805c6f02dcc|a-d805c6f02dcc]] [[#^a-4a84b6b2754c|a-4a84b6b2754c]] [[#^a-8c3d88093f0c|a-8c3d88093f0c]] [[#^a-2add42b00a4b|a-2add42b00a4b]] [[#^a-44efbc11a70e|a-44efbc11a70e]]
- r20 · Raw 58–58 · 6. What's Being Built Next · [[#Evidence r20|evidence]] for [[#^a-d7be02653ae3|a-d7be02653ae3]] [[#^a-529980732e78|a-529980732e78]] [[#^a-3e3b97ce2974|a-3e3b97ce2974]] [[#^a-fc6ef160dfe5|a-fc6ef160dfe5]] [[#^a-3078e0d6f0fb|a-3078e0d6f0fb]]
- r21 · Raw 61–61 · 6. What's Being Built Next · metadata · Vault classification and direct source link.
- r22 · Raw 63–63 · 6. What's Being Built Next · [[#Evidence r22|evidence]] for [[#^a-3d6e4b580c80|a-3d6e4b580c80]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-3d6e4b580c80|a-3d6e4b580c80]] [[#^a-038df6e796d0|a-038df6e796d0]]
- s02 · Structured 17–17 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 21–21 · Topics covered · navigation · Section labels and topic links.
- s07 · Structured 22–22 · Topics covered · navigation · Section labels and topic links.
- s08 · Structured 26–26 · Knowledge graph · navigation · Section labels and topic links.
- s09 · Structured 27–27 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **From Activity to Intent: Generating User Journeys with LLMs** (`[https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626](https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626)`), written by **Pinterest Engineering** (Lin Zhu, Manan Kalra, Byung Eun Jeon, Ye Liu, Xiangyi Chen, Jaewon Yang, Jinwen Xu, Tingting Zhu, Sudarshan Lamkhede), published on **2026-10-09** on the Pinterest Engineering Blog, focusing on generative model architecture, model distillation, and production serving for a long-horizon personalization system.

### Evidence r03

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · High-Level Overview · lines 7–7

> Pinterest replaced a multi-stage keyword-clustering pipeline for inferring user "journeys" (longer-horizon goals like "figuring out what's in style for a summer wedding," as distinct from a single interest like "summer dresses") with a single **generative model**: a fine-tuned 4-billion-parameter Qwen3 student that reads a chronological activity log and emits a ranked list of journey names directly as structured JSON. The post covers why the staged clustering approach compounded its own errors, how the new system is trained via distillation from a frontier teacher, how it's served at hundreds-of-millions-of-users scale, and what's being built next (semantic IDs, offsite signals, multi-output generation, and feedback-based preference optimization).

### Evidence r04

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 1. Why the Legacy Clustering Pipeline Broke Down · lines 11–11

> - **The original 5-stage pipeline:** Extract keywords → embed and cluster hierarchically → name each cluster by its top keyword → rank/diversify with a pointwise model and similarity penalty → classify stage (evergreen vs. situational, ongoing vs. ended) via heuristics. This lifted email click rate by 88%, push open rate by 32%, and positive survey feedback by 23% against interest-based notifications (*"The legacy clustering system"*).

### Evidence r05

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 1. Why the Legacy Clustering Pipeline Broke Down · lines 13–13

> - **Why it still failed:** Every stage was locally reasonable but together fragmented coherent goals — cabinets, countertops, and backsplash splitting into three competing journeys instead of one "kitchen remodel"; messy clusters falling back to generic names like "Art" or "Shopping"; and clustering having no way to distinguish a genuine goal from incidental noise (a handful of meme Pins) (*"The legacy clustering system"*).

### Evidence r06

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 2. Journey Inference as Generation · lines 18–18

> - **Collapsing the pipeline into one generative act:** A single prompt (semi-static user profile + chronological activity log) produces strict JSON — a ranked list of up to ~12 journey names, 1–5 words each, in the user's locale. No keyword extraction, embeddings, clustering, or separate naming model (*"Journey inference as generation"*).

### Evidence r07

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 2. Journey Inference as Generation · lines 20–20

> - **Deliberate prompt design choices:** Actions collapse into a tiny vocabulary (search, save, like, click, comment, dislike) with an explicit strength ordering; events are grouped by (date, action) with token-economical punctuation; dislikes are included as evidence to suppress weakly-supported journeys; temperature is 0 with reasoning tokens off for deterministic, replayable, cheap inference; lookback is 360 days / up to 150 events (*"Journey inference as generation"*).

### Evidence r08

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 2. Journey Inference as Generation · lines 22–22

> - **The prompt becomes the ranking and safety policy:** Once the pipeline collapses into one model call, everything the staged system encoded in model weights and thresholds (diversity, negative-signal filtering, tag-noise handling) has to be explicitly stated in the prompt — so Pinterest treats prompt changes with the same review discipline as model code, as launches (*"Journey inference as generation"*).

### Evidence r09

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 3. Distilling a Frontier Teacher Into a 4B Student · lines 27–27

> - **Teacher-generated synthetic training data:** Frontier models can infer coherent journeys zero-shot but are too expensive to run at Pinterest's scale, so they're used as teachers generating synthetic (activity history, target journey) pairs — with teacher output quality improving further when allowed extra reasoning tokens before the final structured response (*"Distilling a frontier teacher into a 4B student"*).

### Evidence r10

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 3. Distilling a Frontier Teacher Into a 4B Student · lines 29–29

> - **SFT + LoRA on open-weight Qwen3 students (0.6B/1.7B/4B/8B):** Quality improved rapidly on the first few thousand examples then plateaued — diverse, high-quality examples (especially hard consolidation and multilingual cases) mattered more than additional similar examples. The 4B model was chosen for production as the best balance of output quality vs. serving throughput (*"Distilling a frontier teacher into a 4B student"*).

### Evidence r11

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 4. Serving at Notification Scale · lines 34–34

> - **Online beats offline on throughput:** Served via NVIDIA Dynamo in front of vLLM decode workers on L40S GPUs, using PagedAttention, continuous batching, KV-cache-aware routing, prefix caching, and chunked prefill — leveraging that every request shares a long, stable system prompt. In production, ~100 GPUs sustain ~775 requests/second with median latency ~1.2s and p95 ~3.0s (*"Serving at notification scale"*).

### Evidence r12

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 4. Serving at Notification Scale · lines 36–36

> - **The single most effective throughput lever wasn't a GPU at all:** Tracking when each user was last inferred and skipping anyone processed within the last couple of days, since journeys don't change hour to hour — avoiding the "most expensive kind of waste: the kind that looks like progress on a dashboard" (*"Serving at notification scale"*).

### Evidence r13

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 4. Serving at Notification Scale · lines 38–38

> - **Safety-by-construction:** Failed decodes are retried rather than storing a partial list; an empty-but-valid JSON list counts as a successful inference rather than forcing a generic fallback; input keywords and output journey names both pass content-safety filters; the model is explicitly instructed never to infer sensitive traits (health, politics, religion, sexual orientation, gender identity, race); profile inputs are minimized (bucketed ages); under-18 users in the EEA/Switzerland/UK are excluded for legal reasons (*"Serving at notification scale"*).

### Evidence r14

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 5. Evaluation: Three Levels, From Inspection to a Causal Test · lines 43–43

> - **Same-user qualitative comparison:** Side-by-side clustering vs. LLM output on the same activity log, explicitly including honest misses (over-generalization, under-generation), since this is the only way to see fragmentation and language quality that aggregate metrics flatten (*"How we know it's better"*).

### Evidence r15

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 5. Evaluation: Three Levels, From Inspection to a Causal Test · lines 45–45

> - **Evidence-grounded diagnosis:** A separate LLM judge scores emitted journeys on relevance, support (is the name actually faithful to the shown log — the most important axis, since a fluent but unsupported name is a failure even if a user might have clicked it), diversity, and granularity (*"How we know it's better"*).

### Evidence r16

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 5. Evaluation: Three Levels, From Inspection to a Causal Test · lines 47–47

> - **Online experiment:** Initial US/Canada rollout (clustering as control) showed +1.1% email click-through, +1.3% push opens, plus statistically significant sitewide engagement/retention gains; a subsequent multilingual international rollout replicated the direction and increased DAU/WAU/MAU (*"How we know it's better"*).

### Evidence r17

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 6. What's Being Built Next · lines 52–52

> - **Semantic IDs (SIDs) instead of tags:** Each Pin compressed via a residual-quantized VAE into a 64-bit integer unpacked into special tokens at prompt-build time, bridged into the model's vocabulary via continued pre-training — trading interpretability (a human can't read a SID prompt mid-debug) for fewer input tokens and no dependency on text annotations. Production uses a fallback ladder: tags for sparse-engagement users, SIDs otherwise, literal text always kept for search queries (*"What we're building now"*).

### Evidence r18

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 6. What's Being Built Next · lines 54–54

> - **Offsite conversions as a secondary signal:** Page visits, add-to-carts, sign-ups, and checkouts supplement sparse onsite signals, but remain secondary (onsite outweighs offsite; checkout outweighs add-to-cart/page-visit), capped in prompt footprint, and never allowed to push an offsite-only journey to the top (*"What we're building now"*).

### Evidence r19

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 6. What's Being Built Next · lines 56–56

> - **One model, multiple outputs:** Because inference is now generative, adding a new output is a prompt-and-fine-tune change rather than a new service — e.g., multi-granularity journeys (a journey plus deeper cuts and adjacent topics in one call) and notification copy generation (journey names finalized first, then copy, with a hard ordering constraint so copy never reshapes the name) (*"What we're building now"*).

### Evidence r20

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 6. What's Being Built Next · lines 58–58

> - **Closing the loop with real user feedback:** Distillation quality is bounded by the teacher's judgment, so Pinterest is layering in direct preference optimization from real feedback (explicit "Are you interested in X?" Yes/No responses, plus implicit engagement signals), using a two-stage training approach (preference optimization on single journeys, then "feedback-as-edit" fine-tuning that restores list-level ranking/diversity/format behavior) (*"Closing the loop with User feedback"*).

### Evidence r22

[[AI Engineer - Raw/From Activity to Intent — Pinterest Engineering|Source note]] · 6. What's Being Built Next · lines 63–63

> This article directly covers Pinterest's replacement of a multi-stage keyword-clustering personalization pipeline with a single fine-tuned 4B-parameter generative model, including the distillation-from-a-frontier-teacher training approach, the production serving stack (vLLM + NVIDIA Dynamo), safety/privacy guardrails baked into the prompt and output filters, and the roadmap toward semantic IDs and direct preference optimization from user feedback.

### Evidence s01

[[AI Engineer - Structured/From Activity to Intent — Pinterest Engineering|Source note]] · Overview · lines 13–13

> Pinterest replaced a multi-stage keyword-clustering pipeline for inferring user "journeys" (longer-horizon goals like "figuring out what's in style for a summer wedding," as distinct from a single interest like "summer dresses") with a single **generative model**: a fine-tuned 4-billion-parameter Qwen3 student that reads a chronological activity log and emits a ranked list of journey names directly as structured JSON. The post covers why the staged clustering approach compounded its own errors, how the new system is trained via distillation from a frontier teacher, how it's served at hundreds-of-millions-of-users scale, and what's being built next (semantic IDs, offsite signals, multi-output generation, and feedback-based preference optimization).

<!-- kg-data
{
  "id": "pinterest-activity-to-intent",
  "raw": "From Activity to Intent — Pinterest Engineering.md",
  "title": "From Activity to Intent",
  "source_kind": "article",
  "url": "https://medium.com/pinterest-engineering/from-activity-to-intent-generating-user-journeys-with-llms-9652b9417626",
  "published": "2026-10-09",
  "entities": {
    "pinterest": [
      "Pinterest",
      "organization",
      "Platform operating the described journey personalization system."
    ],
    "pinterest-journey-article": [
      "From Activity to Intent",
      "artifact",
      "Pinterest article describing user-journey inference, serving, and evaluation."
    ],
    "pinterest-user-journey": [
      "Pinterest user journey",
      "concept",
      "A temporally extended goal inferred from actions, such as planning a kitchen remodel."
    ],
    "pinterest-activity-log": [
      "Pinterest chronological activity log",
      "artifact",
      "Time-ordered history of relevant Pin and search actions with coarse user context."
    ],
    "pinterest-legacy-clustering": [
      "Pinterest legacy journey clustering",
      "process",
      "Five-stage keyword and cluster pipeline for labeling and ranking candidate user journeys."
    ],
    "pinterest-legacy-extract": [
      "Extract action keywords",
      "step",
      "Produce interest or activity terms from user evidence."
    ],
    "pinterest-legacy-cluster": [
      "Embed and cluster terms",
      "step",
      "Group semantically related activity using hierarchical clustering."
    ],
    "pinterest-legacy-name": [
      "Name the cluster",
      "step",
      "Use the top cluster keyword for its label."
    ],
    "pinterest-legacy-rank": [
      "Rank and diversify journeys",
      "step",
      "Apply a pointwise ranker and similarity penalty."
    ],
    "pinterest-legacy-classify": [
      "Infer journey lifecycle stage",
      "step",
      "Apply heuristics for evergreen or situational and ongoing or ended."
    ],
    "pinterest-journey-fragmentation": [
      "Journey fragmentation",
      "problem",
      "Parts of the same user goal are split into separate or generic clusters."
    ],
    "pinterest-journey-generation": [
      "Pinterest generative journey inference",
      "method",
      "Generate a structured ranked list of localized journeys directly from activity evidence."
    ],
    "pinterest-journey-model": [
      "Pinterest Qwen3 journey student",
      "model",
      "Adapted 4B Qwen3 model trained for activity-to-journey generation."
    ],
    "pinterest-journey-prompt": [
      "Pinterest journey policy prompt",
      "artifact",
      "Structured activity representation and instructions for valid, diverse, sufficiently supported journeys."
    ],
    "pinterest-journey-list": [
      "Pinterest generated journey list",
      "artifact",
      "Ranked JSON array of concise localized journey names, with an empty array allowed."
    ],
    "pinterest-journey-training-pairs": [
      "Pinterest synthetic journey supervision",
      "dataset",
      "Activity histories paired with teacher-generated target journeys."
    ],
    "pinterest-student-selection": [
      "Pinterest Qwen3 journey student selection",
      "experiment",
      "Fine-tuned Qwen3 model variants compared for quality and serving throughput."
    ],
    "pinterest-serving": [
      "Pinterest online journey serving stack",
      "implementation",
      "NVIDIA Dynamo routes requests to vLLM decode workers on L40S GPUs."
    ],
    "nvidia-dynamo": [
      "NVIDIA Dynamo",
      "implementation",
      "Inference orchestration and request routing software."
    ],
    "pinterest-journey-production-metrics": [
      "Pinterest online journey serving measurements",
      "result",
      "Reported GPU footprint, request rate, and latency percentiles."
    ],
    "pinterest-journey-refresh-policy": [
      "Journey refresh cadence policy",
      "rule",
      "Reuse recent user inference because journeys change slowly."
    ],
    "pinterest-journey-privacy-policy": [
      "Pinterest journey data and output safety policy",
      "rule",
      "Filter input and output content, minimize profile data, prevent sensitive-trait inference, and exclude covered minor populations."
    ],
    "pinterest-journey-decode-gate": [
      "Pinterest journey decode gate",
      "rule",
      "Retry failed decoding, accept valid empty output, and store only a validated list."
    ],
    "pinterest-legacy-notifications-test": [
      "Legacy journey vs interest notification evaluation",
      "experiment",
      "Comparison of legacy journey-based notifications to interest-based notifications."
    ],
    "pinterest-same-user-inspection": [
      "Pinterest same-user journey inspection",
      "method",
      "Compare generative and clustered outputs on the same activity logs and inspect misses."
    ],
    "pinterest-journey-rubric": [
      "Pinterest supported journey evaluation rubric",
      "artifact",
      "Relevance, activity-log support, diversity and appropriate granularity."
    ],
    "pinterest-journey-online-test": [
      "Pinterest generative journey rollout comparison",
      "experiment",
      "Initial US/Canada experiment with keyword clustering as control."
    ],
    "pinterest-multilingual-rollout": [
      "Pinterest international multilingual rollout",
      "experiment",
      "Follow-up rollout that reproduced directional gains and increased active-user measures."
    ],
    "pinterest-pin-sid": [
      "Pinterest Pin semantic ID",
      "artifact",
      "64-bit quantized Pin representation unpacked as model vocabulary tokens."
    ],
    "pinterest-pin-encoding-policy": [
      "Pinterest Pin history encoding policy",
      "rule",
      "Choose semantic IDs except sparse-history tag fallback and preserve literal text for searches."
    ],
    "pinterest-offsite-signal-policy": [
      "Pinterest offsite signal weighting",
      "rule",
      "Bound external events and keep them secondary when inferring journeys."
    ],
    "pinterest-journey-copy-workflow": [
      "Pinterest journey-first copy generation",
      "process",
      "Finalize journey labels before using them to generate notification copy."
    ],
    "pinterest-finalize-journeys": [
      "Finalize journey names",
      "step",
      "Select the user journey labels before copy writing."
    ],
    "pinterest-generate-copy": [
      "Generate notification copy",
      "step",
      "Generate text conditioned on the frozen labels."
    ],
    "pinterest-journey-feedback-training": [
      "Pinterest journey preference training",
      "process",
      "Learn from explicit preferences and observed interactions for individual journeys, then restore list quality."
    ],
    "pinterest-optimize-single-journey": [
      "Optimize individual journey preference",
      "step",
      "Apply preference optimization to one journey at a time."
    ],
    "pinterest-feedback-as-edit": [
      "Fine-tune using feedback as edits",
      "step",
      "Repair list-level ranking, diversity, and formatting behavior."
    ],
    "lin-zhu": [
      "Lin Zhu",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "manan-kalra": [
      "Manan Kalra",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "byung-eun-jeon": [
      "Byung Eun Jeon",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "ye-liu": [
      "Ye Liu",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "xiangyi-chen": [
      "Xiangyi Chen",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "jaewon-yang": [
      "Jaewon Yang",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "jinwen-xu": [
      "Jinwen Xu",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "tingting-zhu": [
      "Tingting Zhu",
      "person",
      "Listed co-author of From Activity to Intent."
    ],
    "sudarshan-lamkhede": [
      "Sudarshan Lamkhede",
      "person",
      "Listed co-author of From Activity to Intent."
    ]
  },
  "claims": [
    [
      "pinterest",
      "publishes",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "pinterest-journey-article",
      "uses",
      "pinterest-journey-generation",
      "reported",
      [
        "r03",
        "r06",
        "r22",
        "s01"
      ]
    ],
    [
      "pinterest-journey-generation",
      "produces",
      "pinterest-journey-list",
      "definition",
      [
        "r03",
        "r06",
        "s01"
      ]
    ],
    [
      "pinterest-journey-list",
      "contains",
      "pinterest-user-journey",
      "definition",
      [
        "r03",
        "r06"
      ]
    ],
    [
      "pinterest-legacy-clustering",
      "contributes_to",
      "pinterest-journey-fragmentation",
      "observation",
      [
        "r05"
      ],
      {
        "examples": "Kitchen-remodel aspects split across labels, overly generic cluster names, and incidental event noise."
      }
    ],
    [
      "pinterest-legacy-notifications-test",
      "evaluates",
      "pinterest-legacy-clustering",
      "reported",
      [
        "r04"
      ],
      {
        "baseline": "Interest-based notifications."
      }
    ],
    [
      "pinterest-journey-model",
      "instance_of",
      "qwen3-4b",
      "description",
      [
        "r03",
        "r10"
      ]
    ],
    [
      "pinterest-journey-model",
      "implements",
      "pinterest-journey-generation",
      "description",
      [
        "r03",
        "r06"
      ]
    ],
    [
      "pinterest-journey-generation",
      "consumes",
      "pinterest-activity-log",
      "description",
      [
        "r06",
        "r07"
      ]
    ],
    [
      "pinterest-journey-generation",
      "uses",
      "pinterest-journey-prompt",
      "description",
      [
        "r06",
        "r07",
        "r08"
      ],
      {
        "input_design": "Date/action groups, explicit action strength, dislikes, and compressed formatting.",
        "parameters": "Temperature zero and reasoning tokens disabled."
      }
    ],
    [
      "pinterest-journey-prompt",
      "has_constraint",
      "review-trust-decision",
      "description",
      [
        "r08"
      ],
      {
        "scope": "Treat prompt edits as reviewed production launches. Include diversity, negative signals, and tag-noise guidance."
      }
    ],
    [
      "pinterest-journey-model",
      "uses",
      "pinterest-journey-training-pairs",
      "reported",
      [
        "r09",
        "r10"
      ]
    ],
    [
      "distillation",
      "produces",
      "pinterest-journey-training-pairs",
      "reported",
      [
        "r09"
      ]
    ],
    [
      "pinterest-student-selection",
      "applies",
      "lora",
      "reported",
      [
        "r10"
      ],
      {
        "method": "Supervised fine-tuning with LoRA across 0.6B, 1.7B, 4B, 8B Qwen3 sizes.",
        "finding": "Early examples gave larger gains. Diverse consolidation and multilingual cases mattered more than repetition."
      }
    ],
    [
      "pinterest-student-selection",
      "selects",
      "pinterest-journey-model",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "pinterest-serving",
      "uses",
      "nvidia-dynamo",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pinterest-serving",
      "uses",
      "vllm",
      "description",
      [
        "r11"
      ],
      {
        "environment": "L40S GPUs. PagedAttention, continuous batching, KV-aware routing, prefix caching, and chunked prefill reuse a stable prompt."
      }
    ],
    [
      "pinterest-serving",
      "has_outcome",
      "pinterest-journey-production-metrics",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "pinterest-serving",
      "enforces",
      "pinterest-journey-refresh-policy",
      "reported",
      [
        "r12"
      ]
    ],
    [
      "pinterest-serving",
      "enforces",
      "pinterest-journey-decode-gate",
      "description",
      [
        "r13"
      ],
      {
        "valid_empty_list": true,
        "persist_partial": false,
        "on_failed_decode": "retry"
      }
    ],
    [
      "pinterest-serving",
      "enforces",
      "pinterest-journey-privacy-policy",
      "description",
      [
        "r13"
      ],
      {
        "scope": "Block sensitive-trait inference, bucket ages, filter terms at both ends, exclude under-18 EEA, Swiss and UK users."
      }
    ],
    [
      "pinterest-same-user-inspection",
      "compares",
      "pinterest-legacy-clustering",
      "reported",
      [
        "r14"
      ]
    ],
    [
      "pinterest-same-user-inspection",
      "compares",
      "pinterest-journey-generation",
      "reported",
      [
        "r14"
      ],
      {
        "failure_examples": "Over-generalization and too few outputs."
      }
    ],
    [
      "llm-judge",
      "uses",
      "pinterest-journey-rubric",
      "reported",
      [
        "r15"
      ],
      {
        "scope": "Independent evaluation prioritizes whether the activity log supports the label."
      }
    ],
    [
      "pinterest-journey-online-test",
      "compares",
      "pinterest-legacy-clustering",
      "reported",
      [
        "r16"
      ],
      {
        "role": "Control in initial US and Canada rollout."
      }
    ],
    [
      "pinterest-journey-online-test",
      "compares",
      "pinterest-journey-generation",
      "reported",
      [
        "r16"
      ],
      {
        "role": "Treatment; accompanying significant sitewide engagement and retention lift."
      }
    ],
    [
      "pinterest-multilingual-rollout",
      "evaluates",
      "pinterest-journey-generation",
      "reported",
      [
        "r16"
      ],
      {
        "result": "Replicated directional improvement and lift in DAU, WAU and MAU."
      }
    ],
    [
      "pinterest-pin-sid",
      "subtype_of",
      "semantic-item-id",
      "definition",
      [
        "r17"
      ]
    ],
    [
      "pinterest-pin-encoding-policy",
      "uses",
      "pinterest-pin-sid",
      "description",
      [
        "r17"
      ],
      {
        "method": "Residual-quantized VAE and continued pretraining; tokens sacrifice direct prompt interpretability.",
        "fallback": "Keep tags for sparse engagement and literal text for search queries."
      }
    ],
    [
      "pinterest-journey-generation",
      "has_constraint",
      "pinterest-offsite-signal-policy",
      "proposal",
      [
        "r18"
      ],
      {
        "weighting": "Onsite outweighs offsite. Checkout outweighs cart add and visit. An offsite-only journey cannot lead."
      }
    ],
    [
      "pinterest-journey-generation",
      "supports",
      "pinterest-journey-copy-workflow",
      "proposal",
      [
        "r19"
      ],
      {
        "other_output": "Journey labels at multiple granularities in one call."
      }
    ],
    [
      "pinterest-generate-copy",
      "consumes",
      "pinterest-journey-list",
      "proposal",
      [
        "r19"
      ],
      {
        "invariant": "Copy generation cannot alter the finalized names."
      }
    ],
    [
      "pinterest-journey-model",
      "uses",
      "pinterest-journey-feedback-training",
      "proposal",
      [
        "r20"
      ],
      {
        "signal": "Explicit yes/no and implicit engagement complement teacher data."
      }
    ],
    [
      "pinterest-optimize-single-journey",
      "applies",
      "preference-optimization",
      "proposal",
      [
        "r20"
      ]
    ],
    [
      "lin-zhu",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "manan-kalra",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "byung-eun-jeon",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "ye-liu",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "xiangyi-chen",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "jaewon-yang",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "jinwen-xu",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "tingting-zhu",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "sudarshan-lamkhede",
      "author_of",
      "pinterest-journey-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "pinterest-legacy-clustering",
      "has_step",
      "pinterest-legacy-extract",
      "description",
      [
        "r04"
      ]
    ],
    [
      "pinterest-legacy-clustering",
      "has_step",
      "pinterest-legacy-cluster",
      "description",
      [
        "r04"
      ]
    ],
    [
      "pinterest-legacy-clustering",
      "has_step",
      "pinterest-legacy-name",
      "description",
      [
        "r04"
      ]
    ],
    [
      "pinterest-legacy-clustering",
      "has_step",
      "pinterest-legacy-rank",
      "description",
      [
        "r04"
      ]
    ],
    [
      "pinterest-legacy-clustering",
      "has_step",
      "pinterest-legacy-classify",
      "description",
      [
        "r04"
      ]
    ],
    [
      "pinterest-legacy-extract",
      "precedes",
      "pinterest-legacy-cluster",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "pinterest-legacy-clustering"
      }
    ],
    [
      "pinterest-legacy-cluster",
      "precedes",
      "pinterest-legacy-name",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "pinterest-legacy-clustering"
      }
    ],
    [
      "pinterest-legacy-name",
      "precedes",
      "pinterest-legacy-rank",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "pinterest-legacy-clustering"
      }
    ],
    [
      "pinterest-legacy-rank",
      "precedes",
      "pinterest-legacy-classify",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "pinterest-legacy-clustering"
      }
    ],
    [
      "pinterest-journey-copy-workflow",
      "has_step",
      "pinterest-finalize-journeys",
      "proposal",
      [
        "r19"
      ]
    ],
    [
      "pinterest-journey-copy-workflow",
      "has_step",
      "pinterest-generate-copy",
      "proposal",
      [
        "r19"
      ]
    ],
    [
      "pinterest-finalize-journeys",
      "precedes",
      "pinterest-generate-copy",
      "proposal",
      [
        "r19"
      ],
      {
        "workflow": "pinterest-journey-copy-workflow"
      }
    ],
    [
      "pinterest-journey-feedback-training",
      "has_step",
      "pinterest-optimize-single-journey",
      "proposal",
      [
        "r20"
      ]
    ],
    [
      "pinterest-journey-feedback-training",
      "has_step",
      "pinterest-feedback-as-edit",
      "proposal",
      [
        "r20"
      ]
    ],
    [
      "pinterest-optimize-single-journey",
      "precedes",
      "pinterest-feedback-as-edit",
      "proposal",
      [
        "r20"
      ],
      {
        "workflow": "pinterest-journey-feedback-training"
      }
    ],
    [
      "pinterest-legacy-notifications-test",
      "has_value",
      {
        "value": 88,
        "unit": "percent change",
        "datatype": "integer"
      },
      "reported",
      [
        "r04"
      ],
      {
        "metric": "email click rate",
        "scope": "Legacy clustering journeys contrasted with interest-based notifications."
      }
    ],
    [
      "pinterest-legacy-notifications-test",
      "has_value",
      {
        "value": 32,
        "unit": "percent change",
        "datatype": "integer"
      },
      "reported",
      [
        "r04"
      ],
      {
        "metric": "push open rate",
        "scope": "Legacy clustering journeys contrasted with interest-based notifications."
      }
    ],
    [
      "pinterest-legacy-notifications-test",
      "has_value",
      {
        "value": 23,
        "unit": "percent change",
        "datatype": "integer"
      },
      "reported",
      [
        "r04"
      ],
      {
        "metric": "positive survey feedback",
        "scope": "Legacy clustering journeys contrasted with interest-based notifications."
      }
    ],
    [
      "pinterest-journey-list",
      "has_value",
      {
        "value": 12,
        "unit": "journey names",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "metric": "maximum list length",
        "scope": "Output schema.",
        "approximate": true
      }
    ],
    [
      "pinterest-journey-list",
      "has_value",
      {
        "value": 1,
        "unit": "words",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "metric": "journey name length",
        "scope": "Output schema.",
        "bound": "lower"
      }
    ],
    [
      "pinterest-journey-list",
      "has_value",
      {
        "value": 5,
        "unit": "words",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "metric": "journey name length",
        "scope": "Output schema.",
        "bound": "upper"
      }
    ],
    [
      "pinterest-activity-log",
      "has_value",
      {
        "value": 360,
        "unit": "days",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "lookback",
        "scope": "Input prompt policy."
      }
    ],
    [
      "pinterest-activity-log",
      "has_value",
      {
        "value": 150,
        "unit": "events",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "maximum event count",
        "scope": "Input prompt policy."
      }
    ],
    [
      "pinterest-journey-production-metrics",
      "has_value",
      {
        "value": 100,
        "unit": "GPUs",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "hardware footprint",
        "scope": "Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S.",
        "approximate": true
      }
    ],
    [
      "pinterest-journey-production-metrics",
      "has_value",
      {
        "value": 775,
        "unit": "requests per second",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "sustained requests",
        "scope": "Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S.",
        "approximate": true
      }
    ],
    [
      "pinterest-journey-production-metrics",
      "has_value",
      {
        "value": 1.2,
        "unit": "seconds",
        "datatype": "decimal"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "median latency",
        "scope": "Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S.",
        "approximate": true
      }
    ],
    [
      "pinterest-journey-production-metrics",
      "has_value",
      {
        "value": 3,
        "unit": "seconds",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "p95 latency",
        "scope": "Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S.",
        "approximate": true
      }
    ],
    [
      "pinterest-journey-online-test",
      "has_value",
      {
        "value": 1.1,
        "unit": "percent change",
        "datatype": "decimal"
      },
      "reported",
      [
        "r16"
      ],
      {
        "metric": "email click-through",
        "scope": "US/Canada initial rollout, legacy clustering control."
      }
    ],
    [
      "pinterest-journey-online-test",
      "has_value",
      {
        "value": 1.3,
        "unit": "percent change",
        "datatype": "decimal"
      },
      "reported",
      [
        "r16"
      ],
      {
        "metric": "push opens",
        "scope": "US/Canada initial rollout, legacy clustering control."
      }
    ],
    [
      "pinterest-pin-sid",
      "has_value",
      {
        "value": 64,
        "unit": "bits",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "identifier width"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r21": [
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
    ],
    "s09": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "fd75ea8f4e2cf658c6417a6667168081070657cd56c24221440a1d69083d0fac",
  "summary_sha256": "1b9dc5d05a144f7ceb6d8301750dc13ccbc472d6ce51c16638f0c5b2c6a726f8"
}
-->
