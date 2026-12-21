---
type: kg-source
kg_id: raschka-reasoningbook-appb
document_key: "pdf:907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75"
raw_sha256: 559a5792e802d1a0df4fa529148b8bcc4760a38d7fd0e28bf41d92e5a0bf384a
summary_sha256: 2166d0cd22306de379775e7b249612af0c9d52e582e92beb2bc907b1fe2a01cc
source_kind: book
tags: ["kg/source", "source/book", "topic/reasoning-models"]
source_url: null
published: "2026"
---
# Raschka · Exercise solutions (PDF 339–360)

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Raw note]] · [[AI Engineer - Structured/Raschka — Reasoning Model — APPB Exercise solutions|Structured note]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF pages 339–360]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/build-reasoning-model-book|Build a Reasoning Model (From Scratch)]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appb|Exercise solutions]] · description · section = appb · [[#Evidence r01|r01]] ^a-46f068fb1d84
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generation-exercises|Text generation exercises]] **has value** Unknown invented word is split into learned subwords (Ar,dw,ark,le,th,yr,x), while German words such as Haus and Garten are supported by learned vocabulary. Remove forced CPU line to benchmark on selected accelerator. · description · solutions = 2.1–2.2 · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] ^a-3ec2c813d8c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-grader-tests|Math grader test cases]] **has value** Additional tests compare lists versus tuples, scientific notation, powers, and Unicode minus. The Unicode minus case fails until normalize_text replaces it with ASCII minus. A text-with-answer case needs extract_final_candidate before passing to grader; this correctly isolates the final numeric answer. · description · solution = 3.1 · [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-6d9e2c541170
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-exercises|Math verification and evaluation exercises]] **has value** For response length, count tokenizer.encode(gen_text) during evaluation or load existing JSONL and compute over generated_text using the correct tokenizer. Table B.1: base CPU 10=97.30 tokens, base CUDA 500=96.74, reasoning CPU 10=891.80, reasoning CUDA 500=1361.21. · description · solution = 3.2 · table = B.1 · [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] ^a-7881dfc3d52d
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-benchmark-subset-study|MATH-500 subset and prompt sensitivity]] **has value** Table B.2 CUDA on n=10,50,100,500: base [30,34,27,15.3]%, reasoning [90,58,56,48.2]%. A different 50-problem dataset gives base 36%, reasoning 80%. Changing the template to ‘Problem:’ with ‘Solve the problem’ yields full-set 31.2% base and 50% reasoning in the reported run, demonstrating subset and prompt sensitivity. · reported · solutions = 3.3–3.4 · table = B.2 · [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] ^a-9efa5c8d2191
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-inference-exercises|Inference-time scaling exercises]] **has value** Implement CoT through a prompt suffix; use a pluggable sampled generator with temperature and p, then replace generation with self_consistency_vote. Resolve ties with the first item in majority_winners and recover a matching full response. In early stopping, exit as soon as a count >num_samples/2, which guarantees the same unique winner no matter how unsampled answers turn out. · description · solutions = 4.1–4.4 · [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r129|r129]] ^a-f39d3d3e8c72
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-evaluation-tiebreak-study|Self-consistency tiebreak and best-of-N comparison]] **has value** Break ties among modal answers by scoring matching full solutions or take first modal answer. Best-of-N instead keeps the maximum scorer over all candidates. Table B.3 accuracy %, min: baseline sampling+CoT 33.4/129.2; self-consistency n=3 first occurrence 43.2/328.2; heuristic 43.4/326.5; avg logprob 44.8/327.7. Table B.4 best-of-3 heuristic 40.6/327.7; avg logprob 43.2/330.2. Full MATH-500 DGX Spark CUDA. · reported · tables = B.3–B.4 · solutions = 5.1–5.4 · [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] ^a-f9087c84ccb6
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-scoring-refinement-exercises|Scoring and refinement exercises]] **has value** Replace functools.partial bound logprob scorer with heuristic_score when calling self_refinement_loop; results correspond to rows 4,5,10 of Table 5.1. · description · solution = 5.5 · [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] ^a-7301f3a403d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-partial-reward-experiment|Strict versus partial reward experiment]] **has value** Award 1 for correct boxed answers, .5 for correct numeric fallback without a box, and zero for an incorrect or unextractable answer. At the same GRPO configuration, partial rewards yield 37.8% versus strict 47.4%, despite comparable evaluation lengths. · reported · solution = 6.1 · table = B.5 · [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r201|r201]] ^a-46a4023aeb5b
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-standardized-advantage|Group-standardized advantage]] **has value** Equal reward groups give zero centered signal for every rollout, including both all-zero and all-one groups. The exercise explains why prompts whose outcomes have no relative difference are uninformative to the simplified policy loss. · description · solution = 6.2 · [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] ^a-3c0027894aa9
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-advanced-grpo-exercises|Advanced GRPO exercises]] **has value** The test cases confirm correct think-tag order→1; typo, reversed order and missing end tag→0. Use reasoning tokenizer with known IDs, encode prompt plus rollout, slice generated suffix, and test reward_format. · description · solution = 7.1 · [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] ^a-510558451d64
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-conditional-format-experiment|Conditional format reward experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-format-reward|Auxiliary reasoning format reward]] · description · [[#Evidence r212|r212]] [[#Evidence r213|r213]] ^a-04edd5d86779
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-conditional-format-experiment|Conditional format reward experiment]] **has value** Multiply format reward by binary correctness reward when conditional_reward is enabled. The supplied log using --conditional_reward exhibits an accuracy/reward crash followed by recovery. Mean format reward closely matches average correctness, so the learned delimiter behavior remains intact when answering correctly. Entropy increase still suggests potential instability. · observation · solution = 7.2 · figures = B.1–B.2 · [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] ^a-dea457fc9c52
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-exercises|Reasoning distillation exercises]] **has value** Compare filtered partition lengths: train mean 1180 tokens vs held-out validation 1106. Plot normalized length histograms with common bins (64-token increment), so the much smaller validation partition can be compared. · description · solution = 8.1 · figure = B.3 · [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r250|r250]] [[#Evidence r260|r260]] ^a-45703349995c
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-think-token-ablation|Distillation delimiter ablation]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-think-tokens|Reasoning delimiter tokens]] · description · [[#Evidence r253|r253]] [[#Evidence r268|r268]] ^a-2420aa43c503
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-think-token-ablation|Distillation delimiter ablation]] **has value** Train with omitted --use_think_tokens and evaluate with base tokenizer, max generation 4096. Printed Table B.6 without-tag and with-tag accuracy pairs: DeepSeek-R1 epochs 1–3 (31.8,30.6), (31.8,32.4), (30.2,33.6); Qwen3 epochs 1–3 (44.8,45), (39.4,43.8), (39.8,44.2). Note the loss columns in B.6 appear inconsistent with the stated ordering and Table 8.1; the original numbers are retained exactly in the source evidence. Tags mostly improved correctness in these runs. · reported · solution = 8.2 · table = B.6 · [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r249|r249]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] ^a-325f133cce9e

## Coverage

- r01 · Raw 5–8 · PDF page 339 · printed page 314 · b01 · [[#Evidence r01|evidence]] for [[#^a-46f068fb1d84|a-46f068fb1d84]]
- r02 · Raw 12–15 · PDF page 339 · printed page 314 · b02 · [[#Evidence r02|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r03 · Raw 19–22 · PDF page 339 · printed page 314 · b03 · [[#Evidence r03|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r04 · Raw 26–28 · PDF page 339 · printed page 314 · b04 · [[#Evidence r04|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r05 · Raw 32–36 · PDF page 339 · printed page 314 · b05 · [[#Evidence r05|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r06 · Raw 40–45 · PDF page 339 · printed page 314 · b06 · [[#Evidence r06|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r07 · Raw 49–51 · PDF page 339 · printed page 314 · b07 · [[#Evidence r07|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r08 · Raw 55–64 · PDF page 339 · printed page 314 · b08 · [[#Evidence r08|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r09 · Raw 68–70 · PDF page 339 · printed page 314 · b09 · [[#Evidence r09|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r10 · Raw 74–74 · PDF page 339 · printed page 314 · visual evidence · [[#Evidence r10|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r11 · Raw 78–82 · PDF page 340 · printed page 315 · b01 · navigation · Running header or printed page number at the page margin.
- r12 · Raw 86–93 · PDF page 340 · printed page 315 · b02 · [[#Evidence r12|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r13 · Raw 97–100 · PDF page 340 · printed page 315 · b03 · [[#Evidence r13|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r14 · Raw 104–109 · PDF page 340 · printed page 315 · b04 · [[#Evidence r14|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r15 · Raw 113–115 · PDF page 340 · printed page 315 · b05 · [[#Evidence r15|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r16 · Raw 119–123 · PDF page 340 · printed page 315 · b06 · [[#Evidence r16|evidence]] for [[#^a-3ec2c813d8c3|a-3ec2c813d8c3]]
- r17 · Raw 127–130 · PDF page 340 · printed page 315 · b07 · [[#Evidence r17|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r18 · Raw 134–136 · PDF page 340 · printed page 315 · b08 · [[#Evidence r18|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r19 · Raw 140–143 · PDF page 340 · printed page 315 · b09 · [[#Evidence r19|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r20 · Raw 147–149 · PDF page 340 · printed page 315 · b10 · [[#Evidence r20|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r21 · Raw 153–155 · PDF page 340 · printed page 315 · b11 · [[#Evidence r21|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r22 · Raw 159–162 · PDF page 340 · printed page 315 · b12 · [[#Evidence r22|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r23 · Raw 166–179 · PDF page 340 · printed page 315 · b13 · [[#Evidence r23|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r24 · Raw 183–186 · PDF page 340 · printed page 315 · b14 · [[#Evidence r24|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r25 · Raw 190–192 · PDF page 340 · printed page 315 · b15 · [[#Evidence r25|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r26 · Raw 196–202 · PDF page 340 · printed page 315 · b16 · [[#Evidence r26|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r27 · Raw 206–209 · PDF page 340 · printed page 315 · b17 · [[#Evidence r27|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r28 · Raw 213–213 · PDF page 340 · printed page 315 · visual evidence · [[#Evidence r28|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r29 · Raw 217–220 · PDF page 341 · printed page 316 · b01 · navigation · Running header or printed page number at the page margin.
- r30 · Raw 224–227 · PDF page 341 · printed page 316 · b02 · [[#Evidence r30|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r31 · Raw 231–233 · PDF page 341 · printed page 316 · b03 · [[#Evidence r31|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r32 · Raw 237–239 · PDF page 341 · printed page 316 · b04 · [[#Evidence r32|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r33 · Raw 243–245 · PDF page 341 · printed page 316 · b05 · [[#Evidence r33|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r34 · Raw 249–251 · PDF page 341 · printed page 316 · b06 · [[#Evidence r34|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r35 · Raw 255–259 · PDF page 341 · printed page 316 · b07 · [[#Evidence r35|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r36 · Raw 263–265 · PDF page 341 · printed page 316 · b08 · [[#Evidence r36|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r37 · Raw 269–271 · PDF page 341 · printed page 316 · b09 · [[#Evidence r37|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r38 · Raw 275–277 · PDF page 341 · printed page 316 · b10 · [[#Evidence r38|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r39 · Raw 281–286 · PDF page 341 · printed page 316 · b11 · [[#Evidence r39|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r40 · Raw 290–294 · PDF page 341 · printed page 316 · b12 · [[#Evidence r40|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r41 · Raw 298–302 · PDF page 341 · printed page 316 · b13 · [[#Evidence r41|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r42 · Raw 306–316 · PDF page 341 · printed page 316 · b14 · [[#Evidence r42|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r43 · Raw 320–322 · PDF page 341 · printed page 316 · b15 · [[#Evidence r43|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r44 · Raw 326–331 · PDF page 341 · printed page 316 · b16 · [[#Evidence r44|evidence]] for [[#^a-6d9e2c541170|a-6d9e2c541170]]
- r45 · Raw 335–339 · PDF page 342 · printed page 317 · b01 · navigation · Running header or printed page number at the page margin.
- r46 · Raw 343–345 · PDF page 342 · printed page 317 · b02 · [[#Evidence r46|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r47 · Raw 349–352 · PDF page 342 · printed page 317 · b03 · [[#Evidence r47|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r48 · Raw 356–370 · PDF page 342 · printed page 317 · b04 · [[#Evidence r48|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r49 · Raw 374–378 · PDF page 342 · printed page 317 · b05 · [[#Evidence r49|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r50 · Raw 382–384 · PDF page 342 · printed page 317 · b06 · [[#Evidence r50|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r51 · Raw 388–391 · PDF page 342 · printed page 317 · b07 · [[#Evidence r51|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r52 · Raw 395–415 · PDF page 342 · printed page 317 · b08 · [[#Evidence r52|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r53 · Raw 419–422 · PDF page 342 · printed page 317 · b09 · [[#Evidence r53|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r54 · Raw 426–428 · PDF page 342 · printed page 317 · b10 · [[#Evidence r54|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r55 · Raw 432–434 · PDF page 342 · printed page 317 · b11 · [[#Evidence r55|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r56 · Raw 438–441 · PDF page 342 · printed page 317 · b12 · [[#Evidence r56|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r57 · Raw 445–445 · PDF page 342 · printed page 317 · visual evidence · [[#Evidence r57|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r58 · Raw 449–452 · PDF page 343 · printed page 318 · b01 · navigation · Running header or printed page number at the page margin.
- r59 · Raw 456–459 · PDF page 343 · printed page 318 · b02 · [[#Evidence r59|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r60 · Raw 463–466 · PDF page 343 · printed page 318 · b03 · [[#Evidence r60|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r61 · Raw 470–496 · PDF page 343 · printed page 318 · b04 · [[#Evidence r61|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r62 · Raw 500–503 · PDF page 343 · printed page 318 · b05 · [[#Evidence r62|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r63 · Raw 507–516 · PDF page 343 · printed page 318 · b06 · [[#Evidence r63|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r64 · Raw 520–522 · PDF page 343 · printed page 318 · b07 · [[#Evidence r64|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r65 · Raw 526–528 · PDF page 343 · printed page 318 · b08 · [[#Evidence r65|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r66 · Raw 532–534 · PDF page 343 · printed page 318 · b09 · [[#Evidence r66|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r67 · Raw 538–542 · PDF page 344 · printed page 319 · b01 · navigation · Running header or printed page number at the page margin.
- r68 · Raw 546–548 · PDF page 344 · printed page 319 · b02 · [[#Evidence r68|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r69 · Raw 552–557 · PDF page 344 · printed page 319 · b03 · [[#Evidence r69|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r70 · Raw 561–566 · PDF page 344 · printed page 319 · b04 · [[#Evidence r70|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r71 · Raw 570–575 · PDF page 344 · printed page 319 · b05 · [[#Evidence r71|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r72 · Raw 579–584 · PDF page 344 · printed page 319 · b06 · [[#Evidence r72|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r73 · Raw 588–593 · PDF page 344 · printed page 319 · b07 · [[#Evidence r73|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r74 · Raw 597–600 · PDF page 344 · printed page 319 · b08 · [[#Evidence r74|evidence]] for [[#^a-7881dfc3d52d|a-7881dfc3d52d]]
- r75 · Raw 604–606 · PDF page 344 · printed page 319 · b09 · [[#Evidence r75|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r76 · Raw 610–613 · PDF page 344 · printed page 319 · b10 · [[#Evidence r76|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r77 · Raw 617–624 · PDF page 344 · printed page 319 · b11 · [[#Evidence r77|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r78 · Raw 628–633 · PDF page 344 · printed page 319 · b12 · [[#Evidence r78|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r79 · Raw 637–639 · PDF page 344 · printed page 319 · b13 · [[#Evidence r79|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r80 · Raw 643–648 · PDF page 344 · printed page 319 · b14 · [[#Evidence r80|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r81 · Raw 652–657 · PDF page 344 · printed page 319 · b15 · [[#Evidence r81|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r82 · Raw 661–666 · PDF page 344 · printed page 319 · b16 · [[#Evidence r82|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r83 · Raw 670–675 · PDF page 344 · printed page 319 · b17 · [[#Evidence r83|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r84 · Raw 679–684 · PDF page 344 · printed page 319 · b18 · [[#Evidence r84|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r85 · Raw 688–693 · PDF page 344 · printed page 319 · b19 · [[#Evidence r85|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r86 · Raw 697–702 · PDF page 344 · printed page 319 · b20 · [[#Evidence r86|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r87 · Raw 706–711 · PDF page 344 · printed page 319 · b21 · [[#Evidence r87|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r88 · Raw 715–720 · PDF page 344 · printed page 319 · b22 · [[#Evidence r88|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r89 · Raw 724–728 · PDF page 344 · printed page 319 · b23 · [[#Evidence r89|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r90 · Raw 732–732 · PDF page 344 · printed page 319 · visual evidence · [[#Evidence r90|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r91 · Raw 736–739 · PDF page 345 · printed page 320 · b01 · navigation · Running header or printed page number at the page margin.
- r92 · Raw 743–746 · PDF page 345 · printed page 320 · b02 · [[#Evidence r92|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r93 · Raw 750–752 · PDF page 345 · printed page 320 · b03 · [[#Evidence r93|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r94 · Raw 756–758 · PDF page 345 · printed page 320 · b04 · [[#Evidence r94|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r95 · Raw 762–764 · PDF page 345 · printed page 320 · b05 · [[#Evidence r95|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r96 · Raw 768–776 · PDF page 345 · printed page 320 · b06 · [[#Evidence r96|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r97 · Raw 780–782 · PDF page 345 · printed page 320 · b07 · [[#Evidence r97|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r98 · Raw 786–789 · PDF page 345 · printed page 320 · b08 · [[#Evidence r98|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r99 · Raw 793–803 · PDF page 345 · printed page 320 · b09 · [[#Evidence r99|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r100 · Raw 807–814 · PDF page 345 · printed page 320 · b10 · [[#Evidence r100|evidence]] for [[#^a-9efa5c8d2191|a-9efa5c8d2191]]
- r101 · Raw 818–821 · PDF page 345 · printed page 320 · b11 · [[#Evidence r101|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r102 · Raw 825–828 · PDF page 345 · printed page 320 · b12 · [[#Evidence r102|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r103 · Raw 832–835 · PDF page 345 · printed page 320 · b13 · [[#Evidence r103|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r104 · Raw 839–847 · PDF page 345 · printed page 320 · b14 · [[#Evidence r104|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r105 · Raw 851–855 · PDF page 346 · printed page 321 · b01 · navigation · Running header or printed page number at the page margin.
- r106 · Raw 859–865 · PDF page 346 · printed page 321 · b02 · [[#Evidence r106|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r107 · Raw 869–871 · PDF page 346 · printed page 321 · b03 · [[#Evidence r107|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r108 · Raw 875–878 · PDF page 346 · printed page 321 · b04 · [[#Evidence r108|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r109 · Raw 882–886 · PDF page 346 · printed page 321 · b05 · [[#Evidence r109|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r110 · Raw 890–917 · PDF page 346 · printed page 321 · b06 · [[#Evidence r110|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r111 · Raw 921–924 · PDF page 346 · printed page 321 · b07 · [[#Evidence r111|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r112 · Raw 928–932 · PDF page 346 · printed page 321 · b08 · [[#Evidence r112|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r113 · Raw 936–938 · PDF page 346 · printed page 321 · b09 · [[#Evidence r113|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r114 · Raw 942–946 · PDF page 346 · printed page 321 · b10 · [[#Evidence r114|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r115 · Raw 950–953 · PDF page 347 · printed page 322 · b01 · navigation · Running header or printed page number at the page margin.
- r116 · Raw 957–960 · PDF page 347 · printed page 322 · b02 · [[#Evidence r116|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r117 · Raw 964–966 · PDF page 347 · printed page 322 · b03 · [[#Evidence r117|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r118 · Raw 970–972 · PDF page 347 · printed page 322 · b04 · [[#Evidence r118|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r119 · Raw 976–1027 · PDF page 347 · printed page 322 · b05 · [[#Evidence r119|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r120 · Raw 1031–1035 · PDF page 348 · printed page 323 · b01 · navigation · Running header or printed page number at the page margin.
- r121 · Raw 1039–1058 · PDF page 348 · printed page 323 · b02 · [[#Evidence r121|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r122 · Raw 1062–1065 · PDF page 348 · printed page 323 · b03 · [[#Evidence r122|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r123 · Raw 1069–1071 · PDF page 348 · printed page 323 · b04 · [[#Evidence r123|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r124 · Raw 1075–1079 · PDF page 348 · printed page 323 · b05 · [[#Evidence r124|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r125 · Raw 1083–1088 · PDF page 348 · printed page 323 · b06 · [[#Evidence r125|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r126 · Raw 1092–1095 · PDF page 348 · printed page 323 · b07 · [[#Evidence r126|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r127 · Raw 1099–1118 · PDF page 348 · printed page 323 · b08 · [[#Evidence r127|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r128 · Raw 1122–1125 · PDF page 349 · printed page 324 · b01 · navigation · Running header or printed page number at the page margin.
- r129 · Raw 1129–1145 · PDF page 349 · printed page 324 · b02 · [[#Evidence r129|evidence]] for [[#^a-f39d3d3e8c72|a-f39d3d3e8c72]]
- r130 · Raw 1149–1152 · PDF page 349 · printed page 324 · b03 · [[#Evidence r130|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r131 · Raw 1156–1158 · PDF page 349 · printed page 324 · b04 · [[#Evidence r131|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r132 · Raw 1162–1167 · PDF page 349 · printed page 324 · b05 · [[#Evidence r132|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r133 · Raw 1171–1201 · PDF page 349 · printed page 324 · b06 · [[#Evidence r133|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r134 · Raw 1205–1209 · PDF page 350 · printed page 325 · b01 · navigation · Running header or printed page number at the page margin.
- r135 · Raw 1213–1216 · PDF page 350 · printed page 325 · b02 · [[#Evidence r135|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r136 · Raw 1220–1222 · PDF page 350 · printed page 325 · b03 · [[#Evidence r136|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r137 · Raw 1226–1231 · PDF page 350 · printed page 325 · b04 · [[#Evidence r137|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r138 · Raw 1235–1241 · PDF page 350 · printed page 325 · b05 · [[#Evidence r138|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r139 · Raw 1245–1251 · PDF page 350 · printed page 325 · b06 · [[#Evidence r139|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r140 · Raw 1255–1261 · PDF page 350 · printed page 325 · b07 · [[#Evidence r140|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r141 · Raw 1265–1271 · PDF page 350 · printed page 325 · b08 · [[#Evidence r141|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r142 · Raw 1275–1281 · PDF page 350 · printed page 325 · b09 · [[#Evidence r142|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r143 · Raw 1285–1287 · PDF page 350 · printed page 325 · b10 · [[#Evidence r143|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r144 · Raw 1291–1297 · PDF page 350 · printed page 325 · b11 · [[#Evidence r144|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r145 · Raw 1301–1303 · PDF page 350 · printed page 325 · b12 · [[#Evidence r145|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r146 · Raw 1307–1331 · PDF page 350 · printed page 325 · b13 · [[#Evidence r146|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r147 · Raw 1335–1335 · PDF page 350 · printed page 325 · visual evidence · [[#Evidence r147|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r148 · Raw 1339–1342 · PDF page 351 · printed page 326 · b01 · navigation · Running header or printed page number at the page margin.
- r149 · Raw 1346–1367 · PDF page 351 · printed page 326 · b02 · [[#Evidence r149|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r150 · Raw 1371–1374 · PDF page 351 · printed page 326 · b03 · [[#Evidence r150|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r151 · Raw 1378–1380 · PDF page 351 · printed page 326 · b04 · [[#Evidence r151|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r152 · Raw 1384–1389 · PDF page 351 · printed page 326 · b05 · [[#Evidence r152|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r153 · Raw 1393–1399 · PDF page 351 · printed page 326 · b06 · [[#Evidence r153|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r154 · Raw 1403–1409 · PDF page 351 · printed page 326 · b07 · [[#Evidence r154|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r155 · Raw 1413–1419 · PDF page 351 · printed page 326 · b08 · [[#Evidence r155|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r156 · Raw 1423–1426 · PDF page 351 · printed page 326 · b09 · [[#Evidence r156|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r157 · Raw 1430–1432 · PDF page 351 · printed page 326 · b10 · [[#Evidence r157|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r158 · Raw 1436–1438 · PDF page 351 · printed page 326 · b11 · [[#Evidence r158|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r159 · Raw 1442–1444 · PDF page 351 · printed page 326 · b12 · [[#Evidence r159|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r160 · Raw 1448–1461 · PDF page 351 · printed page 326 · b13 · [[#Evidence r160|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r161 · Raw 1465–1465 · PDF page 351 · printed page 326 · visual evidence · [[#Evidence r161|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r162 · Raw 1469–1473 · PDF page 352 · printed page 327 · b01 · navigation · Running header or printed page number at the page margin.
- r163 · Raw 1477–1484 · PDF page 352 · printed page 327 · b02 · [[#Evidence r163|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r164 · Raw 1488–1490 · PDF page 352 · printed page 327 · b03 · [[#Evidence r164|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r165 · Raw 1494–1496 · PDF page 352 · printed page 327 · b04 · [[#Evidence r165|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r166 · Raw 1500–1503 · PDF page 352 · printed page 327 · b05 · [[#Evidence r166|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r167 · Raw 1507–1522 · PDF page 352 · printed page 327 · b06 · [[#Evidence r167|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r168 · Raw 1526–1528 · PDF page 352 · printed page 327 · b07 · [[#Evidence r168|evidence]] for [[#^a-f9087c84ccb6|a-f9087c84ccb6]]
- r169 · Raw 1532–1534 · PDF page 352 · printed page 327 · b08 · [[#Evidence r169|evidence]] for [[#^a-7301f3a403d6|a-7301f3a403d6]]
- r170 · Raw 1538–1541 · PDF page 352 · printed page 327 · b09 · [[#Evidence r170|evidence]] for [[#^a-7301f3a403d6|a-7301f3a403d6]]
- r171 · Raw 1545–1565 · PDF page 352 · printed page 327 · b10 · [[#Evidence r171|evidence]] for [[#^a-7301f3a403d6|a-7301f3a403d6]]
- r172 · Raw 1569–1572 · PDF page 353 · printed page 328 · b01 · navigation · Running header or printed page number at the page margin.
- r173 · Raw 1576–1581 · PDF page 353 · printed page 328 · b02 · [[#Evidence r173|evidence]] for [[#^a-7301f3a403d6|a-7301f3a403d6]]
- r174 · Raw 1585–1587 · PDF page 353 · printed page 328 · b03 · [[#Evidence r174|evidence]] for [[#^a-7301f3a403d6|a-7301f3a403d6]]
- r175 · Raw 1591–1606 · PDF page 353 · printed page 328 · b04 · [[#Evidence r175|evidence]] for [[#^a-7301f3a403d6|a-7301f3a403d6]]
- r176 · Raw 1610–1613 · PDF page 353 · printed page 328 · b05 · [[#Evidence r176|evidence]] for [[#^a-7301f3a403d6|a-7301f3a403d6]]
- r177 · Raw 1617–1620 · PDF page 353 · printed page 328 · b06 · [[#Evidence r177|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r178 · Raw 1624–1626 · PDF page 353 · printed page 328 · b07 · [[#Evidence r178|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r179 · Raw 1630–1632 · PDF page 353 · printed page 328 · b08 · [[#Evidence r179|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r180 · Raw 1636–1638 · PDF page 353 · printed page 328 · b09 · [[#Evidence r180|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r181 · Raw 1642–1666 · PDF page 353 · printed page 328 · b10 · [[#Evidence r181|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r182 · Raw 1670–1674 · PDF page 354 · printed page 329 · b01 · navigation · Running header or printed page number at the page margin.
- r183 · Raw 1678–1682 · PDF page 354 · printed page 329 · b02 · [[#Evidence r183|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r184 · Raw 1686–1688 · PDF page 354 · printed page 329 · b03 · [[#Evidence r184|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r185 · Raw 1692–1697 · PDF page 354 · printed page 329 · b04 · [[#Evidence r185|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r186 · Raw 1701–1706 · PDF page 354 · printed page 329 · b05 · [[#Evidence r186|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r187 · Raw 1710–1712 · PDF page 354 · printed page 329 · b06 · [[#Evidence r187|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r188 · Raw 1716–1724 · PDF page 354 · printed page 329 · b07 · [[#Evidence r188|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r189 · Raw 1728–1736 · PDF page 354 · printed page 329 · b08 · [[#Evidence r189|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r190 · Raw 1740–1742 · PDF page 354 · printed page 329 · b09 · [[#Evidence r190|evidence]] for [[#^a-3c0027894aa9|a-3c0027894aa9]]
- r191 · Raw 1746–1750 · PDF page 354 · printed page 329 · b10 · [[#Evidence r191|evidence]] for [[#^a-3c0027894aa9|a-3c0027894aa9]]
- r192 · Raw 1754–1761 · PDF page 354 · printed page 329 · b11 · [[#Evidence r192|evidence]] for [[#^a-3c0027894aa9|a-3c0027894aa9]]
- r193 · Raw 1765–1767 · PDF page 354 · printed page 329 · b12 · [[#Evidence r193|evidence]] for [[#^a-3c0027894aa9|a-3c0027894aa9]]
- r194 · Raw 1771–1774 · PDF page 354 · printed page 329 · b13 · [[#Evidence r194|evidence]] for [[#^a-3c0027894aa9|a-3c0027894aa9]]
- r195 · Raw 1778–1782 · PDF page 354 · printed page 329 · b14 · [[#Evidence r195|evidence]] for [[#^a-3c0027894aa9|a-3c0027894aa9]]
- r196 · Raw 1786–1792 · PDF page 354 · printed page 329 · b15 · [[#Evidence r196|evidence]] for [[#^a-3c0027894aa9|a-3c0027894aa9]]
- r197 · Raw 1796–1799 · PDF page 354 · printed page 329 · b16 · [[#Evidence r197|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r198 · Raw 1803–1805 · PDF page 354 · printed page 329 · b17 · [[#Evidence r198|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r199 · Raw 1809–1812 · PDF page 354 · printed page 329 · b18 · [[#Evidence r199|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r200 · Raw 1816–1823 · PDF page 354 · printed page 329 · b19 · [[#Evidence r200|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r201 · Raw 1827–1827 · PDF page 354 · printed page 329 · visual evidence · [[#Evidence r201|evidence]] for [[#^a-46a4023aeb5b|a-46a4023aeb5b]]
- r202 · Raw 1831–1834 · PDF page 355 · printed page 330 · b01 · navigation · Running header or printed page number at the page margin.
- r203 · Raw 1838–1877 · PDF page 355 · printed page 330 · b02 · [[#Evidence r203|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r204 · Raw 1881–1883 · PDF page 355 · printed page 330 · b03 · [[#Evidence r204|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r205 · Raw 1887–1889 · PDF page 355 · printed page 330 · b04 · [[#Evidence r205|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r206 · Raw 1893–1898 · PDF page 355 · printed page 330 · b05 · [[#Evidence r206|evidence]] for [[#^a-510558451d64|a-510558451d64]]
- r207 · Raw 1902–1904 · PDF page 355 · printed page 330 · b06 · [[#Evidence r207|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r208 · Raw 1908–1911 · PDF page 355 · printed page 330 · b07 · [[#Evidence r208|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r209 · Raw 1915–1917 · PDF page 355 · printed page 330 · b08 · [[#Evidence r209|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r210 · Raw 1921–1925 · PDF page 356 · printed page 331 · b01 · navigation · Running header or printed page number at the page margin.
- r211 · Raw 1929–1931 · PDF page 356 · printed page 331 · b02 · [[#Evidence r211|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r212 · Raw 1935–1939 · PDF page 356 · printed page 331 · b03 · [[#Evidence r212|evidence]] for [[#^a-04edd5d86779|a-04edd5d86779]] [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r213 · Raw 1943–1946 · PDF page 356 · printed page 331 · b04 · [[#Evidence r213|evidence]] for [[#^a-04edd5d86779|a-04edd5d86779]] [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r214 · Raw 1950–1953 · PDF page 356 · printed page 331 · b05 · [[#Evidence r214|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r215 · Raw 1957–1967 · PDF page 356 · printed page 331 · b06 · [[#Evidence r215|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r216 · Raw 1971–1974 · PDF page 356 · printed page 331 · b07 · [[#Evidence r216|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r217 · Raw 1978–1981 · PDF page 356 · printed page 331 · b08 · [[#Evidence r217|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r218 · Raw 1985–1988 · PDF page 356 · printed page 331 · b09 · [[#Evidence r218|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r219 · Raw 1992–1994 · PDF page 356 · printed page 331 · b10 · [[#Evidence r219|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r220 · Raw 1998–2001 · PDF page 356 · printed page 331 · b11 · [[#Evidence r220|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r221 · Raw 2005–2005 · PDF page 356 · printed page 331 · visual evidence · [[#Evidence r221|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r222 · Raw 2009–2012 · PDF page 357 · printed page 332 · b01 · navigation · Running header or printed page number at the page margin.
- r223 · Raw 2016–2019 · PDF page 357 · printed page 332 · b02 · [[#Evidence r223|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r224 · Raw 2023–2027 · PDF page 357 · printed page 332 · b03 · [[#Evidence r224|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r225 · Raw 2031–2036 · PDF page 357 · printed page 332 · b04 · [[#Evidence r225|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r226 · Raw 2040–2043 · PDF page 357 · printed page 332 · b05 · [[#Evidence r226|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r227 · Raw 2047–2050 · PDF page 357 · printed page 332 · b06 · [[#Evidence r227|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r228 · Raw 2054–2056 · PDF page 357 · printed page 332 · b07 · [[#Evidence r228|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r229 · Raw 2060–2065 · PDF page 357 · printed page 332 · b08 · [[#Evidence r229|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r230 · Raw 2069–2073 · PDF page 357 · printed page 332 · b09 · [[#Evidence r230|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r231 · Raw 2077–2079 · PDF page 357 · printed page 332 · b10 · [[#Evidence r231|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r232 · Raw 2083–2083 · PDF page 357 · printed page 332 · visual evidence · [[#Evidence r232|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r233 · Raw 2087–2091 · PDF page 358 · printed page 333 · b01 · navigation · Running header or printed page number at the page margin.
- r234 · Raw 2095–2098 · PDF page 358 · printed page 333 · b02 · [[#Evidence r234|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r235 · Raw 2102–2104 · PDF page 358 · printed page 333 · b03 · [[#Evidence r235|evidence]] for [[#^a-dea457fc9c52|a-dea457fc9c52]]
- r236 · Raw 2108–2111 · PDF page 358 · printed page 333 · b04 · [[#Evidence r236|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r237 · Raw 2115–2117 · PDF page 358 · printed page 333 · b05 · [[#Evidence r237|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r238 · Raw 2121–2124 · PDF page 358 · printed page 333 · b06 · [[#Evidence r238|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r239 · Raw 2128–2134 · PDF page 358 · printed page 333 · b07 · [[#Evidence r239|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r240 · Raw 2138–2141 · PDF page 358 · printed page 333 · b08 · [[#Evidence r240|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r241 · Raw 2145–2147 · PDF page 358 · printed page 333 · b09 · [[#Evidence r241|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r242 · Raw 2151–2168 · PDF page 358 · printed page 333 · b10 · [[#Evidence r242|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r243 · Raw 2172–2174 · PDF page 358 · printed page 333 · b11 · [[#Evidence r243|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r244 · Raw 2178–2181 · PDF page 358 · printed page 333 · b12 · [[#Evidence r244|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r245 · Raw 2185–2187 · PDF page 358 · printed page 333 · b13 · [[#Evidence r245|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r246 · Raw 2191–2194 · PDF page 358 · printed page 333 · b14 · [[#Evidence r246|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r247 · Raw 2198–2204 · PDF page 358 · printed page 333 · b15 · [[#Evidence r247|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r248 · Raw 2208–2211 · PDF page 359 · printed page 334 · b01 · navigation · Running header or printed page number at the page margin.
- r249 · Raw 2215–2218 · PDF page 359 · printed page 334 · b02 · [[#Evidence r249|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r250 · Raw 2222–2224 · PDF page 359 · printed page 334 · b03 · [[#Evidence r250|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r251 · Raw 2228–2230 · PDF page 359 · printed page 334 · b04 · [[#Evidence r251|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r252 · Raw 2234–2241 · PDF page 359 · printed page 334 · b05 · [[#Evidence r252|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r253 · Raw 2245–2249 · PDF page 359 · printed page 334 · b06 · [[#Evidence r253|evidence]] for [[#^a-2420aa43c503|a-2420aa43c503]] [[#^a-325f133cce9e|a-325f133cce9e]]
- r254 · Raw 2253–2255 · PDF page 359 · printed page 334 · b07 · [[#Evidence r254|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r255 · Raw 2259–2264 · PDF page 359 · printed page 334 · b08 · [[#Evidence r255|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r256 · Raw 2268–2274 · PDF page 359 · printed page 334 · b09 · [[#Evidence r256|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r257 · Raw 2278–2284 · PDF page 359 · printed page 334 · b10 · [[#Evidence r257|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r258 · Raw 2288–2294 · PDF page 359 · printed page 334 · b11 · [[#Evidence r258|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r259 · Raw 2298–2304 · PDF page 359 · printed page 334 · b12 · [[#Evidence r259|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r260 · Raw 2308–2308 · PDF page 359 · printed page 334 · visual evidence · [[#Evidence r260|evidence]] for [[#^a-45703349995c|a-45703349995c]]
- r261 · Raw 2312–2316 · PDF page 360 · printed page 335 · b01 · navigation · Running header or printed page number at the page margin.
- r262 · Raw 2320–2322 · PDF page 360 · printed page 335 · b02 · [[#Evidence r262|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r263 · Raw 2326–2331 · PDF page 360 · printed page 335 · b03 · [[#Evidence r263|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r264 · Raw 2335–2341 · PDF page 360 · printed page 335 · b04 · [[#Evidence r264|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r265 · Raw 2345–2351 · PDF page 360 · printed page 335 · b05 · [[#Evidence r265|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r266 · Raw 2355–2361 · PDF page 360 · printed page 335 · b06 · [[#Evidence r266|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r267 · Raw 2365–2371 · PDF page 360 · printed page 335 · b07 · [[#Evidence r267|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- r268 · Raw 2375–2379 · PDF page 360 · printed page 335 · b08 · [[#Evidence r268|evidence]] for [[#^a-2420aa43c503|a-2420aa43c503]] [[#^a-325f133cce9e|a-325f133cce9e]]
- r269 · Raw 2383–2383 · PDF page 360 · printed page 335 · visual evidence · [[#Evidence r269|evidence]] for [[#^a-325f133cce9e|a-325f133cce9e]]
- s01 · Structured 3–3 · Exercise solutions · navigation · Book index and original PDF link.
- s02 · Structured 5–5 · Exercise solutions · navigation · Book index and original PDF link.

### Evidence r01

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b01 · lines 5–8 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> appendix B
> Exercise solutions
> ````

### Evidence r02

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b02 · lines 12–15 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> The complete code examples for the exercise solutions can be found in the supple­
> mentary GitHub repository at https://github.com/rasbt/reasoning-from-scratch.
> ````

### Evidence r03

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b03 · lines 19–22 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> B.1	
> Chapter 2
> ````

### Evidence r04

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b04 · lines 26–28 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> Exercise 2.1: Encoding unknown words
> ````

### Evidence r05

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b05 · lines 32–36 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> We can use a prompt similar to “Hello, Ardwarklethyrx. Haus und Garten.”, which 
> contains a made-up word ("Ardwarklethyrx") and three words in a non-English lan­
> guage (German):
> ````

### Evidence r06

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b06 · lines 40–45 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> prompt = "Hello, Ardwarklethyrx. Haus und Garten."
> input_token_ids_list = tokenizer.encode(prompt)
> for i in input_token_ids_list:
>     print(f"{[i]} --> {tokenizer.decode([i])}")
> ````

### Evidence r07

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b07 · lines 49–51 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> The output is:
> ````

### Evidence r08

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b08 · lines 55–64 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> [9707] --> Hello
> [11] --> ,
> [1644] -->  Ar
> [29406] --> dw
> [838] --> ark
> [273] --> le
> [339] --> th
> [10920] --> yr
> ````

### Evidence r09

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · b09 · lines 68–70 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> ````text
> 314
> ````

### Evidence r10

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 339 · printed page 314 · visual evidence · lines 74–74 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|PDF page 339]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|View original page]]

### Evidence r12

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b02 · lines 86–93 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> [87] --> x
> [13] --> .
> [47375] -->  Haus
> [2030] -->  und
> [93912] -->  Garten
> [13] --> .
> ````

### Evidence r13

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b03 · lines 97–100 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> As you can see, unknown words are broken into smaller subwords or even single 
> tokens; this allows the tokenizer and LLM to handle any input.
> ````

### Evidence r14

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b04 · lines 104–109 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> German words are not broken down into characters or even subwords here, suggest­
> ing that the tokenizer has seen German texts during training. This also suggests that the 
> LLM was likely trained on German texts too and should be able to handle at least some 
> non-English languages well.
> ````

### Evidence r15

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b05 · lines 113–115 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> Exercise 2.2: Rerun code on non-CPU devices
> ````

### Evidence r16

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b06 · lines 119–123 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> We can simply delete the line device = torch.device("cpu") in listing 2.1 and then 
> rerun the rest of the code in chapter 2 as is. Reference numbers for the hardware I 
> used to run the code are provided in table 2.1 at the end of chapter 2.
> ````

### Evidence r17

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b07 · lines 127–130 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> B.2	
> Chapter 3
> ````

### Evidence r18

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b08 · lines 134–136 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> Exercise 3.1: Adding more test cases
> ````

### Evidence r19

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b09 · lines 140–143 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> There are endlessly many test cases we can add. This is a selection of some interesting 
> ones:
> ````

### Evidence r20

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b10 · lines 147–149 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> Different bracket types
> ````

### Evidence r21

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b11 · lines 153–155 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> Scientific notation
> ````

### Evidence r22

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b12 · lines 159–162 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> Algebraic simplification 
> with caret exponent
> ````

### Evidence r23

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b13 · lines 166–179 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> from reasoning_from_scratch.ch03 import (
>     run_demos_table
> )
>  
> more_tests = [
>     ("check_17", "[1, 2]", "(1, 2)", True),  
>     ("check_18", "1e-3", "0.001", True),  
>     ("check_19", "(-3)^2", "9", True),  
>     ("check_20", "−1", "-1", True),  
>  
> ]
> run_demos_table(more_tests)
> ````

### Evidence r24

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b14 · lines 183–186 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> Unicode minus (U+2212) vs. 
> ASCII hyphen-minus
> ````

### Evidence r25

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b15 · lines 190–192 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> The output follows:
> ````

### Evidence r26

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b16 · lines 196–202 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> Test     | Expect | Got   | Status
> check_17 | True   | True  | PASS
> check_18 | True   | True  | PASS
> check_19 | True   | True  | PASS
> check_20 | True   | False | FAIL
> ````

### Evidence r27

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · b17 · lines 206–209 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> ````text
> As you can see, the tests pass in all cases except for check_20, which swaps the regular 
> minus sign with a Unicode version of a minus sign that looks indistinguishable to the 
> ````

### Evidence r28

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 340 · printed page 315 · visual evidence · lines 213–213 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|PDF page 340]]

> Page inventory records 0 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|View original page]]

### Evidence r30

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b02 · lines 224–227 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> human eye (depending on the font or editor you are using). We could fix this test case 
> by adding one of the following lines anywhere in the normalize_text function:
> ````

### Evidence r31

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b03 · lines 231–233 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> text = text.replace("−", "-")
> ````

### Evidence r32

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b04 · lines 237–239 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> or
> ````

### Evidence r33

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b05 · lines 243–245 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> text = text.replace("\u2212", "-")
> ````

### Evidence r34

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b06 · lines 249–251 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> Here is another interesting test:
> ````

### Evidence r35

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b07 · lines 255–259 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> extra_tests_1 = [
>     ("check_21", "Text around answer 3.", "3", True)
> ]
> ````

### Evidence r36

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b08 · lines 263–265 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> You can run it with the following code:
> ````

### Evidence r37

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b09 · lines 269–271 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> run_demos_table(extra_tests_1)
> ````

### Evidence r38

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b10 · lines 275–277 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> But it fails the test:
> ````

### Evidence r39

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b11 · lines 281–286 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> Test     | Expect | Got   | Status
> check_21 | True   | False | FAIL  
>  
> Passed 0/1
> ````

### Evidence r40

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b12 · lines 290–294 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> While it may seem that the code cannot handle cases that contain text, this is actually a 
> poorly designed test. In practice, the run_demos_table function is intended specifically 
> to test the grade_answer function; nothing more, nothing less.
> ````

### Evidence r41

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b13 · lines 298–302 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> The grade_answer function would never receive the entire answer in this text form 
> because the answer would have been extracted from the text before being passed to it. 
> If we want to test text answers, we need to call the test as follows:
> ````

### Evidence r42

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b14 · lines 306–316 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> from reasoning_from_scratch.ch03 import (
>     extract_final_candidate
> )
> extra_tests_2 = [
>     ("check_21",
>      extract_final_candidate("Text around answer 3."),
>      "3", True)
> ]
> run_demos_table(extra_tests_2)
> ````

### Evidence r43

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b15 · lines 320–322 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> As you can see from the output, it now passes the test:
> ````

### Evidence r44

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 341 · printed page 316 · b16 · lines 326–331 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=341|PDF page 341]]

> ````text
> Test     | Expect | Got  | Status
> check_21 | True   | True | PASS  
>  
> Passed 1/1
> ````

### Evidence r46

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b02 · lines 343–345 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> Exercise 3.2: Calculating the average response length
> ````

### Evidence r47

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b03 · lines 349–352 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> There are two options for calculating the average response length. The first is to mod­
> ify the evaluate_math500_stream function (listing 3.13) by adding the following lines:
> ````

### Evidence r48

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b04 · lines 356–370 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> # ...
> # below `num_correct = 0`
> total_len = 0
>  
> # ...
> # inside for i, row in enumerate(math_data, start=1):
> # anywhere below `gen_text = ...`
> total_len += len(tokenizer.encode(gen_text))
>  
> # ...
> # anywhere at the bottom before the return statement
> avg_len = total_len / num_examples
> print(f"Average length: {avg_len:.2f} tokens")
> ````

### Evidence r49

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b05 · lines 374–378 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> Alternatively, the second option is to calculate the response lengths from the .jsonl 
> files created when we ran the evaluate_math500_stream function in the main chapter. 
> This way, we avoid having to rerun the evaluation.
> ````

### Evidence r50

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b06 · lines 382–384 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> First, we load the .jsonl file as follows:
> ````

### Evidence r51

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b07 · lines 388–391 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> You may need to 
> adjust this path.
> ````

### Evidence r52

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b08 · lines 395–415 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> import json
> from pathlib import Path
>  
> WHICH_MODEL = "base"
> dev_name = "mps"
>  
> local_path = Path(f"math500-{dev_name}.jsonl")  
> if not local_path.exists():
>     raise FileNotFoundError(
>         f"{local_path} not found. Run ch03_main.ipynb to create it."
>     )
>  
> results = []
> with open(local_path, "r") as f:
>     for line in f:
>         if line.strip():
>             results.append(json.loads(line))
>  
> print("Number of entries:", len(results))
> ````

### Evidence r53

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b09 · lines 419–422 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> Let’s print the dictionary keys to get a better idea of how the results dataset is 
> structured:
> ````

### Evidence r54

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b10 · lines 426–428 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> print(results[0].keys())
> ````

### Evidence r55

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b11 · lines 432–434 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> This prints the following:
> ````

### Evidence r56

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · b12 · lines 438–441 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> ````text
> dict_keys(['index', 'problem', 'gtruth_answer', 'generated_text', 
> 'extracted', 'correct'])
> ````

### Evidence r57

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 342 · printed page 317 · visual evidence · lines 445–445 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|PDF page 342]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|View original page]]

### Evidence r59

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b02 · lines 456–459 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> Each entry has multiple keys, but we are interested only in the generated_text key, 
> which contains the model’s full answer. 
> ````

### Evidence r60

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b03 · lines 463–466 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> Next, we need to load the tokenizer so we can tokenize the answer text before calcu­
> lating the number of tokens. This is similar to the code we used in listing 3.1:
> ````

### Evidence r61

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b04 · lines 470–496 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> from reasoning_from_scratch.qwen3 import (
>     download_qwen3_small,
>     Qwen3Tokenizer
> )
>  
> if WHICH_MODEL == "base":
>  
>     download_qwen3_small(
>         kind="base", tokenizer_only=True, out_dir="qwen3"
>     )
>     tokenizer_path = Path("qwen3") / "tokenizer-base.json"
>     tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
>  
> elif WHICH_MODEL == "reasoning":
>  
>     download_qwen3_small(
>         kind="reasoning", tokenizer_only=True, out_dir="qwen3"
>     )
>     tokenizer_path = Path("qwen3") / "tokenizer-reasoning.json"
>     tokenizer = Qwen3Tokenizer(
>         tokenizer_file_path=tokenizer_path,
>         apply_chat_template=True,
>         add_generation_prompt=True,
>         add_thinking=True,
>     )
> ````

### Evidence r62

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b05 · lines 500–503 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> Now we can calculate the average length as follows, which is similar to how we could 
> have modified the evaluate_math500_stream function:
> ````

### Evidence r63

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b06 · lines 507–516 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> total_len = 0
>  
> for item in results:
>     num_tokens = len(tokenizer.encode(item["generated_text"]))
>     total_len += num_tokens
>  
> avg_len = total_len / len(results)
> print(f"Average length: {avg_len:.2f} tokens")
> ````

### Evidence r64

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b07 · lines 520–522 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> The resulting average length is as follows:
> ````

### Evidence r65

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b08 · lines 526–528 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> Average length: 98.00 tokens
> ````

### Evidence r66

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 343 · printed page 318 · b09 · lines 532–534 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=343|PDF page 343]]

> ````text
> Table B.1 lists the average lengths for the different models and subsets.
> ````

### Evidence r68

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b02 · lines 546–548 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Table B.1  Average number of tokens on MATH-500
> ````

### Evidence r69

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b03 · lines 552–557 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Model
> Device
> Average length
> MATH-500 size
> ````

### Evidence r70

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b04 · lines 561–566 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Base
> CPU
> 97.30
> 10
> ````

### Evidence r71

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b05 · lines 570–575 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Base
> CUDA
> 96.74
> 500
> ````

### Evidence r72

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b06 · lines 579–584 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Reasoning
> CPU
> 891.80
> 10
> ````

### Evidence r73

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b07 · lines 588–593 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Reasoning
> CUDA
> 1361.21
> 500
> ````

### Evidence r74

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b08 · lines 597–600 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> As you can see from the results in table B.1, and as expected, the reasoning model gen­
> erates much longer responses (in this case, approximately 10 times longer).
> ````

### Evidence r75

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b09 · lines 604–606 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Exercise 3.3: Extending or changing the evaluation dataset
> ````

### Evidence r76

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b10 · lines 610–613 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> To evaluate the model on a larger dataset, you can simply change math_data[:10] to a 
> different slice or larger number (up to 500) in the following function call:
> ````

### Evidence r77

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b11 · lines 617–624 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> num_correct, num_examples, acc = evaluate_math500_stream(
>     model, tokenizer, device, 
>     math_data=math_data[:10],
>     max_new_tokens=2048,
>     verbose=False
> )
> ````

### Evidence r78

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b12 · lines 628–633 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Table B.2 shows the accuracy values for different dataset sizes. (Since the MATH-500 
> test set is already shuffled, no additional shuffling was applied.) As you can see, the first 
> 10 examples are not very representative of MATH-500 performance on the full set of 
> 500 examples.
> ````

### Evidence r79

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b13 · lines 637–639 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Table B.2  Accuracies for different MATH-500 dataset sizes
> ````

### Evidence r80

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b14 · lines 643–648 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Model
> Device
> Accuracy
> MATH-500 size
> ````

### Evidence r81

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b15 · lines 652–657 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Base
> CUDA
> 30.0%
> 10
> ````

### Evidence r82

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b16 · lines 661–666 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Base
> CUDA
> 34.0%
> 50
> ````

### Evidence r83

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b17 · lines 670–675 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Base
> CUDA
> 27.0%
> 100
> ````

### Evidence r84

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b18 · lines 679–684 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Base
> CUDA
> 15.3%
> 500
> ````

### Evidence r85

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b19 · lines 688–693 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Reasoning
> CUDA
> 90.0%
> 10
> ````

### Evidence r86

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b20 · lines 697–702 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Reasoning
> CUDA
> 58.0%
> 50
> ````

### Evidence r87

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b21 · lines 706–711 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Reasoning
> CUDA
> 56.0%
> 100
> ````

### Evidence r88

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b22 · lines 715–720 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> Reasoning
> CUDA
> 48.2%
> 500
> ````

### Evidence r89

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · b23 · lines 724–728 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> ````text
> We can also create an entirely new dataset in a style similar to MATH-500. For example, 
> this book’s repository includes a dataset in MATH-500 style; we can use it by changing 
> the filename from math500_test.json to math_new50_exercise.json in the chapter’s 
> ````

### Evidence r90

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 344 · printed page 319 · visual evidence · lines 732–732 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|PDF page 344]]

> Page inventory records 0 embedded image placements and 68 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|View original page]]

### Evidence r92

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b02 · lines 743–746 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> code (this dataset is included in the book’s GitHub repository at https://github.com/
> rasbt/reasoning-from-scratch/tree/main/ch03/01_main-chapter-code).
> ````

### Evidence r93

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b03 · lines 750–752 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> The performance of the models is as follows:
> ````

### Evidence r94

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b04 · lines 756–758 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> ¡ Base: 36.0% (18/50)
> ````

### Evidence r95

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b05 · lines 762–764 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> ¡ Reasoning: 80.0% (40/50)
> ````

### Evidence r96

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b06 · lines 768–776 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> On the new 50-example dataset, the base model reaches 36.0% accuracy, which is close 
> to its 34.0% accuracy on the 50-example MATH-500 subset shown in table B.2. The 
> reasoning model reaches 80.0% accuracy on the new dataset, which is higher than 
> its 58.0% accuracy on the same MATH-500 subset. This suggests that the reasoning 
> model’s strong performance is not limited to the original MATH-500 examples. While 
> possible overlap with Qwen3’s training data cannot be ruled out, these results do not 
> show signs of extensive overfitting to MATH-500.
> ````

### Evidence r97

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b07 · lines 780–782 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> Exercise 3.4: Experimenting with different prompt templates
> ````

### Evidence r98

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b08 · lines 786–789 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> We could use an alternative prompt, similar to the one suggested in the chapter, that 
> uses the word “problem” instead of “question”:
> ````

### Evidence r99

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b09 · lines 793–803 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> def render_prompt(prompt):
>     template = (
>         "You are a helpful math assistant.\n"
>         "Solve the problem and write the final "
>         "result on a new line as:\n"
>         "\\boxed{ANSWER}\n\n"
>         f"Problem:\n{prompt}\n\nAnswer:"
>     )
>     return template
> ````

### Evidence r100

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b10 · lines 807–814 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> On the 500 examples, using this prompt improves the base model’s performance from 
> 15.3% to 31.2%. It also improves the reasoning model’s performance from 48.2% to 
> 50.0%.
> From these observations, we may conclude that the base model is much more sensitive 
> to the prompt format (likely due to memorizing some prompt-formatted MATH-500 exam­
> ples from the training set) than the reasoning model. The latter seems largely unaffected.
> ````

### Evidence r101

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b11 · lines 818–821 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> B.3	
> Chapter 4
> ````

### Evidence r102

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b12 · lines 825–828 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> Exercise 4.1: Using chain-of-thought prompting on MATH-500
> The modification only requires adding a prompt suffix such as "\n\nExplain step by 
> ````

### Evidence r103

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b13 · lines 832–835 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> step." after applying the prompt template. Only a very small portion of code in the 
> MATH-500 evaluation function from chapter 3 needs to be updated, as follows:
> ````

### Evidence r104

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 345 · printed page 320 · b14 · lines 839–847 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=345|PDF page 345]]

> ````text
> def evaluate_math500_stream(...):
>     # ...
>         for i, row in enumerate(math_data, start=1):
>             prompt = render_prompt(row["problem"])
>             prompt += "\n\nExplain step by step."  # NEW
>             gen_text = generate_text_stream_concat(
>                 model, tokenizer, prompt, device,
> ````

### Evidence r106

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b02 · lines 859–865 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
>                 max_new_tokens=max_new_tokens,
>                 verbose=verbose,
>             )
>  
>      # ...
> ````

### Evidence r107

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b03 · lines 869–871 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> The improvements are shown in row 3 of table 4.1.
> ````

### Evidence r108

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b04 · lines 875–878 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> Exercise 4.2: Using temperature scaling and top-p filtering on MATH-500
> Here, we replace the generate_text_stream_concat function with generate_text_
> ````

### Evidence r109

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b05 · lines 882–886 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> stream_concat_flex and pass in generate_text_top_p_stream_cache as its generation 
> function. The updated MATH-500 evaluation function from chapter 3 follows, and the 
> changes are marked with comments labeled # NEW:
> ````

### Evidence r110

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b06 · lines 890–917 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> def evaluate_math500_stream(
>     model,
>     tokenizer,
>     device,
>     math_data,
>     out_path=None,
>     max_new_tokens=512,
>     verbose=False,
>     temperature=1.0,  # NEW
>     top_p=1.0,        # NEW
> ):
>  
>     # ...
>  
>     with open(out_path, "w", encoding="utf-8") as f:
>         for i, row in enumerate(math_data, start=1):
>             prompt = render_prompt(row["problem"])
>             gen_text = generate_text_stream_concat_flex( # NEW
>                 model, tokenizer, prompt, device,
>                 max_new_tokens=max_new_tokens,
>                 verbose=verbose,
>                 generate_func=generate_text_top_p_stream_cache,  # NEW
>                 temperature=temperature,                         # NEW
>                 top_p=top_p                                      # NEW
>             )
>     # ...
> ````

### Evidence r111

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b07 · lines 921–924 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> The difference between this modified function and the baseline from chapter 3 can be 
> seen in rows 1 and 4 of table 4.1.
> ````

### Evidence r112

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b08 · lines 928–932 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> Exercise 4.3: Using self-consistency sampling on MATH-500
> Starting from the evaluate_math500_stream function in listing 3.15, the first modifica­
> tion is to replace the line gen_text = generate_text_stream_concat(...) with a call to 
> ````

### Evidence r113

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b09 · lines 936–938 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> results = self_consistency_vote(...) from section 4.6. 
> ````

### Evidence r114

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 346 · printed page 321 · b10 · lines 942–946 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=346|PDF page 346]]

> ````text
> The second modification adds a simple tiebreaking rule that selects the first occur­
> rence of the most frequent answer. For instance, if the sampled results are 1, 3, 5, 3, 5, 
> the function would return 3 because it is the first member of the most frequent group.
> ````

### Evidence r116

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 347 · printed page 322 · b02 · lines 957–960 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=347|PDF page 347]]

> ````text
> Since the most frequent answers are stored in results["majority_winners"], 
> one straightforward way to break ties is to take the first element of this list, that is, 
> ````

### Evidence r117

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 347 · printed page 322 · b03 · lines 964–966 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=347|PDF page 347]]

> ````text
> results["majority_winners"][0].
> ````

### Evidence r118

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 347 · printed page 322 · b04 · lines 970–972 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=347|PDF page 347]]

> ````text
> Those changes are illustrated in the following code excerpts:
> ````

### Evidence r119

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 347 · printed page 322 · b05 · lines 976–1027 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=347|PDF page 347]]

> ````text
> def evaluate_math500_stream(
>     model,
>     tokenizer,
>     device,
>     math_data,
>     out_path=None,
>     max_new_tokens=2048,
>     verbose=False,
>     prompt_suffix="",    # NEW
>     temperature=1.0,     # NEW
>     top_p=1.0,           # NEW
>     seed=None,           # NEW
>     num_samples=10,      # NEW
> ):
>  
>     if out_path is None:
>         dev_name = str(device).replace(":", "-")
>         out_path = Path(f"math500-{dev_name}.jsonl")
>  
>     num_examples = len(math_data)
>     num_correct = 0
>     start_time = time.time()
>  
>     with open(out_path, "w", encoding="utf-8") as f:
>         for i, row in enumerate(math_data, start=1):
>             prompt = render_prompt(row["problem"])
>  
>             ##############################################################
>             # NEW
>             prompt += prompt_suffix
>             results = self_consistency_vote(
>                 model=model,
>                 tokenizer=tokenizer,
>                 prompt=prompt,
>                 device=device,
>                 num_samples=num_samples,
>                 temperature=temperature,
>                 top_p=top_p,
>                 max_new_tokens=max_new_tokens,
>                 show_progress=False,
>                 show_long_answer=False,
>                 seed=seed,
>             )
>  
>             # resolve ties
>             if results["final_answer"] is None:
>                 extracted = results["majority_winners"][0]
>             else:
>                 extracted = results["final_answer"]
>  
> ````

### Evidence r121

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 348 · printed page 323 · b02 · lines 1039–1058 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=348|PDF page 348]]

> ````text
>             # extracted = extract_final_candidate(
>             #     gen_text
>             # )
>  
>             # Optionally, get long answer
>             if extracted is not None:
>                 for idx, s in enumerate(results["short_answers"]):
>                     if s == extracted:
>                         long_answer = results["full_answers"][idx]
>                         break
>             gen_text = long_answer
>             ##############################################################
>  
>             is_correct = grade_answer(
>                 extracted, row["answer"]
>             )
>             num_correct += int(is_correct)
>     # ...
> ````

### Evidence r122

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 348 · printed page 323 · b03 · lines 1062–1065 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=348|PDF page 348]]

> ````text
> The performance improvements from self-consistency sampling are summarized and 
> discussed in table 4.1 (rows 5–7 and 9–12).
> ````

### Evidence r123

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 348 · printed page 323 · b04 · lines 1069–1071 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=348|PDF page 348]]

> ````text
> Exercise 4.4: Early stopping in self-consistency sampling
> ````

### Evidence r124

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 348 · printed page 323 · b05 · lines 1075–1079 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=348|PDF page 348]]

> ````text
> The early stopping check can be implemented by adding a few lines of code to see 
> whether the given answer has already been counted multiple times, or, more specifi­
> cally, whether the given answer count is greater than num_samples / 2:
> ````

### Evidence r125

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 348 · printed page 323 · b06 · lines 1083–1088 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=348|PDF page 348]]

> ````text
> if early_stop and counts[short] > num_samples / 2:
>     majority_winners = [short]
>     final_answer = short
>     break
> ````

### Evidence r126

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 348 · printed page 323 · b07 · lines 1092–1095 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=348|PDF page 348]]

> ````text
> The following excerpt from the modified self_consistency_vote function illustrates 
> where to insert this code:
> ````

### Evidence r127

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 348 · printed page 323 · b08 · lines 1099–1118 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=348|PDF page 348]]

> ````text
> def self_consistency_vote(
>     # ...
>     early_stop=True,   # NEW
> ):
>     # ...
>  
>         if show_progress:
>             print(f"[Sample {i+1}/{num_samples}] → {short!r}")
>  
>         #########################################################
>         # NEW
>         # Early stop if one answer already meets >= 50% majority
>         if early_stop and counts[short] > num_samples / 2:
>             majority_winners = [short]
>             final_answer = short
>             break
>         #########################################################
>  
> ````

### Evidence r129

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 349 · printed page 324 · b02 · lines 1129–1145 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=349|PDF page 349]]

> ````text
>     if final_answer is None:
>         mc = counts.most_common()
>         if mc:
>             top_freq = mc[0][1]
>             majority_winners = [s for s, f in mc if f == top_freq]
>             final_answer = mc[0][0] if len(majority_winners) == 1 else None
>  
>     return {
>         "full_answers": full_answers,
>         "short_answers": short_answers,
>         "counts": dict(counts),
>         "groups": groups,
>         "majority_winners": majority_winners,
>         "final_answer": final_answer,
>     }
> ````

### Evidence r130

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 349 · printed page 324 · b03 · lines 1149–1152 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=349|PDF page 349]]

> ````text
> B.4	
> Chapter 5
> ````

### Evidence r131

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 349 · printed page 324 · b04 · lines 1156–1158 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=349|PDF page 349]]

> ````text
> Exercise 5.1: Using the heuristic scorer as a tiebreaker in self-consistency
> ````

### Evidence r132

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 349 · printed page 324 · b05 · lines 1162–1167 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=349|PDF page 349]]

> ````text
> There are many ways to implement this. Perhaps the easiest approach is to handle it 
> outside the self-consistency function and work directly with the returned dictionary, sim­
> ilar to what we did in exercise 4.4, where we implemented the tiebreaking logic directly 
> inside the evaluate_math500_stream function. The relevant lines are shown here:
> ````

### Evidence r133

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 349 · printed page 324 · b06 · lines 1171–1201 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=349|PDF page 349]]

> ````text
> # ...
> from reasoning_from_scratch.ch05 import heuristic_score
>  
> def evaluate_math500_stream(
>     #...
>     # ...
>             results = self_consistency_vote(...)
>             # Majority vote winner available
>             if results["final_answer"] is not None:
>                 extracted = results["final_answer"]
>  
>             ### NEW: Break tie with heuristic_score
>             else:
>                 best = None
>                 best_score = float("-inf")
>                 for cand in results["majority_winners"]:
>                     scores = [
>                         heuristic_score(results["full_answers"][idx],   
>                                         prompt=prompt)
>                         for idx in results["groups"][cand]
>                     ]
>                     score = max(scores)
>                     if score > best_score:
>                         best_score = score
>                         best = cand
>                 extracted = best
>             # ...
>     # ...
>     return num_correct, num_examples, acc
> ````

### Evidence r135

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b02 · lines 1213–1216 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> The results are shown in table B.3. The accuracy values and runtimes were computed 
> on all 500 samples in the MATH-500 test set using a "cuda" GPU (DGX Spark).
> ````

### Evidence r136

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b03 · lines 1220–1222 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> Table B.3  MATH-500 self-consistency score with different tiebreaking
> ````

### Evidence r137

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b04 · lines 1226–1231 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> Method
> Model
> Accuracy
> Time
> ````

### Evidence r138

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b05 · lines 1235–1241 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> 1
> Baseline with chain-of-thought prompting
> Base
> 33.4%
> 129.2 min
> ````

### Evidence r139

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b06 · lines 1245–1251 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> 2
> Self-consistency (n=3)
> Base
> 43.2%
> 328.2 min
> ````

### Evidence r140

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b07 · lines 1255–1261 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> 3
> Self-consistency (n=3) + heuristic
> Base
> 43.4%
> 326.5 min
> ````

### Evidence r141

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b08 · lines 1265–1271 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> 4
> Self-consistency (n=3) + avg. logprob
> Base
> 44.8%
> 327.7 min
> ````

### Evidence r142

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b09 · lines 1275–1281 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> Row 1 in table B.3 is the baseline from chapter 4 without self-consistency. Row 2 doesn’t 
> use a scorer for tiebreaking, so if there is a tie among the answers, it chooses the one 
> that appears first. Using a heuristic scorer (row 3) as a tiebreaker results in a slight 
> improvement. The best, though still minimal, improvement is achieved with the log­
> prob scorer as a tiebreaker (row 4).
> ````

### Evidence r143

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b10 · lines 1285–1287 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> Exercise 5.2: Using the heuristic scorer in a best-of-N setup
> ````

### Evidence r144

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b11 · lines 1291–1297 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> Best-of-N is similar to self-consistency in that we generate multiple answers. But instead 
> of selecting the final answer by majority vote, we score all generated answers using a 
> scoring function, such as heuristic_score, and return the highest-scoring one. There 
> are several ways to implement this behavior, but the simplest approach is to use the 
> existing self-consistency function from chapter 4 as a template and swap in heuristic_
> ````

### Evidence r145

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b12 · lines 1301–1303 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> score, as follows:
> ````

### Evidence r146

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · b13 · lines 1307–1331 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> ````text
> # ...
> from reasoning_from_scratch.ch05 import (
>     heuristic_score
> )
>  
> def self_consistency_vote( #...):
>     full_answers, short_answers = [], []
>     counts = Counter()
>     groups = {}
>     majority_winners, final_answer = [], None
>     best_score, best_idx = float("-inf"), None
>  
>     for i in range(num_samples):
>         if seed is not None:
>             torch.manual_seed(seed + i + 1)
>  
>         answer = generate_text_stream_concat_flex(
>             model=model,
>             tokenizer=tokenizer,
>             prompt=prompt,
>             device=device,
>             max_new_tokens=max_new_tokens,
>             verbose=show_long_answer,
> ````

### Evidence r147

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 350 · printed page 325 · visual evidence · lines 1335–1335 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|PDF page 350]]

> Page inventory records 0 embedded image placements and 36 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|View original page]]

### Evidence r149

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b02 · lines 1346–1367 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
>             generate_func=generate_text_top_p_stream_cache,
>             temperature=temperature,
>             top_p=top_p,
>         )
>  
>         short = extract_final_candidate(answer, fallback="number_then_full")
>         full_answers.append(answer)
>         short_answers.append(short)
>         counts[short] += 1
>  
>         if short in groups:
>             groups[short].append(i)
>         else:
>             groups[short] = [i]
>  
>         score = heuristic_score(answer, prompt=prompt)
>  
>         if score > best_score:
>             best_score, best_idx = score, i
>         # ...
> ````

### Evidence r150

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b03 · lines 1371–1374 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> Table B.4 compares the baseline with two best-of-N variants, one using the heuristic 
> scorer and one using average log probability to select among three sampled answers. 
> ````

### Evidence r151

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b04 · lines 1378–1380 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> Table B.4  MATH-500 best-of-N scores with heuristic and average logprob scores
> ````

### Evidence r152

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b05 · lines 1384–1389 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> Method
> Model
> Accuracy
> Time
> ````

### Evidence r153

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b06 · lines 1393–1399 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> 1
> Baseline with chain-of-thought prompting
> Base
> 33.4%
> 129.2 min
> ````

### Evidence r154

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b07 · lines 1403–1409 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> 2
> Best-of-N (n=3) + heuristic
> Base
> 40.6%
> 327.7 min
> ````

### Evidence r155

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b08 · lines 1413–1419 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> 3
> Best-of-N (n=3) + avg. logprob
> Base
> 43.2%
> 330.2 min
> ````

### Evidence r156

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b09 · lines 1423–1426 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> The accuracy values and runtimes shown in the table were computed on all 500 sam­
> ples in the MATH-500 test set using a "cuda" GPU (DGX Spark).
> ````

### Evidence r157

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b10 · lines 1430–1432 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> Exercise 5.3: Using the logprob scorer as a tiebreaker in self-consistency
> ````

### Evidence r158

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b11 · lines 1436–1438 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> The solution is similar to exercise 5.1, except that we swap heuristic_score with avg_
> ````

### Evidence r159

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b12 · lines 1442–1444 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> logprob_answer, as follows:
> ````

### Evidence r160

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · b13 · lines 1448–1461 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> ````text
> # ...
> # from reasoning_from_scratch.ch05 import heuristic_score
> from reasoning_from_scratch.ch05 import avg_logprob_answer
>  
> def evaluate_math500_stream(# ...)
>     # ...
>  
>     # score = heuristic_score(
>     #    candidate_full, prompt=prompt
>     # )
>     score = avg_logprob_answer(
>         model=model,
> ````

### Evidence r161

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 351 · printed page 326 · visual evidence · lines 1465–1465 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|PDF page 351]]

> Page inventory records 0 embedded image placements and 27 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|View original page]]

### Evidence r163

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b02 · lines 1477–1484 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
>         tokenizer=tokenizer,
>         prompt=prompt,
>         answer=candidate_full,
>         device=device,
>     )
>    # ...
> ````

### Evidence r164

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b03 · lines 1488–1490 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> The results were included in table B.3 (exercise 5.1), in row 4.
> ````

### Evidence r165

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b04 · lines 1494–1496 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> Exercise 5.4: Using the logprob scorer in a best-of-N setup
> ````

### Evidence r166

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b05 · lines 1500–1503 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> To implement best-of-N with a logprob scorer, we can use the code from exercise 5.2 
> and swap the heuristic_score with avg_logprob_answer, as follows:
> ````

### Evidence r167

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b06 · lines 1507–1522 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> from reasoning_from_scratch.ch05 import (
>     avg_logprob_answer
> )
> # ...
>             score = avg_logprob_answer(
>                 model=model,
>                 tokenizer=tokenizer,
>                 prompt=prompt,
>                 answer=answer,
>                 device=device
>             )
>         if score > best_score:
>             best_score, best_idx = score, i
> # ...
> ````

### Evidence r168

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b07 · lines 1526–1528 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> The resulting MATH-500 score is shown in table B.4 (exercise 5.2).
> ````

### Evidence r169

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b08 · lines 1532–1534 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> Exercise 5.5: Using the heuristic score for self-refinement
> ````

### Evidence r170

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b09 · lines 1538–1541 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> Using the heuristic_score is even simpler than using the logprob score; all we need to 
> do is change the following code:
> ````

### Evidence r171

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 352 · printed page 327 · b10 · lines 1545–1565 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=352|PDF page 352]]

> ````text
> from functools import partial
>  
> avg_logprob_score = partial(
>     avg_logprob_answer,
>     model=model,
>     tokenizer=tokenizer,
>     device=device
> )
> torch.manual_seed(0)
>  
> results_logprob = self_refinement_loop(
>     model=model,
>     tokenizer=tokenizer,
>     raw_prompt=raw_prompt,
>     device=device,
>     iterations=2,
>     max_response_tokens=2048,
>     max_critique_tokens=256,
>     score_fn=avg_logprob_score,
> ````

### Evidence r173

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b02 · lines 1576–1581 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
>     verbose=True,
>     temperature=0.7,
>     top_p=0.9,
> )
> ````

### Evidence r174

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b03 · lines 1585–1587 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> The updated code is
> ````

### Evidence r175

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b04 · lines 1591–1606 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> torch.manual_seed(0)
> results_logprob = self_refinement_loop(
>     model=model,
>     tokenizer=tokenizer,
>     raw_prompt=raw_prompt,
>     device=device,
>     iterations=2,
>     max_response_tokens=2048,
>     max_critique_tokens=256,
>     score_fn=heuristic_score,  # NEW
>     verbose=True,
>     temperature=0.7,
>     top_p=0.9,
> )
> ````

### Evidence r176

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b05 · lines 1610–1613 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> The improvements over the baseline in chapter 3 and the self-consistency results from 
> chapter 4 are shown in table 5.1 (rows 4, 5, and 10).
> ````

### Evidence r177

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b06 · lines 1617–1620 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> B.5	
> Chapter 6
> ````

### Evidence r178

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b07 · lines 1624–1626 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> Exercise 6.1: Adding format-aware reward shaping
> ````

### Evidence r179

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b08 · lines 1630–1632 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> We can assign a partial reward (score 0.5) if no "\boxed{}" answer is found, using the 
> ````

### Evidence r180

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b09 · lines 1636–1638 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> fallback="number_then_full" fallback we coded in chapter 3, as follows:
> ````

### Evidence r181

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 353 · printed page 328 · b10 · lines 1642–1666 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=353|PDF page 353]]

> ````text
> from reasoning_from_scratch.ch03 import (
>     extract_final_candidate, grade_answer
> )
>  
> def reward_rlvr(answer_text, ground_truth):
>     
>     # 1) Try to extract a boxed answer
>     boxed = extract_final_candidate(
>         answer_text, fallback=None
>     )
>     if boxed:
>         correct = grade_answer(boxed, ground_truth)
>         return 1.0 if correct else 0.0
>  
>     # 2) If no boxed answer is found, look for number
>     unboxed = extract_final_candidate(
>         answer_text, fallback="number_then_full"
>     )
>     if unboxed:
>         correct = grade_answer(unboxed, ground_truth)
>         return 0.5 if correct else 0.0
>  
>     return 0.0
> ````

### Evidence r183

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b02 · lines 1678–1682 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> When plugged into the chapter 6 code and trained under the same settings, the 
> partial-­reward variant achieves lower accuracy (37.8%) than the standard GRPO setup 
> (47.4%), despite using a similar number of tokens on average, as shown in table B.5.
> ````

### Evidence r184

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b03 · lines 1686–1688 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> Table B.5  MATH-500 accuracies for strict and partial rewards
> ````

### Evidence r185

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b04 · lines 1692–1697 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> Method
> Step
> Max 
> tokens
> ````

### Evidence r186

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b05 · lines 1701–1706 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> Num 
> rollouts
> Accuracy
> Average 
> ````

### Evidence r187

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b06 · lines 1710–1712 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> tokens
> ````

### Evidence r188

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b07 · lines 1716–1724 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> 1
> GRPO (chapter 6)
> 50
> 512
> 8
> 47.4%
> 586.11
> ````

### Evidence r189

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b08 · lines 1728–1736 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> 2
> GRPO partial rewards (exercise 6.1)
> 50
> 512
> 8
> 37.8%
> 550.33
> ````

### Evidence r190

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b09 · lines 1740–1742 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> Exercise 6.2: Zero-advantage cases
> ````

### Evidence r191

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b10 · lines 1746–1750 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> If the rewards are all equal (for instance, they are all 0 or all 1), the advantages will all 
> be 0 because subtracting the mean removes the shared reward value and leaves only 
> zeros, as you can see here:
> ````

### Evidence r192

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b11 · lines 1754–1761 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> import torch
>  
> rollout_rewards = [0., 0., 0., 0.]
> rewards = torch.tensor(rollout_rewards)
> advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-4)
> print(advantages)
> ````

### Evidence r193

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b12 · lines 1765–1767 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> This returns tensor([0., 0., 0., 0.]).
> ````

### Evidence r194

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b13 · lines 1771–1774 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> Similarly, if we change the rollout rewards to rollout_rewards = [0., 0., 0., 0.], 
> we get the same all-zero tensor, tensor([0., 0., 0., 0.]).
> ````

### Evidence r195

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b14 · lines 1778–1782 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> In short, if all rewards in a group are identical, for example, all rewards are 0 or all 
> rewards are 1, then 𝑟𝑖 - 𝜇𝑖 = 0 for all i rollouts. As a result, the policy gradient is zero, and 
> the model parameters are not updated for that prompt.
> ````

### Evidence r196

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b15 · lines 1786–1792 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> This behavior is intentional. If all rollouts are equally bad or equally good, there is no 
> relative signal to tell the model which behavior to reinforce or suppress. Intuitively, if 
> the model answers all the questions correctly, there is no need to update it. Conversely, 
> if the model answers all the questions incorrectly, we don’t want to update the model to 
> reinforce that behavior.
> ````

### Evidence r197

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b16 · lines 1796–1799 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> B.6	
> Chapter 7
> ````

### Evidence r198

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b17 · lines 1803–1805 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> Exercise 7.1: Testing the <think> format reward
> ````

### Evidence r199

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b18 · lines 1809–1812 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> The following code checks that the format reward is zero if the <think> tokens are used 
> incorrectly:
> ````

### Evidence r200

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · b19 · lines 1816–1823 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> ````text
> from pathlib import Path
> import torch
> from reasoning_from_scratch.qwen3 import Qwen3Tokenizer
> from reasoning_from_scratch.qwen3 import download_qwen3_small
> from reasoning_from_scratch.ch07 import reward_format
>  
> ````

### Evidence r201

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 354 · printed page 329 · visual evidence · lines 1827–1827 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|PDF page 354]]

> Page inventory records 0 embedded image placements and 40 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|View original page]]

### Evidence r203

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 355 · printed page 330 · b02 · lines 1838–1877 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=355|PDF page 355]]

> ````text
> download_qwen3_small(
>     kind="reasoning", tokenizer_only=True, out_dir="qwen3"
> )
> tokenizer_path = Path("qwen3") / "tokenizer-reasoning.json"
> tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
>  
> prompt = "Calculate ..."
>  
> def check_case(name, rollout):
>     token_ids = tokenizer.encode(prompt + rollout)
>     prompt_len = len(tokenizer.encode(prompt))
>     reward = reward_format(
>         token_ids=torch.tensor(token_ids),
>         prompt_len=prompt_len,
>     )
>     print(f"{name}: {reward}")
>  
> # 1) Correct case
> check_case(
>     "Correct order",
>     "Let's ... <think> ... </think> ..."
> )
> # 2) Typo in tag
> check_case(
>     "Typo in <think>",
>     "Let's ... <thnik> ... </think> ..."
> )
> # 3) Reversed order
> check_case(
>     "Reversed order",
>     "Let's ... </think> ... <think> ..."
> )
>  
> # 4) Missing one tag
> check_case(
>     "Missing </think>",
>     "Let's ... <think> ..."
> )
> ````

### Evidence r204

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 355 · printed page 330 · b03 · lines 1881–1883 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=355|PDF page 355]]

> ````text
> The output is as follows, indicating that the function requires correct <think>...
> ````

### Evidence r205

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 355 · printed page 330 · b04 · lines 1887–1889 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=355|PDF page 355]]

> ````text
> </think> tag usage to award a reward of 1.0:
> ````

### Evidence r206

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 355 · printed page 330 · b05 · lines 1893–1898 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=355|PDF page 355]]

> ````text
> Correct order: 1.0
> Typo in <think>: 0.0
> Reversed order: 0.0
> Missing </think>: 0.0
> ````

### Evidence r207

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 355 · printed page 330 · b06 · lines 1902–1904 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=355|PDF page 355]]

> ````text
> Exercise 7.2: Making the format reward conditional
> ````

### Evidence r208

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 355 · printed page 330 · b07 · lines 1908–1911 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=355|PDF page 355]]

> ````text
> The implementation of the conditional reward is very simple; in the chapter, we dis­
> cussed implementing the overall reward as follows:
> ````

### Evidence r209

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 355 · printed page 330 · b08 · lines 1915–1917 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=355|PDF page 355]]

> ````text
> reward = rlvr_reward + format_reward_weight * format_reward
> ````

### Evidence r211

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b02 · lines 1929–1931 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> This is one way to disable the reward when the correctness reward (rlvr_reward) is 0.0:
> ````

### Evidence r212

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b03 · lines 1935–1939 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> if conditional_reward:
>     format_reward *= rlvr_reward
> reward = rlvr_reward + format_reward_weight * format_reward
> ````

### Evidence r213

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b04 · lines 1943–1946 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> To use this in practice, you can run the 7_6_plus_format_reward.py script, which we 
> used in section 7.6, with the --conditional_reward flag enabled.
> ````

### Evidence r214

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b05 · lines 1950–1953 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> You can download the log file of this run (using settings similar to those in section 
> 7.6) and plot it as follows:
> ````

### Evidence r215

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b06 · lines 1957–1967 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> from reasoning_from_scratch.ch07 import download_from_github
> from reasoning_from_scratch.ch07 import plot_grpo_metrics
> download_from_github(
>     "ch07/02_logs/7_6_plus_format_reward_conditional_metrics.csv"
> )
> plot_grpo_metrics(
>     "7_6_plus_format_reward_conditional_metrics.csv",
>     columns=["loss", "reward_avg", "avg_response_len", "eval_acc"],
> )
> ````

### Evidence r216

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b07 · lines 1971–1974 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> Average reward
> drops but recovers
> ````

### Evidence r217

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b08 · lines 1978–1981 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> Accuracy drops
> but recovers
> ````

### Evidence r218

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b09 · lines 1985–1988 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> The average response length
> is steadily decreasing.
> ````

### Evidence r219

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b10 · lines 1992–1994 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> Figure B.1  Basic metrics from a GRPO training run with a conditional format reward
> ````

### Evidence r220

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · b11 · lines 1998–2001 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> ````text
> The plots in figure B.1 show that the evaluation accuracy and reward average take a big 
> hit but seem to recover. Overall, despite the performance crash, this looks more stable 
> ````

### Evidence r221

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 356 · printed page 331 · visual evidence · lines 2005–2005 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|PDF page 356]]

> Page inventory records 0 embedded image placements and 238 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|View original page]]

### Evidence r223

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b02 · lines 2016–2019 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> than before, and the trend indicates that performance would improve further with 
> longer training. 
> ````

### Evidence r224

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b03 · lines 2023–2027 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> The previous plot focused on the main training metrics. To inspect the effect of the 
> conditional format reward more directly, we can plot additional metrics from the same 
> run:
> ````

### Evidence r225

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b04 · lines 2031–2036 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> plot_grpo_metrics(
>     "7_6_plus_format_reward_conditional_metrics.csv",
>     columns=["reward_avg", "format_reward_avg", "adv_std", "entropy_avg"],
> )
> ````

### Evidence r226

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b05 · lines 2040–2043 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> The average format reward curve
> mimicks average reward curve.
> ````

### Evidence r227

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b06 · lines 2047–2050 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> The average entropy (randomness)
> increases after the first 200 steps.
> ````

### Evidence r228

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b07 · lines 2054–2056 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> Figure B.2  Additional metrics from a GRPO training run with a conditional format reward
> ````

### Evidence r229

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b08 · lines 2060–2065 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> In figure B.2, we see the average format reward mimicking the average reward graph 
> almost perfectly, which is a good sanity check that the conditional logic is working. The 
> average format reward also shows how much of the total reward is coming from the 
> format term on the subset of correct answers.
> ````

### Evidence r230

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b09 · lines 2069–2073 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> As we can see, though, since the average format reward graph echoes the average 
> reward one, it’s mainly a bonus. It looks like it’s always awarded if the model is cor­
> rect; this makes sense because the trained reasoning model already knows how to use 
> ````

### Evidence r231

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · b10 · lines 2077–2079 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> ````text
> <think>...</think> tags correctly, and we can see that it doesn’t unlearn this ability.
> ````

### Evidence r232

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 357 · printed page 332 · visual evidence · lines 2083–2083 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|PDF page 357]]

> Page inventory records 0 embedded image placements and 262 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|View original page]]

### Evidence r234

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b02 · lines 2095–2098 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> The entropy increase is still a bit troubling, though, and could hint at training insta­
> bilities that could be addressed by other means (like tighter clipping with smaller 
> ````

### Evidence r235

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b03 · lines 2102–2104 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> clip_eps).
> ````

### Evidence r236

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b04 · lines 2108–2111 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> B.7	
> Chapter 8
> ````

### Evidence r237

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b05 · lines 2115–2117 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> Exercise 8.1: Training and validation set lengths
> ````

### Evidence r238

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b06 · lines 2121–2124 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> To calculate the training and validation answer length statistics, you can add the fol­
> lowing commands at the end of listing 8.7 in section 8.4.3, following the partitioning:
> ````

### Evidence r239

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b07 · lines 2128–2134 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> compute_length(train_examples)
> # Prints
> # Average: 1180 tokens
> # Shortest: 236 tokens (index 5730)
> # Longest: 2048 tokens (index 1319)
> ````

### Evidence r240

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b08 · lines 2138–2141 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> As you can see, the average token length (1180 versus 1106) is fairly similar, and the 
> datasets should be relatively balanced.
> ````

### Evidence r241

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b09 · lines 2145–2147 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> As a bonus, we can plot histograms to visualize the distributions:
> ````

### Evidence r242

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b10 · lines 2151–2168 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> import matplotlib.pyplot as plt
>  
> train_lengths = [len(ex["token_ids"]) for ex in train_examples]
> val_lengths = [len(ex["token_ids"]) for ex in val_examples]
>  
> # Normalize counts because the validation split is much smaller
> bins = range(0, max(train_lengths + val_lengths) + 64, 64)
>  
> fig, ax = plt.subplots(figsize=(7, 4))
> ax.hist(train_lengths, bins=bins, density=True, alpha=0.6, label="Train")
> ax.hist(val_lengths, bins=bins, density=True, alpha=0.6, label="Validation")
> ax.set_xlabel("Token length")
> ax.set_ylabel("Density")
> ax.legend()
> plt.tight_layout()
> plt.show()
> ````

### Evidence r243

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b11 · lines 2172–2174 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> The resulting plot is shown in figure B.3.
> ````

### Evidence r244

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b12 · lines 2178–2181 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> There are far fewer validation samples, which is why the validation histogram seems a 
> bit jagged, but as you can see, it still provides good coverage of the distribution.
> ````

### Evidence r245

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b13 · lines 2185–2187 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> Exercise 8.2: Distilling without <think> tokens
> ````

### Evidence r246

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b14 · lines 2191–2194 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> We can replicate the runs without <think></think> tokens in the script execution 
> command:
> ````

### Evidence r247

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 358 · printed page 333 · b15 · lines 2198–2204 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=358|PDF page 358]]

> ````text
> uv run distill.py \
> --data_path deepseek-r1-math-train.json \
> --validation_size 25 \
> --epochs 3 \
> --lr 1e-5 \
> ````

### Evidence r249

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b02 · lines 2215–2218 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> --max_seq_len 2048 \
> --grad_clip 1.0
> ````

### Evidence r250

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b03 · lines 2222–2224 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> Figure B.3  Distribution of training and validation set lengths
> ````

### Evidence r251

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b04 · lines 2228–2230 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> For the evaluation, we can use the base instead of reasoning model:
> ````

### Evidence r252

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b05 · lines 2234–2241 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> uv run evaluate_math500.py \
> --dataset_size 500 \
> --which_model base \
> --max_new_tokens 4096 \
> --checkpoint_path \
> run_11/checkpoints/distill/qwen3-0.6B-distill-step05746-epoch1.pth
> ````

### Evidence r253

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b06 · lines 2245–2249 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> The results are shown in table B.6, where the new results (without <think> tokens) 
> are shown first, with the corresponding think-token results (from the chapter) in 
> parentheses.
> ````

### Evidence r254

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b07 · lines 2253–2255 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> Table B.6  MATH-500 task accuracy with and without <think> tokens
> ````

### Evidence r255

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b08 · lines 2259–2264 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> Method
> Epoch
> Final validation loss
> MATH-500 accuracy
> ````

### Evidence r256

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b09 · lines 2268–2274 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> 1
> Base Qwen3 0.6B (chapter 3)
> -
> -
> 15.2%
> ````

### Evidence r257

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b10 · lines 2278–2284 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> 2
> Reasoning Qwen3 0.6B (chapter 3)
> -
> -
> 48.2%
> ````

### Evidence r258

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b11 · lines 2288–2294 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> 3
> DeepSeek-R1
> 1
> 0.5436 (0.5404)
> 31.8% (30.6%)
> ````

### Evidence r259

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · b12 · lines 2298–2304 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> ````text
> 4
> DeepSeek-R1
> 2
> 0.5349 (0.5339)
> 31.8% (32.4%)
> ````

### Evidence r260

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 359 · printed page 334 · visual evidence · lines 2308–2308 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|PDF page 359]]

> Page inventory records 0 embedded image placements and 236 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|View original page]]

### Evidence r262

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · b02 · lines 2320–2322 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> ````text
> Table B.6  MATH-500 task accuracy with and without <think> tokens (continued)
> ````

### Evidence r263

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · b03 · lines 2326–2331 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> ````text
> Method
> Epoch
> Final validation loss
> MATH-500 accuracy
> ````

### Evidence r264

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · b04 · lines 2335–2341 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> ````text
> 5
> DeepSeek-R1
> 3
> 0.5343 (0.5306)
> 30.2% (33.6%)
> ````

### Evidence r265

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · b05 · lines 2345–2351 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> ````text
> 6
> Qwen3 235B-A22B
> 1
> 0.4043 (0.3130)
> 44.8% (45.0%)
> ````

### Evidence r266

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · b06 · lines 2355–2361 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> ````text
> 7
> Qwen3 235B-A22B
> 2
> 0.3963 (0.3087)
> 39.4% (43.8%)
> ````

### Evidence r267

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · b07 · lines 2365–2371 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> ````text
> 8
> Qwen3 235B-A22B
> 3
> 0.3948 (0.3078)
> 39.8% (44.2%)
> ````

### Evidence r268

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · b08 · lines 2375–2379 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> ````text
> Interestingly, the Qwen3 model has a lower validation loss when <think></think> 
> tokens are omitted, but this doesn’t translate into better modeling performance. The 
> omission of <think> makes the results slightly worse in almost all cases.
> ````

### Evidence r269

[[AI Engineer - Raw/Raschka — Reasoning Model — APPB Exercise solutions|Source note]] · PDF page 360 · printed page 335 · visual evidence · lines 2383–2383 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|PDF page 360]]

> Page inventory records 0 embedded image placements and 36 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|View original page]]

<!-- kg-data
{
  "id": "raschka-reasoningbook-appb",
  "raw": "Raschka — Reasoning Model — APPB Exercise solutions.md",
  "title": "Raschka · Exercise solutions (PDF 339–360)",
  "source_kind": "book",
  "published": "2026",
  "pdf": {
    "path": "AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf",
    "sha256": "907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75",
    "first": 339,
    "last": 360
  },
  "entities": {
    "raschka-reasoningbook-appb": [
      "Exercise solutions",
      "artifact",
      "The exercise solutions section in Raschka’s Build a Reasoning Model (From Scratch)."
    ],
    "raschka-evaluation-tiebreak-study": [
      "Self-consistency tiebreak and best-of-N comparison",
      "experiment",
      "Compares first-occurrence, heuristic, and mean logprob selection on MATH-500."
    ],
    "raschka-partial-reward-experiment": [
      "Strict versus partial reward experiment",
      "experiment",
      "Compare strict boxed-correctness reward with partial correctness without a box."
    ],
    "raschka-conditional-format-experiment": [
      "Conditional format reward experiment",
      "experiment",
      "Award a format bonus only for correct responses."
    ],
    "raschka-think-token-ablation": [
      "Distillation delimiter ablation",
      "experiment",
      "Compare teacher distillation with and without <think> delimiter tags."
    ],
    "raschka-benchmark-subset-study": [
      "MATH-500 subset and prompt sensitivity",
      "experiment",
      "Compare results across dataset sample sizes, different data and prompt templates."
    ]
  },
  "claims": [
    [
      "build-reasoning-model-book",
      "contains",
      "raschka-reasoningbook-appb",
      "description",
      [
        "r01"
      ],
      {
        "section": "appb"
      }
    ],
    [
      "raschka-generation-exercises",
      "has_value",
      {
        "value": "Unknown invented word is split into learned subwords (Ar,dw,ark,le,th,yr,x), while German words such as Haus and Garten are supported by learned vocabulary. Remove forced CPU line to benchmark on selected accelerator.",
        "datatype": "text"
      },
      "description",
      [
        "r02",
        "r03",
        "r04",
        "r05",
        "r06",
        "r07",
        "r08",
        "r09",
        "r10",
        "r12",
        "r13",
        "r14",
        "r15",
        "r16"
      ],
      {
        "solutions": "2.1–2.2"
      }
    ],
    [
      "raschka-math-grader-tests",
      "has_value",
      {
        "value": "Additional tests compare lists versus tuples, scientific notation, powers, and Unicode minus. The Unicode minus case fails until normalize_text replaces it with ASCII minus. A text-with-answer case needs extract_final_candidate before passing to grader; this correctly isolates the final numeric answer.",
        "datatype": "text"
      },
      "description",
      [
        "r17",
        "r18",
        "r19",
        "r20",
        "r21",
        "r22",
        "r23",
        "r24",
        "r25",
        "r26",
        "r27",
        "r28",
        "r30",
        "r31",
        "r32",
        "r33",
        "r34",
        "r35",
        "r36",
        "r37",
        "r38",
        "r39",
        "r40",
        "r41",
        "r42",
        "r43",
        "r44"
      ],
      {
        "solution": "3.1"
      }
    ],
    [
      "raschka-math-evaluation-exercises",
      "has_value",
      {
        "value": "For response length, count tokenizer.encode(gen_text) during evaluation or load existing JSONL and compute over generated_text using the correct tokenizer. Table B.1: base CPU 10=97.30 tokens, base CUDA 500=96.74, reasoning CPU 10=891.80, reasoning CUDA 500=1361.21.",
        "datatype": "text"
      },
      "description",
      [
        "r46",
        "r47",
        "r48",
        "r49",
        "r50",
        "r51",
        "r52",
        "r53",
        "r54",
        "r55",
        "r56",
        "r57",
        "r59",
        "r60",
        "r61",
        "r62",
        "r63",
        "r64",
        "r65",
        "r66",
        "r68",
        "r69",
        "r70",
        "r71",
        "r72",
        "r73",
        "r74"
      ],
      {
        "solution": "3.2",
        "table": "B.1"
      }
    ],
    [
      "raschka-benchmark-subset-study",
      "has_value",
      {
        "value": "Table B.2 CUDA on n=10,50,100,500: base [30,34,27,15.3]%, reasoning [90,58,56,48.2]%. A different 50-problem dataset gives base 36%, reasoning 80%. Changing the template to ‘Problem:’ with ‘Solve the problem’ yields full-set 31.2% base and 50% reasoning in the reported run, demonstrating subset and prompt sensitivity.",
        "datatype": "text"
      },
      "reported",
      [
        "r75",
        "r76",
        "r77",
        "r78",
        "r79",
        "r80",
        "r81",
        "r82",
        "r83",
        "r84",
        "r85",
        "r86",
        "r87",
        "r88",
        "r89",
        "r90",
        "r92",
        "r93",
        "r94",
        "r95",
        "r96",
        "r97",
        "r98",
        "r99",
        "r100"
      ],
      {
        "solutions": "3.3–3.4",
        "table": "B.2"
      }
    ],
    [
      "raschka-inference-exercises",
      "has_value",
      {
        "value": "Implement CoT through a prompt suffix; use a pluggable sampled generator with temperature and p, then replace generation with self_consistency_vote. Resolve ties with the first item in majority_winners and recover a matching full response. In early stopping, exit as soon as a count >num_samples/2, which guarantees the same unique winner no matter how unsampled answers turn out.",
        "datatype": "text"
      },
      "description",
      [
        "r101",
        "r102",
        "r103",
        "r104",
        "r106",
        "r107",
        "r108",
        "r109",
        "r110",
        "r111",
        "r112",
        "r113",
        "r114",
        "r116",
        "r117",
        "r118",
        "r119",
        "r121",
        "r122",
        "r123",
        "r124",
        "r125",
        "r126",
        "r127",
        "r129"
      ],
      {
        "solutions": "4.1–4.4"
      }
    ],
    [
      "raschka-evaluation-tiebreak-study",
      "has_value",
      {
        "value": "Break ties among modal answers by scoring matching full solutions or take first modal answer. Best-of-N instead keeps the maximum scorer over all candidates. Table B.3 accuracy %, min: baseline sampling+CoT 33.4/129.2; self-consistency n=3 first occurrence 43.2/328.2; heuristic 43.4/326.5; avg logprob 44.8/327.7. Table B.4 best-of-3 heuristic 40.6/327.7; avg logprob 43.2/330.2. Full MATH-500 DGX Spark CUDA.",
        "datatype": "text"
      },
      "reported",
      [
        "r130",
        "r131",
        "r132",
        "r133",
        "r135",
        "r136",
        "r137",
        "r138",
        "r139",
        "r140",
        "r141",
        "r142",
        "r143",
        "r144",
        "r145",
        "r146",
        "r147",
        "r149",
        "r150",
        "r151",
        "r152",
        "r153",
        "r154",
        "r155",
        "r156",
        "r157",
        "r158",
        "r159",
        "r160",
        "r161",
        "r163",
        "r164",
        "r165",
        "r166",
        "r167",
        "r168"
      ],
      {
        "tables": "B.3–B.4",
        "solutions": "5.1–5.4"
      }
    ],
    [
      "raschka-scoring-refinement-exercises",
      "has_value",
      {
        "value": "Replace functools.partial bound logprob scorer with heuristic_score when calling self_refinement_loop; results correspond to rows 4,5,10 of Table 5.1.",
        "datatype": "text"
      },
      "description",
      [
        "r169",
        "r170",
        "r171",
        "r173",
        "r174",
        "r175",
        "r176"
      ],
      {
        "solution": "5.5"
      }
    ],
    [
      "raschka-partial-reward-experiment",
      "has_value",
      {
        "value": "Award 1 for correct boxed answers, .5 for correct numeric fallback without a box, and zero for an incorrect or unextractable answer. At the same GRPO configuration, partial rewards yield 37.8% versus strict 47.4%, despite comparable evaluation lengths.",
        "datatype": "text"
      },
      "reported",
      [
        "r177",
        "r178",
        "r179",
        "r180",
        "r181",
        "r183",
        "r184",
        "r185",
        "r186",
        "r187",
        "r188",
        "r189",
        "r201"
      ],
      {
        "solution": "6.1",
        "table": "B.5"
      }
    ],
    [
      "grpo-standardized-advantage",
      "has_value",
      {
        "value": "Equal reward groups give zero centered signal for every rollout, including both all-zero and all-one groups. The exercise explains why prompts whose outcomes have no relative difference are uninformative to the simplified policy loss.",
        "datatype": "text"
      },
      "description",
      [
        "r190",
        "r191",
        "r192",
        "r193",
        "r194",
        "r195",
        "r196"
      ],
      {
        "solution": "6.2"
      }
    ],
    [
      "raschka-advanced-grpo-exercises",
      "has_value",
      {
        "value": "The test cases confirm correct think-tag order→1; typo, reversed order and missing end tag→0. Use reasoning tokenizer with known IDs, encode prompt plus rollout, slice generated suffix, and test reward_format.",
        "datatype": "text"
      },
      "description",
      [
        "r197",
        "r198",
        "r199",
        "r200",
        "r203",
        "r204",
        "r205",
        "r206"
      ],
      {
        "solution": "7.1"
      }
    ],
    [
      "raschka-conditional-format-experiment",
      "uses",
      "grpo-format-reward",
      "description",
      [
        "r212",
        "r213"
      ],
      {}
    ],
    [
      "raschka-conditional-format-experiment",
      "has_value",
      {
        "value": "Multiply format reward by binary correctness reward when conditional_reward is enabled. The supplied log using --conditional_reward exhibits an accuracy/reward crash followed by recovery. Mean format reward closely matches average correctness, so the learned delimiter behavior remains intact when answering correctly. Entropy increase still suggests potential instability.",
        "datatype": "text"
      },
      "observation",
      [
        "r207",
        "r208",
        "r209",
        "r211",
        "r212",
        "r213",
        "r214",
        "r215",
        "r216",
        "r217",
        "r218",
        "r219",
        "r220",
        "r221",
        "r223",
        "r224",
        "r225",
        "r226",
        "r227",
        "r228",
        "r229",
        "r230",
        "r231",
        "r232",
        "r234",
        "r235"
      ],
      {
        "solution": "7.2",
        "figures": "B.1–B.2"
      }
    ],
    [
      "raschka-distillation-exercises",
      "has_value",
      {
        "value": "Compare filtered partition lengths: train mean 1180 tokens vs held-out validation 1106. Plot normalized length histograms with common bins (64-token increment), so the much smaller validation partition can be compared.",
        "datatype": "text"
      },
      "description",
      [
        "r236",
        "r237",
        "r238",
        "r239",
        "r240",
        "r241",
        "r242",
        "r243",
        "r244",
        "r250",
        "r260"
      ],
      {
        "solution": "8.1",
        "figure": "B.3"
      }
    ],
    [
      "raschka-think-token-ablation",
      "compares",
      "llm-think-tokens",
      "description",
      [
        "r253",
        "r268"
      ],
      {}
    ],
    [
      "raschka-think-token-ablation",
      "has_value",
      {
        "value": "Train with omitted --use_think_tokens and evaluate with base tokenizer, max generation 4096. Printed Table B.6 without-tag and with-tag accuracy pairs: DeepSeek-R1 epochs 1–3 (31.8,30.6), (31.8,32.4), (30.2,33.6); Qwen3 epochs 1–3 (44.8,45), (39.4,43.8), (39.8,44.2). Note the loss columns in B.6 appear inconsistent with the stated ordering and Table 8.1; the original numbers are retained exactly in the source evidence. Tags mostly improved correctness in these runs.",
        "datatype": "text"
      },
      "reported",
      [
        "r245",
        "r246",
        "r247",
        "r249",
        "r251",
        "r252",
        "r253",
        "r254",
        "r255",
        "r256",
        "r257",
        "r258",
        "r259",
        "r262",
        "r263",
        "r264",
        "r265",
        "r266",
        "r267",
        "r268",
        "r269"
      ],
      {
        "solution": "8.2",
        "table": "B.6"
      }
    ]
  ],
  "dispositions": {
    "r11": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r29": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r45": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r58": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r67": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r91": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r105": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r115": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r120": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r128": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r134": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r148": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r162": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r172": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r182": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r202": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r210": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r222": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r233": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r248": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r261": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "s01": [
      "navigation",
      "Book index and original PDF link."
    ],
    "s02": [
      "navigation",
      "Book index and original PDF link."
    ]
  },
  "raw_sha256": "559a5792e802d1a0df4fa529148b8bcc4760a38d7fd0e28bf41d92e5a0bf384a",
  "summary_sha256": "2166d0cd22306de379775e7b249612af0c9d52e582e92beb2bc907b1fe2a01cc"
}
-->
