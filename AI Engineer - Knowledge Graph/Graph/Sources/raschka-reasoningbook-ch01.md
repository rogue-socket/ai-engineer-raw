---
type: kg-source
kg_id: raschka-reasoningbook-ch01
document_key: "pdf:907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75"
raw_sha256: 05ee99818b636112e8a3957832bbbaa77a36d230a1bf7b68537a82342d9e0b3d
summary_sha256: d40328a98c400a1027ca5099027db411cf2b053920689e3a48d190541e6e43f4
source_kind: book
tags: ["kg/source", "source/book", "topic/reasoning-models", "topic/post-training"]
source_url: null
published: "2026"
---
# Raschka · Understanding reasoning models (PDF 26–42)

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Raw note]] · [[AI Engineer - Structured/Raschka — Reasoning Model — CH01 Understanding reasoning models|Structured note]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=26|PDF pages 26–42]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/build-reasoning-model-book|Build a Reasoning Model (From Scratch)]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] · description · section = ch01 · [[#Evidence r01|r01]] ^a-0150f36693a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01-s1-1|Defining reasoning in the context of LLMs]] · description · section = 1.1 · [[#Evidence r23|r23]] ^a-7d52b3ccc23f
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01-s1-2|Understanding the standard LLM training pipeline]] · description · section = 1.2 · [[#Evidence r61|r61]] ^a-95db49c83768
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01-s1-3|Improving LLM reasoning with training and inference techniques]] · description · section = 1.3 · [[#Evidence r100|r100]] ^a-e28946fdeff3
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01-s1-4|Pattern matching vs. logical reasoning]] · description · section = 1.4 · [[#Evidence r132|r132]] ^a-e08c192bd5f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01-s1-5|Simulating reasoning without explicit rules]] · description · section = 1.5 · [[#Evidence r162|r162]] ^a-bf60e70c9550
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01-s1-6|Why build reasoning models from scratch?]] · description · section = 1.6 · [[#Evidence r181|r181]] ^a-1657d066cbd1
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01-s1-7|A road map to building reasoning models from scratch]] · description · section = 1.7 · [[#Evidence r215|r215]] ^a-623ff040e0a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch01|Understanding reasoning models]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] · description · [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r239|r239]] ^a-354230f8b5a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/chain-of-thought|Chain-of-thought reasoning]] · description · [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r31|r31]] ^a-38473f70b019
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **has value** A reasoning-enhanced model generates intermediate solution steps before the final answer. The steps may be displayed or enclosed in <think> tags, and improve performance on some multistep tasks. The ability exists on a continuum and often aids agent planning, tool use and error recovery. · definition · [[#Evidence r13|r13]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] ^a-1cf9b9c9f5f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/chain-of-thought|Chain-of-thought reasoning]] **has value** Figures 1.1 and 1.2 contrast a direct answer of eight apples with an intermediate computation: Alice starts with three and Bob five, the transfer leaves two and six, and their sum stays eight. Generated intermediate steps may or may not be visible. · illustration · figures = 1.1–1.2 · [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r57|r57]] ^a-2df6878e795c
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-pattern-matching|Statistical pattern matching in LLMs]] **has value** LLMs predict statistically plausible next tokens, including familiar chains of inference. This mechanism can simulate deliberation and still generate invalid steps, especially for novel or long logical problems. Human and rule-based reasoning involve explicit manipulations and constraints; similarity of generated text to human reasoning is an open research question. · description · [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r56|r56]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r146|r146]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] ^a-1a0f0e2ac465
- [[AI Engineer - Knowledge Graph/Graph/Entities/formal-logical-reasoning|Formal logical reasoning]] **has value** Logical conclusions follow from formal premises. Rule-based systems maintain explicit relations and can identify contradictory knowledge. Building and maintaining those rule sets requires manual effort. · description · [[#Evidence r140|r140]] [[#Evidence r161|r161]] ^a-2224aa918bde
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-contradictory-premises|Contradictory bird premise example]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/formal-logical-reasoning|Formal logical reasoning]] · description · [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r158|r158]] ^a-a3188c502ecf
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-contradictory-premises|Contradictory bird premise example]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-pattern-matching|Statistical pattern matching in LLMs]] · description · [[#Evidence r146|r146]] [[#Evidence r164|r164]] [[#Evidence r168|r168]] ^a-1b346eb1d535
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-contradictory-premises|Contradictory bird premise example]] **has value** Given universal bird flight and penguin membership, a closed-world deduction implies penguins fly; external knowledge of flightless penguins contradicts the premise. The book uses GPT-4o’s response as an example of implicit correction through learned patterns. · illustration · figures = 1.6–1.7 · [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r165|r165]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] ^a-984fd32e21a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-training-pipeline|LLM training pipeline]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pretraining|Pretraining]] · description · [[#Evidence r63|r63]] [[#Evidence r69|r69]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] ^a-a1b31983b6db
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-training-pipeline|LLM training pipeline]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · [[#Evidence r63|r63]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r80|r80]] ^a-cf368a75d5d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · description · [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] ^a-33d0a39415fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-preference-tuning|Preference tuning]] · description · [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] ^a-18339474ef67
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-training-pipeline|LLM training pipeline]] **has value** Initialize randomly, pretrain at next-token prediction scale, optionally continue on specialized mid-training data, and post-train for instruction adherence and preference alignment. Figure 1.4 illustrates an unfocused pretrained response becoming a concise requested summary and then a preference-aligned style. A chat interface adds system prompts and multi-turn context management. · description · figures = 1.3–1.4 · [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r102|r102]] ^a-29527cd84f8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-tokenizer|LLM tokenizer]] **has value** Tokens may be words, word fragments or punctuation. Encode them as numerical IDs for the language model, and decode IDs into text. · description · [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] ^a-8d634758d748
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-inference-time-scaling|Inference-time compute scaling]] · description · [[#Evidence r106|r106]] [[#Evidence r116|r116]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r122|r122]] ^a-3c5df40630cc
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · description · [[#Evidence r116|r116]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] ^a-cae74f2407c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/distillation|Distillation]] · description · [[#Evidence r116|r116]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] ^a-ea0d29ed10b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-inference-time-scaling|Inference-time compute scaling]] **has value** Increase inference compute through chain-of-thought generation, sampling, evaluation, or refinement while keeping weights fixed. Training methods modify weights instead. The book discusses how public reasoning models o1 and DeepSeek-R1 motivated this development, citing announcements dated September 12 2024 and January 2025. · description · figure = 1.5 · scope = Historical account in the textbook · [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r122|r122]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] ^a-76f76854ce0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-verifiable-rewards|Reinforcement learning with verifiable rewards]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · description · [[#Evidence r123|r123]] [[#Evidence r124|r124]] ^a-65cd50f373f5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-verifiable-rewards|Reinforcement learning with verifiable rewards]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verifiable-reward-function|Verifiable reward function]] · description · [[#Evidence r124|r124]] [[#Evidence r129|r129]] ^a-52ab04f8be45
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-rlhf|Reinforcement learning from human feedback]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · description · [[#Evidence r128|r128]] [[#Evidence r129|r129]] ^a-fc6ba8ed511e
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-rlhf|Reinforcement learning from human feedback]] **has value** Human feedback can mean rankings or judgments of responses for preference alignment; verifiable reasoning rewards can use outcomes such as answers or code execution to guide training. · description · [[#Evidence r128|r128]] [[#Evidence r129|r129]] ^a-fca2bcecf1b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/distillation|Distillation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · description · [[#Evidence r125|r125]] [[#Evidence r126|r126]] ^a-f3b9baa36099
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-cost|Reasoning inference compute cost]] **has value** More generated reasoning tokens require more sequential decoding forward passes. Multiple sampled solutions, model calls, tool calls and verification also consume compute. Complex problems can warrant the expense, while simple prompts can be handled by a shorter direct generation. · description · figure = 1.8 · [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] ^a-53c037abb949
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-autoregressive-decoding|Autoregressive LLM decoding]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-tokenizer|LLM tokenizer]] · description · [[#Evidence r210|r210]] ^a-4d5eef81fa97
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-autoregressive-decoding|Autoregressive LLM decoding]] **has value** Repeatedly predict a new token conditioned on the input and previously generated tokens, append it and use the enlarged sequence for the next prediction. · description · [[#Evidence r209|r209]] [[#Evidence r210|r210]] ^a-c7bf12f4887f
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-base|Load and generate from a baseline model]] · description · [[#Evidence r233|r233]] [[#Evidence r240|r240]] ^a-70160cfeef61
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-evaluate|Evaluate baseline or improved model]] · description · [[#Evidence r234|r234]] [[#Evidence r241|r241]] ^a-466331dca086
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-inference|Improve reasoning at inference time]] · description · [[#Evidence r217|r217]] [[#Evidence r242|r242]] ^a-7aa5d39dbfe6
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-train|Improve reasoning by training]] · description · [[#Evidence r218|r218]] [[#Evidence r243|r243]] ^a-91910d898ce9
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-base|Load and generate from a baseline model]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-evaluate|Evaluate baseline or improved model]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] · [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] ^a-7a0b586b4df8
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-evaluate|Evaluate baseline or improved model]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-inference|Improve reasoning at inference time]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] · [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r242|r242]] ^a-5760bf8141d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-evaluate|Evaluate baseline or improved model]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-train|Improve reasoning by training]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] · [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r243|r243]] ^a-65112e7b713f
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-inference|Improve reasoning at inference time]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-evaluate|Evaluate baseline or improved model]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] · condition = After applying a reasoning-enhancement technique, evaluate its effects. · [[#Evidence r234|r234]] [[#Evidence r237|r237]] ^a-ca1734b75fe2
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-train|Improve reasoning by training]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-roadmap-evaluate|Evaluate baseline or improved model]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] · condition = After applying a reasoning-enhancement technique, evaluate its effects. · [[#Evidence r234|r234]] [[#Evidence r237|r237]] ^a-1d5fa437337c
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reasoning-roadmap|Reasoning model development workflow]] **has value** The book starts with a pretrained model and generation functions, adds an answer verifier and benchmark, then applies chain-of-thought prompting, sampling and self-consistency, and confidence-guided iterative refinement. It moves to reinforcement learning and distillation with continued evaluation of improvement. · description · figures = 1.9–1.10 · [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r277|r277]] ^a-b64c45e1a295
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-pattern-matching|Statistical pattern matching in LLMs]] **has value** A completion of ‘The capital of Germany is…’ with Berlin illustrates recall of a learned association. · illustration · scope = Pattern-matching example · [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r147|r147]] ^a-4b8dd729cc2c

## Coverage

- r01 · Raw 5–8 · PDF page 26 · printed page 1 · b01 · [[#Evidence r01|evidence]] for [[#^a-0150f36693a6|a-0150f36693a6]]
- r02 · Raw 12–14 · PDF page 26 · printed page 1 · b02 · navigation · Running header or printed page number at the page margin.
- r03 · Raw 18–20 · PDF page 26 · printed page 1 · b03 · navigation · Chapter scope list, heading, folio or reading navigation.
- r04 · Raw 24–26 · PDF page 26 · printed page 1 · b04 · navigation · Chapter scope list, heading, folio or reading navigation.
- r05 · Raw 30–32 · PDF page 26 · printed page 1 · b05 · navigation · Chapter scope list, heading, folio or reading navigation.
- r06 · Raw 36–38 · PDF page 26 · printed page 1 · b06 · navigation · Chapter scope list, heading, folio or reading navigation.
- r07 · Raw 42–44 · PDF page 26 · printed page 1 · b07 · navigation · Chapter scope list, heading, folio or reading navigation.
- r08 · Raw 48–50 · PDF page 26 · printed page 1 · b08 · navigation · Chapter scope list, heading, folio or reading navigation.
- r09 · Raw 54–56 · PDF page 26 · printed page 1 · b09 · navigation · Chapter scope list, heading, folio or reading navigation.
- r10 · Raw 60–62 · PDF page 26 · printed page 1 · b10 · navigation · Chapter scope list, heading, folio or reading navigation.
- r11 · Raw 66–68 · PDF page 26 · printed page 1 · b11 · navigation · Chapter scope list, heading, folio or reading navigation.
- r12 · Raw 72–74 · PDF page 26 · printed page 1 · b12 · navigation · Chapter scope list, heading, folio or reading navigation.
- r13 · Raw 78–84 · PDF page 26 · printed page 1 · b13 · [[#Evidence r13|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r14 · Raw 88–90 · PDF page 26 · printed page 1 · b14 · navigation · Running header or printed page number at the page margin.
- r15 · Raw 94–94 · PDF page 26 · printed page 1 · visual evidence · metadata · Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved.
- r16 · Raw 98–101 · PDF page 27 · printed page 2 · b01 · navigation · Running header or printed page number at the page margin.
- r17 · Raw 105–109 · PDF page 27 · printed page 2 · b02 · [[#Evidence r17|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r18 · Raw 113–118 · PDF page 27 · printed page 2 · b03 · [[#Evidence r18|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r19 · Raw 122–126 · PDF page 27 · printed page 2 · b04 · metadata · Author’s cross-reference to earlier architecture book and closing greeting.
- r20 · Raw 130–134 · PDF page 27 · printed page 2 · b05 · [[#Evidence r20|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r21 · Raw 138–145 · PDF page 27 · printed page 2 · b06 · [[#Evidence r21|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r22 · Raw 149–156 · PDF page 27 · printed page 2 · b07 · [[#Evidence r22|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r23 · Raw 160–163 · PDF page 27 · printed page 2 · b08 · [[#Evidence r23|evidence]] for [[#^a-7d52b3ccc23f|a-7d52b3ccc23f]]
- r24 · Raw 167–171 · PDF page 27 · printed page 2 · b09 · [[#Evidence r24|evidence]] for [[#^a-38473f70b019|a-38473f70b019]] [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r25 · Raw 175–181 · PDF page 27 · printed page 2 · b10 · [[#Evidence r25|evidence]] for [[#^a-38473f70b019|a-38473f70b019]] [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r26 · Raw 185–190 · PDF page 27 · printed page 2 · b11 · [[#Evidence r26|evidence]] for [[#^a-38473f70b019|a-38473f70b019]] [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r27 · Raw 194–198 · PDF page 27 · printed page 2 · b12 · [[#Evidence r27|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]]
- r28 · Raw 202–206 · PDF page 28 · printed page 3 · b01 · navigation · Running header or printed page number at the page margin.
- r29 · Raw 210–213 · PDF page 28 · printed page 3 · b02 · [[#Evidence r29|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r30 · Raw 217–219 · PDF page 28 · printed page 3 · b03 · [[#Evidence r30|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r31 · Raw 223–230 · PDF page 28 · printed page 3 · b04 · [[#Evidence r31|evidence]] for [[#^a-38473f70b019|a-38473f70b019]] [[#^a-2df6878e795c|a-2df6878e795c]]
- r32 · Raw 234–238 · PDF page 28 · printed page 3 · b05 · [[#Evidence r32|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r33 · Raw 242–245 · PDF page 28 · printed page 3 · b06 · [[#Evidence r33|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r34 · Raw 249–253 · PDF page 28 · printed page 3 · b07 · [[#Evidence r34|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r35 · Raw 257–259 · PDF page 28 · printed page 3 · b08 · [[#Evidence r35|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r36 · Raw 263–266 · PDF page 28 · printed page 3 · b09 · [[#Evidence r36|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r37 · Raw 270–274 · PDF page 28 · printed page 3 · b10 · [[#Evidence r37|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r38 · Raw 278–281 · PDF page 28 · printed page 3 · b11 · [[#Evidence r38|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r39 · Raw 285–291 · PDF page 28 · printed page 3 · b12 · [[#Evidence r39|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r40 · Raw 295–302 · PDF page 28 · printed page 3 · b13 · [[#Evidence r40|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r41 · Raw 306–306 · PDF page 28 · printed page 3 · visual evidence · [[#Evidence r41|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r42 · Raw 310–313 · PDF page 29 · printed page 4 · b01 · navigation · Running header or printed page number at the page margin.
- r43 · Raw 317–320 · PDF page 29 · printed page 4 · b02 · [[#Evidence r43|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r44 · Raw 324–328 · PDF page 29 · printed page 4 · b03 · [[#Evidence r44|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r45 · Raw 332–334 · PDF page 29 · printed page 4 · b04 · [[#Evidence r45|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r46 · Raw 338–340 · PDF page 29 · printed page 4 · b05 · [[#Evidence r46|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r47 · Raw 344–347 · PDF page 29 · printed page 4 · b06 · [[#Evidence r47|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r48 · Raw 351–354 · PDF page 29 · printed page 4 · b07 · [[#Evidence r48|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r49 · Raw 358–360 · PDF page 29 · printed page 4 · b08 · [[#Evidence r49|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r50 · Raw 364–367 · PDF page 29 · printed page 4 · b09 · [[#Evidence r50|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r51 · Raw 371–373 · PDF page 29 · printed page 4 · b10 · [[#Evidence r51|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r52 · Raw 377–382 · PDF page 29 · printed page 4 · b11 · [[#Evidence r52|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r53 · Raw 386–391 · PDF page 29 · printed page 4 · b12 · [[#Evidence r53|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r54 · Raw 395–401 · PDF page 29 · printed page 4 · b13 · [[#Evidence r54|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r55 · Raw 405–407 · PDF page 29 · printed page 4 · b14 · navigation · Chapter scope list, heading, folio or reading navigation.
- r56 · Raw 411–420 · PDF page 29 · printed page 4 · b15 · [[#Evidence r56|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r57 · Raw 424–424 · PDF page 29 · printed page 4 · visual evidence · [[#Evidence r57|evidence]] for [[#^a-2df6878e795c|a-2df6878e795c]]
- r58 · Raw 428–432 · PDF page 30 · printed page 5 · b01 · navigation · Running header or printed page number at the page margin.
- r59 · Raw 436–441 · PDF page 30 · printed page 5 · b02 · [[#Evidence r59|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r60 · Raw 445–449 · PDF page 30 · printed page 5 · b03 · [[#Evidence r60|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r61 · Raw 453–456 · PDF page 30 · printed page 5 · b04 · [[#Evidence r61|evidence]] for [[#^a-95db49c83768|a-95db49c83768]]
- r62 · Raw 460–465 · PDF page 30 · printed page 5 · b05 · [[#Evidence r62|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r63 · Raw 469–475 · PDF page 30 · printed page 5 · b06 · [[#Evidence r63|evidence]] for [[#^a-a1b31983b6db|a-a1b31983b6db]] [[#^a-cf368a75d5d5|a-cf368a75d5d5]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r64 · Raw 479–481 · PDF page 30 · printed page 5 · b07 · [[#Evidence r64|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r65 · Raw 485–488 · PDF page 30 · printed page 5 · b08 · [[#Evidence r65|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r66 · Raw 492–494 · PDF page 30 · printed page 5 · b09 · [[#Evidence r66|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r67 · Raw 498–500 · PDF page 30 · printed page 5 · b10 · [[#Evidence r67|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r68 · Raw 504–509 · PDF page 30 · printed page 5 · b11 · [[#Evidence r68|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r69 · Raw 513–518 · PDF page 30 · printed page 5 · b12 · [[#Evidence r69|evidence]] for [[#^a-a1b31983b6db|a-a1b31983b6db]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r70 · Raw 522–527 · PDF page 30 · printed page 5 · b13 · [[#Evidence r70|evidence]] for [[#^a-cf368a75d5d5|a-cf368a75d5d5]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r71 · Raw 531–536 · PDF page 30 · printed page 5 · b14 · [[#Evidence r71|evidence]] for [[#^a-a1b31983b6db|a-a1b31983b6db]] [[#^a-cf368a75d5d5|a-cf368a75d5d5]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r72 · Raw 540–546 · PDF page 30 · printed page 5 · b15 · [[#Evidence r72|evidence]] for [[#^a-a1b31983b6db|a-a1b31983b6db]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r73 · Raw 550–550 · PDF page 30 · printed page 5 · visual evidence · [[#Evidence r73|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r74 · Raw 554–557 · PDF page 31 · printed page 6 · b01 · navigation · Running header or printed page number at the page margin.
- r75 · Raw 561–563 · PDF page 31 · printed page 6 · b02 · navigation · Chapter scope list, heading, folio or reading navigation.
- r76 · Raw 567–571 · PDF page 31 · printed page 6 · b03 · [[#Evidence r76|evidence]] for [[#^a-8d634758d748|a-8d634758d748]]
- r77 · Raw 575–579 · PDF page 31 · printed page 6 · b04 · [[#Evidence r77|evidence]] for [[#^a-8d634758d748|a-8d634758d748]]
- r78 · Raw 583–587 · PDF page 31 · printed page 6 · b05 · [[#Evidence r78|evidence]] for [[#^a-8d634758d748|a-8d634758d748]]
- r79 · Raw 591–599 · PDF page 31 · printed page 6 · b06 · [[#Evidence r79|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r80 · Raw 603–608 · PDF page 31 · printed page 6 · b07 · [[#Evidence r80|evidence]] for [[#^a-cf368a75d5d5|a-cf368a75d5d5]] [[#^a-33d0a39415fb|a-33d0a39415fb]] [[#^a-18339474ef67|a-18339474ef67]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r81 · Raw 612–619 · PDF page 31 · printed page 6 · b08 · [[#Evidence r81|evidence]] for [[#^a-33d0a39415fb|a-33d0a39415fb]] [[#^a-18339474ef67|a-18339474ef67]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r82 · Raw 623–629 · PDF page 31 · printed page 6 · b09 · [[#Evidence r82|evidence]] for [[#^a-33d0a39415fb|a-33d0a39415fb]] [[#^a-18339474ef67|a-18339474ef67]] [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r83 · Raw 633–639 · PDF page 31 · printed page 6 · b10 · [[#Evidence r83|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r84 · Raw 643–643 · PDF page 31 · printed page 6 · visual evidence · metadata · Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved.
- r85 · Raw 647–651 · PDF page 32 · printed page 7 · b01 · navigation · Running header or printed page number at the page margin.
- r86 · Raw 655–658 · PDF page 32 · printed page 7 · b02 · [[#Evidence r86|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r87 · Raw 662–664 · PDF page 32 · printed page 7 · b03 · [[#Evidence r87|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r88 · Raw 668–670 · PDF page 32 · printed page 7 · b04 · [[#Evidence r88|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r89 · Raw 674–681 · PDF page 32 · printed page 7 · b05 · [[#Evidence r89|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r90 · Raw 685–690 · PDF page 32 · printed page 7 · b06 · [[#Evidence r90|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r91 · Raw 694–696 · PDF page 32 · printed page 7 · b07 · [[#Evidence r91|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r92 · Raw 700–706 · PDF page 32 · printed page 7 · b08 · [[#Evidence r92|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r93 · Raw 710–714 · PDF page 32 · printed page 7 · b09 · [[#Evidence r93|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r94 · Raw 718–720 · PDF page 32 · printed page 7 · b10 · [[#Evidence r94|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r95 · Raw 724–726 · PDF page 32 · printed page 7 · b11 · [[#Evidence r95|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r96 · Raw 730–733 · PDF page 32 · printed page 7 · b12 · [[#Evidence r96|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r97 · Raw 737–743 · PDF page 32 · printed page 7 · b13 · [[#Evidence r97|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r98 · Raw 747–753 · PDF page 32 · printed page 7 · b14 · [[#Evidence r98|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r99 · Raw 757–764 · PDF page 32 · printed page 7 · b15 · [[#Evidence r99|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r100 · Raw 768–771 · PDF page 32 · printed page 7 · b16 · [[#Evidence r100|evidence]] for [[#^a-e28946fdeff3|a-e28946fdeff3]] [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r101 · Raw 775–781 · PDF page 32 · printed page 7 · b17 · [[#Evidence r101|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r102 · Raw 785–785 · PDF page 32 · printed page 7 · visual evidence · [[#Evidence r102|evidence]] for [[#^a-29527cd84f8c|a-29527cd84f8c]]
- r103 · Raw 789–792 · PDF page 33 · printed page 8 · b01 · navigation · Running header or printed page number at the page margin.
- r104 · Raw 796–799 · PDF page 33 · printed page 8 · b02 · [[#Evidence r104|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r105 · Raw 803–811 · PDF page 33 · printed page 8 · b03 · [[#Evidence r105|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r106 · Raw 815–820 · PDF page 33 · printed page 8 · b04 · [[#Evidence r106|evidence]] for [[#^a-3c5df40630cc|a-3c5df40630cc]] [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r107 · Raw 824–827 · PDF page 33 · printed page 8 · b05 · [[#Evidence r107|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r108 · Raw 831–833 · PDF page 33 · printed page 8 · b06 · [[#Evidence r108|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r109 · Raw 837–840 · PDF page 33 · printed page 8 · b07 · [[#Evidence r109|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r110 · Raw 844–846 · PDF page 33 · printed page 8 · b08 · [[#Evidence r110|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r111 · Raw 850–852 · PDF page 33 · printed page 8 · b09 · [[#Evidence r111|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r112 · Raw 856–859 · PDF page 33 · printed page 8 · b10 · [[#Evidence r112|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r113 · Raw 863–866 · PDF page 33 · printed page 8 · b11 · [[#Evidence r113|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r114 · Raw 870–873 · PDF page 33 · printed page 8 · b12 · [[#Evidence r114|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r115 · Raw 877–881 · PDF page 33 · printed page 8 · b13 · [[#Evidence r115|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r116 · Raw 885–890 · PDF page 33 · printed page 8 · b14 · [[#Evidence r116|evidence]] for [[#^a-3c5df40630cc|a-3c5df40630cc]] [[#^a-cae74f2407c5|a-cae74f2407c5]] [[#^a-ea0d29ed10b5|a-ea0d29ed10b5]] [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r117 · Raw 894–896 · PDF page 33 · printed page 8 · b15 · [[#Evidence r117|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r118 · Raw 900–902 · PDF page 33 · printed page 8 · b16 · [[#Evidence r118|evidence]] for [[#^a-3c5df40630cc|a-3c5df40630cc]] [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r119 · Raw 906–909 · PDF page 33 · printed page 8 · b17 · [[#Evidence r119|evidence]] for [[#^a-3c5df40630cc|a-3c5df40630cc]] [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r120 · Raw 913–913 · PDF page 33 · printed page 8 · visual evidence · [[#Evidence r120|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r121 · Raw 917–921 · PDF page 34 · printed page 9 · b01 · navigation · Running header or printed page number at the page margin.
- r122 · Raw 925–931 · PDF page 34 · printed page 9 · b02 · [[#Evidence r122|evidence]] for [[#^a-3c5df40630cc|a-3c5df40630cc]] [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r123 · Raw 935–937 · PDF page 34 · printed page 9 · b03 · [[#Evidence r123|evidence]] for [[#^a-cae74f2407c5|a-cae74f2407c5]] [[#^a-65cd50f373f5|a-65cd50f373f5]]
- r124 · Raw 941–951 · PDF page 34 · printed page 9 · b04 · [[#Evidence r124|evidence]] for [[#^a-cae74f2407c5|a-cae74f2407c5]] [[#^a-65cd50f373f5|a-65cd50f373f5]] [[#^a-52ab04f8be45|a-52ab04f8be45]]
- r125 · Raw 955–957 · PDF page 34 · printed page 9 · b05 · [[#Evidence r125|evidence]] for [[#^a-ea0d29ed10b5|a-ea0d29ed10b5]] [[#^a-f3b9baa36099|a-f3b9baa36099]]
- r126 · Raw 961–971 · PDF page 34 · printed page 9 · b06 · [[#Evidence r126|evidence]] for [[#^a-ea0d29ed10b5|a-ea0d29ed10b5]] [[#^a-f3b9baa36099|a-f3b9baa36099]]
- r127 · Raw 975–977 · PDF page 34 · printed page 9 · b07 · navigation · Chapter scope list, heading, folio or reading navigation.
- r128 · Raw 981–988 · PDF page 34 · printed page 9 · b08 · [[#Evidence r128|evidence]] for [[#^a-fc6ba8ed511e|a-fc6ba8ed511e]] [[#^a-fca2bcecf1b6|a-fca2bcecf1b6]]
- r129 · Raw 992–1002 · PDF page 34 · printed page 9 · b09 · [[#Evidence r129|evidence]] for [[#^a-52ab04f8be45|a-52ab04f8be45]] [[#^a-fc6ba8ed511e|a-fc6ba8ed511e]] [[#^a-fca2bcecf1b6|a-fca2bcecf1b6]]
- r130 · Raw 1006–1006 · PDF page 34 · printed page 9 · visual evidence · metadata · Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved.
- r131 · Raw 1010–1013 · PDF page 35 · printed page 10 · b01 · navigation · Running header or printed page number at the page margin.
- r132 · Raw 1017–1020 · PDF page 35 · printed page 10 · b02 · [[#Evidence r132|evidence]] for [[#^a-e08c192bd5f3|a-e08c192bd5f3]]
- r133 · Raw 1024–1030 · PDF page 35 · printed page 10 · b03 · [[#Evidence r133|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r134 · Raw 1034–1040 · PDF page 35 · printed page 10 · b04 · [[#Evidence r134|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r135 · Raw 1044–1046 · PDF page 35 · printed page 10 · b05 · [[#Evidence r135|evidence]] for [[#^a-4b8dd729cc2c|a-4b8dd729cc2c]]
- r136 · Raw 1050–1052 · PDF page 35 · printed page 10 · b06 · [[#Evidence r136|evidence]] for [[#^a-4b8dd729cc2c|a-4b8dd729cc2c]]
- r137 · Raw 1056–1058 · PDF page 35 · printed page 10 · b07 · [[#Evidence r137|evidence]] for [[#^a-4b8dd729cc2c|a-4b8dd729cc2c]]
- r138 · Raw 1062–1067 · PDF page 35 · printed page 10 · b08 · [[#Evidence r138|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]] [[#^a-4b8dd729cc2c|a-4b8dd729cc2c]]
- r139 · Raw 1071–1075 · PDF page 35 · printed page 10 · b09 · [[#Evidence r139|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r140 · Raw 1079–1083 · PDF page 35 · printed page 10 · b10 · [[#Evidence r140|evidence]] for [[#^a-2224aa918bde|a-2224aa918bde]]
- r141 · Raw 1087–1089 · PDF page 35 · printed page 10 · b11 · [[#Evidence r141|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r142 · Raw 1093–1095 · PDF page 35 · printed page 10 · b12 · [[#Evidence r142|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r143 · Raw 1099–1101 · PDF page 35 · printed page 10 · b13 · [[#Evidence r143|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r144 · Raw 1105–1108 · PDF page 35 · printed page 10 · b14 · [[#Evidence r144|evidence]] for [[#^a-a3188c502ecf|a-a3188c502ecf]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r145 · Raw 1112–1118 · PDF page 35 · printed page 10 · b15 · [[#Evidence r145|evidence]] for [[#^a-a3188c502ecf|a-a3188c502ecf]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r146 · Raw 1122–1127 · PDF page 35 · printed page 10 · b16 · [[#Evidence r146|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]] [[#^a-1b346eb1d535|a-1b346eb1d535]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r147 · Raw 1131–1131 · PDF page 35 · printed page 10 · visual evidence · [[#Evidence r147|evidence]] for [[#^a-4b8dd729cc2c|a-4b8dd729cc2c]]
- r148 · Raw 1135–1139 · PDF page 36 · printed page 11 · b01 · navigation · Running header or printed page number at the page margin.
- r149 · Raw 1143–1145 · PDF page 36 · printed page 11 · b02 · [[#Evidence r149|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r150 · Raw 1149–1152 · PDF page 36 · printed page 11 · b03 · [[#Evidence r150|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r151 · Raw 1156–1159 · PDF page 36 · printed page 11 · b04 · [[#Evidence r151|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r152 · Raw 1163–1166 · PDF page 36 · printed page 11 · b05 · [[#Evidence r152|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r153 · Raw 1170–1173 · PDF page 36 · printed page 11 · b06 · [[#Evidence r153|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r154 · Raw 1177–1180 · PDF page 36 · printed page 11 · b07 · [[#Evidence r154|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r155 · Raw 1184–1186 · PDF page 36 · printed page 11 · b08 · [[#Evidence r155|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r156 · Raw 1190–1196 · PDF page 36 · printed page 11 · b09 · [[#Evidence r156|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r157 · Raw 1200–1202 · PDF page 36 · printed page 11 · b10 · [[#Evidence r157|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r158 · Raw 1206–1210 · PDF page 36 · printed page 11 · b11 · [[#Evidence r158|evidence]] for [[#^a-a3188c502ecf|a-a3188c502ecf]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r159 · Raw 1214–1217 · PDF page 36 · printed page 11 · b12 · [[#Evidence r159|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r160 · Raw 1221–1223 · PDF page 36 · printed page 11 · b13 · navigation · Chapter scope list, heading, folio or reading navigation.
- r161 · Raw 1227–1237 · PDF page 36 · printed page 11 · b14 · [[#Evidence r161|evidence]] for [[#^a-2224aa918bde|a-2224aa918bde]]
- r162 · Raw 1241–1244 · PDF page 36 · printed page 11 · b15 · [[#Evidence r162|evidence]] for [[#^a-bf60e70c9550|a-bf60e70c9550]]
- r163 · Raw 1248–1252 · PDF page 36 · printed page 11 · b16 · [[#Evidence r163|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r164 · Raw 1256–1260 · PDF page 36 · printed page 11 · b17 · [[#Evidence r164|evidence]] for [[#^a-1b346eb1d535|a-1b346eb1d535]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r165 · Raw 1264–1264 · PDF page 36 · printed page 11 · visual evidence · [[#Evidence r165|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r166 · Raw 1268–1271 · PDF page 37 · printed page 12 · b01 · navigation · Running header or printed page number at the page margin.
- r167 · Raw 1275–1278 · PDF page 37 · printed page 12 · b02 · [[#Evidence r167|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r168 · Raw 1282–1285 · PDF page 37 · printed page 12 · b03 · [[#Evidence r168|evidence]] for [[#^a-1b346eb1d535|a-1b346eb1d535]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r169 · Raw 1289–1293 · PDF page 37 · printed page 12 · b04 · [[#Evidence r169|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r170 · Raw 1297–1308 · PDF page 37 · printed page 12 · b05 · [[#Evidence r170|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r171 · Raw 1312–1316 · PDF page 37 · printed page 12 · b06 · [[#Evidence r171|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]] [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r172 · Raw 1320–1320 · PDF page 37 · printed page 12 · visual evidence · [[#Evidence r172|evidence]] for [[#^a-984fd32e21a3|a-984fd32e21a3]]
- r173 · Raw 1324–1328 · PDF page 38 · printed page 13 · b01 · navigation · Running header or printed page number at the page margin.
- r174 · Raw 1332–1334 · PDF page 38 · printed page 13 · b02 · [[#Evidence r174|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r175 · Raw 1338–1340 · PDF page 38 · printed page 13 · b03 · [[#Evidence r175|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r176 · Raw 1344–1346 · PDF page 38 · printed page 13 · b04 · [[#Evidence r176|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r177 · Raw 1350–1352 · PDF page 38 · printed page 13 · b05 · [[#Evidence r177|evidence]] for [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r178 · Raw 1356–1365 · PDF page 38 · printed page 13 · b06 · [[#Evidence r178|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]] [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r179 · Raw 1369–1374 · PDF page 38 · printed page 13 · b07 · [[#Evidence r179|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]] [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r180 · Raw 1378–1388 · PDF page 38 · printed page 13 · b08 · [[#Evidence r180|evidence]] for [[#^a-1cf9b9c9f5f3|a-1cf9b9c9f5f3]] [[#^a-1a0f0e2ac465|a-1a0f0e2ac465]]
- r181 · Raw 1392–1395 · PDF page 38 · printed page 13 · b09 · [[#Evidence r181|evidence]] for [[#^a-1657d066cbd1|a-1657d066cbd1]]
- r182 · Raw 1399–1404 · PDF page 38 · printed page 13 · b10 · [[#Evidence r182|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r183 · Raw 1408–1410 · PDF page 38 · printed page 13 · b11 · [[#Evidence r183|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r184 · Raw 1414–1419 · PDF page 38 · printed page 13 · b12 · [[#Evidence r184|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r185 · Raw 1423–1426 · PDF page 38 · printed page 13 · b13 · [[#Evidence r185|evidence]] for [[#^a-76f76854ce0c|a-76f76854ce0c]]
- r186 · Raw 1430–1430 · PDF page 38 · printed page 13 · visual evidence · metadata · Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved.
- r187 · Raw 1434–1437 · PDF page 39 · printed page 14 · b01 · navigation · Running header or printed page number at the page margin.
- r188 · Raw 1441–1444 · PDF page 39 · printed page 14 · b02 · [[#Evidence r188|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r189 · Raw 1448–1459 · PDF page 39 · printed page 14 · b03 · [[#Evidence r189|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r190 · Raw 1463–1470 · PDF page 39 · printed page 14 · b04 · [[#Evidence r190|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r191 · Raw 1474–1477 · PDF page 39 · printed page 14 · b05 · [[#Evidence r191|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r192 · Raw 1481–1483 · PDF page 39 · printed page 14 · b06 · [[#Evidence r192|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r193 · Raw 1487–1491 · PDF page 39 · printed page 14 · b07 · [[#Evidence r193|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r194 · Raw 1495–1498 · PDF page 39 · printed page 14 · b08 · [[#Evidence r194|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r195 · Raw 1502–1505 · PDF page 39 · printed page 14 · b09 · [[#Evidence r195|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r196 · Raw 1509–1512 · PDF page 39 · printed page 14 · b10 · [[#Evidence r196|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r197 · Raw 1516–1521 · PDF page 39 · printed page 14 · b11 · [[#Evidence r197|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r198 · Raw 1525–1528 · PDF page 39 · printed page 14 · b12 · [[#Evidence r198|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r199 · Raw 1532–1535 · PDF page 39 · printed page 14 · b13 · [[#Evidence r199|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r200 · Raw 1539–1541 · PDF page 39 · printed page 14 · b14 · [[#Evidence r200|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r201 · Raw 1545–1547 · PDF page 39 · printed page 14 · b15 · [[#Evidence r201|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r202 · Raw 1551–1553 · PDF page 39 · printed page 14 · b16 · [[#Evidence r202|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r203 · Raw 1557–1559 · PDF page 39 · printed page 14 · b17 · [[#Evidence r203|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r204 · Raw 1563–1565 · PDF page 39 · printed page 14 · b18 · [[#Evidence r204|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r205 · Raw 1569–1571 · PDF page 39 · printed page 14 · b19 · [[#Evidence r205|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r206 · Raw 1575–1578 · PDF page 39 · printed page 14 · b20 · [[#Evidence r206|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r207 · Raw 1582–1585 · PDF page 39 · printed page 14 · b21 · [[#Evidence r207|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r208 · Raw 1589–1592 · PDF page 39 · printed page 14 · b22 · [[#Evidence r208|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r209 · Raw 1596–1599 · PDF page 39 · printed page 14 · b23 · [[#Evidence r209|evidence]] for [[#^a-53c037abb949|a-53c037abb949]] [[#^a-c7bf12f4887f|a-c7bf12f4887f]]
- r210 · Raw 1603–1609 · PDF page 39 · printed page 14 · b24 · [[#Evidence r210|evidence]] for [[#^a-53c037abb949|a-53c037abb949]] [[#^a-4d5eef81fa97|a-4d5eef81fa97]] [[#^a-c7bf12f4887f|a-c7bf12f4887f]]
- r211 · Raw 1613–1613 · PDF page 39 · printed page 14 · visual evidence · [[#Evidence r211|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r212 · Raw 1617–1621 · PDF page 40 · printed page 15 · b01 · navigation · Running header or printed page number at the page margin.
- r213 · Raw 1625–1630 · PDF page 40 · printed page 15 · b02 · [[#Evidence r213|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r214 · Raw 1634–1638 · PDF page 40 · printed page 15 · b03 · [[#Evidence r214|evidence]] for [[#^a-53c037abb949|a-53c037abb949]]
- r215 · Raw 1642–1645 · PDF page 40 · printed page 15 · b04 · [[#Evidence r215|evidence]] for [[#^a-623ff040e0a3|a-623ff040e0a3]] [[#^a-354230f8b5a2|a-354230f8b5a2]]
- r216 · Raw 1649–1656 · PDF page 40 · printed page 15 · b05 · [[#Evidence r216|evidence]] for [[#^a-354230f8b5a2|a-354230f8b5a2]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r217 · Raw 1660–1665 · PDF page 40 · printed page 15 · b06 · [[#Evidence r217|evidence]] for [[#^a-7aa5d39dbfe6|a-7aa5d39dbfe6]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r218 · Raw 1669–1673 · PDF page 40 · printed page 15 · b07 · [[#Evidence r218|evidence]] for [[#^a-91910d898ce9|a-91910d898ce9]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r219 · Raw 1677–1681 · PDF page 40 · printed page 15 · b08 · [[#Evidence r219|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r220 · Raw 1685–1691 · PDF page 40 · printed page 15 · b09 · [[#Evidence r220|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r221 · Raw 1695–1697 · PDF page 40 · printed page 15 · b10 · [[#Evidence r221|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r222 · Raw 1701–1703 · PDF page 40 · printed page 15 · b11 · [[#Evidence r222|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r223 · Raw 1707–1709 · PDF page 40 · printed page 15 · b12 · [[#Evidence r223|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r224 · Raw 1713–1716 · PDF page 40 · printed page 15 · b13 · [[#Evidence r224|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r225 · Raw 1720–1722 · PDF page 40 · printed page 15 · b14 · [[#Evidence r225|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r226 · Raw 1726–1728 · PDF page 40 · printed page 15 · b15 · [[#Evidence r226|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r227 · Raw 1732–1734 · PDF page 40 · printed page 15 · b16 · [[#Evidence r227|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r228 · Raw 1738–1740 · PDF page 40 · printed page 15 · b17 · [[#Evidence r228|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r229 · Raw 1744–1747 · PDF page 40 · printed page 15 · b18 · [[#Evidence r229|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r230 · Raw 1751–1753 · PDF page 40 · printed page 15 · b19 · [[#Evidence r230|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r231 · Raw 1757–1763 · PDF page 40 · printed page 15 · b20 · [[#Evidence r231|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r232 · Raw 1767–1771 · PDF page 40 · printed page 15 · b21 · [[#Evidence r232|evidence]] for [[#^a-7a0b586b4df8|a-7a0b586b4df8]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r233 · Raw 1775–1780 · PDF page 40 · printed page 15 · b22 · [[#Evidence r233|evidence]] for [[#^a-70160cfeef61|a-70160cfeef61]] [[#^a-7a0b586b4df8|a-7a0b586b4df8]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r234 · Raw 1784–1787 · PDF page 40 · printed page 15 · b23 · [[#Evidence r234|evidence]] for [[#^a-466331dca086|a-466331dca086]] [[#^a-7a0b586b4df8|a-7a0b586b4df8]] [[#^a-ca1734b75fe2|a-ca1734b75fe2]] [[#^a-1d5fa437337c|a-1d5fa437337c]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r235 · Raw 1791–1791 · PDF page 40 · printed page 15 · visual evidence · [[#Evidence r235|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r236 · Raw 1795–1798 · PDF page 41 · printed page 16 · b01 · navigation · Running header or printed page number at the page margin.
- r237 · Raw 1802–1805 · PDF page 41 · printed page 16 · b02 · [[#Evidence r237|evidence]] for [[#^a-5760bf8141d2|a-5760bf8141d2]] [[#^a-65112e7b713f|a-65112e7b713f]] [[#^a-ca1734b75fe2|a-ca1734b75fe2]] [[#^a-1d5fa437337c|a-1d5fa437337c]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r238 · Raw 1809–1813 · PDF page 41 · printed page 16 · b03 · [[#Evidence r238|evidence]] for [[#^a-5760bf8141d2|a-5760bf8141d2]] [[#^a-65112e7b713f|a-65112e7b713f]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r239 · Raw 1817–1820 · PDF page 41 · printed page 16 · b04 · [[#Evidence r239|evidence]] for [[#^a-354230f8b5a2|a-354230f8b5a2]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r240 · Raw 1824–1830 · PDF page 41 · printed page 16 · b05 · [[#Evidence r240|evidence]] for [[#^a-70160cfeef61|a-70160cfeef61]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r241 · Raw 1834–1840 · PDF page 41 · printed page 16 · b06 · [[#Evidence r241|evidence]] for [[#^a-466331dca086|a-466331dca086]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r242 · Raw 1844–1850 · PDF page 41 · printed page 16 · b07 · [[#Evidence r242|evidence]] for [[#^a-7aa5d39dbfe6|a-7aa5d39dbfe6]] [[#^a-5760bf8141d2|a-5760bf8141d2]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r243 · Raw 1854–1860 · PDF page 41 · printed page 16 · b08 · [[#Evidence r243|evidence]] for [[#^a-91910d898ce9|a-91910d898ce9]] [[#^a-65112e7b713f|a-65112e7b713f]] [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r244 · Raw 1864–1866 · PDF page 41 · printed page 16 · b09 · [[#Evidence r244|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r245 · Raw 1870–1872 · PDF page 41 · printed page 16 · b10 · [[#Evidence r245|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r246 · Raw 1876–1878 · PDF page 41 · printed page 16 · b11 · [[#Evidence r246|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r247 · Raw 1882–1885 · PDF page 41 · printed page 16 · b12 · [[#Evidence r247|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r248 · Raw 1889–1891 · PDF page 41 · printed page 16 · b13 · [[#Evidence r248|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r249 · Raw 1895–1897 · PDF page 41 · printed page 16 · b14 · [[#Evidence r249|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r250 · Raw 1901–1903 · PDF page 41 · printed page 16 · b15 · [[#Evidence r250|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r251 · Raw 1907–1909 · PDF page 41 · printed page 16 · b16 · [[#Evidence r251|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r252 · Raw 1913–1916 · PDF page 41 · printed page 16 · b17 · [[#Evidence r252|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r253 · Raw 1920–1922 · PDF page 41 · printed page 16 · b18 · [[#Evidence r253|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r254 · Raw 1926–1928 · PDF page 41 · printed page 16 · b19 · [[#Evidence r254|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r255 · Raw 1932–1934 · PDF page 41 · printed page 16 · b20 · [[#Evidence r255|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r256 · Raw 1938–1940 · PDF page 41 · printed page 16 · b21 · [[#Evidence r256|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r257 · Raw 1944–1946 · PDF page 41 · printed page 16 · b22 · [[#Evidence r257|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r258 · Raw 1950–1952 · PDF page 41 · printed page 16 · b23 · [[#Evidence r258|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r259 · Raw 1956–1959 · PDF page 41 · printed page 16 · b24 · [[#Evidence r259|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r260 · Raw 1963–1965 · PDF page 41 · printed page 16 · b25 · [[#Evidence r260|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r261 · Raw 1969–1971 · PDF page 41 · printed page 16 · b26 · [[#Evidence r261|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r262 · Raw 1975–1977 · PDF page 41 · printed page 16 · b27 · [[#Evidence r262|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r263 · Raw 1981–1983 · PDF page 41 · printed page 16 · b28 · [[#Evidence r263|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r264 · Raw 1987–1989 · PDF page 41 · printed page 16 · b29 · [[#Evidence r264|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r265 · Raw 1993–1997 · PDF page 41 · printed page 16 · b30 · [[#Evidence r265|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r266 · Raw 2001–2003 · PDF page 41 · printed page 16 · b31 · metadata · Author’s cross-reference to earlier architecture book and closing greeting.
- r267 · Raw 2007–2009 · PDF page 41 · printed page 16 · b32 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r268 · Raw 2013–2015 · PDF page 41 · printed page 16 · b33 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r269 · Raw 2019–2021 · PDF page 41 · printed page 16 · b34 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r270 · Raw 2025–2027 · PDF page 41 · printed page 16 · b35 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r271 · Raw 2031–2033 · PDF page 41 · printed page 16 · b36 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r272 · Raw 2037–2039 · PDF page 41 · printed page 16 · b37 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r273 · Raw 2043–2045 · PDF page 41 · printed page 16 · b38 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r274 · Raw 2049–2051 · PDF page 41 · printed page 16 · b39 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r275 · Raw 2055–2057 · PDF page 41 · printed page 16 · b40 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r276 · Raw 2061–2064 · PDF page 41 · printed page 16 · b41 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r277 · Raw 2068–2068 · PDF page 41 · printed page 16 · visual evidence · [[#Evidence r277|evidence]] for [[#^a-b64c45e1a295|a-b64c45e1a295]]
- r278 · Raw 2072–2076 · PDF page 42 · printed page 17 · b01 · navigation · Running header or printed page number at the page margin.
- r279 · Raw 2080–2082 · PDF page 42 · printed page 17 · b02 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r280 · Raw 2086–2089 · PDF page 42 · printed page 17 · b03 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r281 · Raw 2093–2095 · PDF page 42 · printed page 17 · b04 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r282 · Raw 2099–2101 · PDF page 42 · printed page 17 · b05 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r283 · Raw 2105–2107 · PDF page 42 · printed page 17 · b06 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r284 · Raw 2111–2113 · PDF page 42 · printed page 17 · b07 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r285 · Raw 2117–2120 · PDF page 42 · printed page 17 · b08 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r286 · Raw 2124–2127 · PDF page 42 · printed page 17 · b09 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r287 · Raw 2131–2133 · PDF page 42 · printed page 17 · b10 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r288 · Raw 2137–2139 · PDF page 42 · printed page 17 · b11 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- r289 · Raw 2143–2145 · PDF page 42 · printed page 17 · b12 · restatement · Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow.
- s01 · Structured 3–3 · Understanding reasoning models · navigation · Book index and original PDF link.
- s02 · Structured 5–5 · Understanding reasoning models · navigation · Book index and original PDF link.

### Evidence r01

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 26 · printed page 1 · b01 · lines 5–8 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=26|PDF page 26]]

> ````text
> Understanding 
> reasoning models
> ````

### Evidence r13

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 26 · printed page 1 · b13 · lines 78–84 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=26|PDF page 26]]

> ````text
> Welcome to the next stage of large language models (LLMs): reasoning. LLMs have 
> transformed how we process and generate text, but their success has been largely 
> driven by statistical pattern recognition. New advances in reasoning methods now 
> enable LLMs to tackle more complex tasks, such as solving logical puzzles and mul­
> tistep math problems.
> ````

### Evidence r17

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b02 · lines 105–109 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> Moreover, reasoning is an essential technique for making AI agents practical, such as 
> when an agent has to break a task into steps, use tools, and recover from mistakes. Rea­
> soning LLMs are already used in agent applications such as OpenClaw.
> ````

### Evidence r18

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b03 · lines 113–118 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> In this book, you’ll learn the inner workings of LLM reasoning methods through 
> a hands-on, code-first approach. We’ll start with a pretrained LLM and extend it step 
> by step with reasoning capabilities. We’ll implement these reasoning components our­
> selves, from scratch, to see how these methods work in practice.
> ````

### Evidence r20

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b05 · lines 130–134 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> Even if you just have a cursory knowledge of how LLMs are built, by the end of this 
> book, you will understand how reasoning models work and be equipped to design, pro­
> totype, and evaluate the main methods for improving reasoning in LLMs.
> ````

### Evidence r21

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b06 · lines 138–145 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> When working with reasoning models, it’s crucial to know how to automatically 
> check whether answers are correct on tasks such as math and how to turn a general-­
> purpose model into a smaller reasoning model. We will use math examples throughout 
> the book because they are easy to check automatically, but you do not need advanced 
> math knowledge to follow along. Understanding reasoning methods is the central 
> focus of this book.
> ````

### Evidence r22

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b07 · lines 149–156 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> With its focus on practical applications and explanations, this book is intended for 
> LLM engineers, machine learning researchers, applied scientists, and software develop­
> ers. Understanding how reasoning models are set up will help us judge when a standard 
> LLM is sufficient and when extra reasoning machinery is worth the added complexity, 
> cost, and latency. It will also help us design better evaluations, debug failures on mul­
> tistep tasks, and adapt reasoning techniques to real products and research workflows.
> ````

### Evidence r23

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b08 · lines 160–163 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> 1.1	
> Defining reasoning in the context of LLMs
> ````

### Evidence r24

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b09 · lines 167–171 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> In this book, I use the term reasoning in a practical engineering sense rather than a 
> philosophical one. In the context of LLMs, reasoning refers to a model generating 
> intermediate steps before producing its final answer.
> ````

### Evidence r25

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b10 · lines 175–181 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> These intermediate steps may appear as visible step-by-step explanations, or they may 
> be enclosed in special tags such as <think>...</think> and be hidden from the user. In 
> either case, the core idea remains the same. The model is encouraged or trained to 
> use tokens for intermediate problem-solving steps rather than jumping directly to the 
> conclusion.
> ````

### Evidence r26

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b11 · lines 185–190 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> Correspondingly, I use reasoning model to mean an LLM that has been improved, 
> either through training or prompting techniques, to produce such intermediate steps, 
> which often increases accuracy on complex tasks such as coding, logical puzzles, and 
> math problems.
> ````

### Evidence r27

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 27 · printed page 2 · b12 · lines 194–198 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=27|PDF page 27]]

> ````text
> Before we get to the coding portions of this book, I will briefly discuss the main tech­
> niques that improve these reasoning behaviors and how they relate to pattern matching 
> and logical reasoning. This will lay the groundwork for later discussions of how LLMs 
> ````

### Evidence r29

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b02 · lines 210–213 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> are currently built, how they handle reasoning tasks, and what they are and are not so 
> good at.
> ````

### Evidence r30

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b03 · lines 217–219 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> Chain-of-thought (CoT)
> ````

### Evidence r31

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b04 · lines 223–230 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> This style of generating intermediate steps is often referred to as chain of thought 
> (CoT). Researchers and engineers often say that the model “thinks” through the prob­
> lem step by step, meaning that it makes its intermediate reasoning process explicit 
> and easier to follow. In this book, I use the terms reasoning and thinking in that com­
> mon engineering sense. This does not imply that LLMs actually reason or think in the 
> same way humans do.
> ````

### Evidence r32

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b05 · lines 234–238 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> Figure 1.1 illustrates how a conventional LLM generates the answer to a user’s ques­
> tion. A conventional LLM might not show how it came up with its answer, and while 
> the answer might be correct, it doesn’t help the user understand the process behind it.
> ````

### Evidence r33

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b06 · lines 242–245 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> The question or task
> provided by the user
> ````

### Evidence r34

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b07 · lines 249–253 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> Prompt: Alice has 3 apples and Bob has 5 apples.
> Alice gives 1 apple to Bob.
> How many apples do they have together?
> ````

### Evidence r35

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b08 · lines 257–259 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> User
> ````

### Evidence r36

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b09 · lines 263–266 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> Conventional LLM
> Answer: 8 apples
> ````

### Evidence r37

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b10 · lines 270–274 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> The output that the LLM
> generates to answer the
> user’s question
> ````

### Evidence r38

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b11 · lines 278–281 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> Figure 1.1  A simplified illustration of how a conventional, nonreasoning LLM might respond to a 
> question with a short answer
> ````

### Evidence r39

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b12 · lines 285–291 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> Figure 1.2 illustrates a simple example of multistep (CoT) reasoning in an LLM. The 
> LLM-produced intermediate reasoning steps look very much like a person articulat­
> ing internal thoughts aloud. How closely these methods (and the resulting reasoning 
> processes) mirror human reasoning remains an open research question, one this book 
> does not attempt to answer.
> ````

### Evidence r40

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · b13 · lines 295–302 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> ````text
> While figure 1.2 is a typical example of chain-of-thought reasoning, it’s important to 
> emphasize that LLM reasoning differs from traditional, deterministic reasoning. For 
> instance, a symbolic logic engine or theorem prover follows strict, rule-based steps that 
> guarantee consistency and correctness. It works like following a recipe in which every 
> step is fixed and must produce the same result each time. If you follow the steps exactly, 
> you will always end up with the same dish.
> ````

### Evidence r41

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 28 · printed page 3 · visual evidence · lines 306–306 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|PDF page 28]]

> Page inventory records 0 embedded image placements and 20 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|View original page]]

### Evidence r43

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b02 · lines 317–320 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> The question or task
> provided by the user
> ````

### Evidence r44

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b03 · lines 324–328 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Prompt: Alice has 3 apples and Bob has 5 apples.
> Alice gives 1 apple to Bob.
> How many apples do they have together?
> ````

### Evidence r45

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b04 · lines 332–334 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> User
> ````

### Evidence r46

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b05 · lines 338–340 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Reasoning LLM
> ````

### Evidence r47

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b06 · lines 344–347 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Step 1: Identify initial counts
> (Alice = 3, Bob = 5)
> ````

### Evidence r48

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b07 · lines 351–354 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Step 2: Update counts after transfer
> (Alice = 2, Bob = 6)
> ````

### Evidence r49

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b08 · lines 358–360 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Step 3: Calculate total: 2 + 6 = 8
> ````

### Evidence r50

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b09 · lines 364–367 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Intermediate reasoning
> steps (chain of thought)
> ````

### Evidence r51

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b10 · lines 371–373 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Answer: 8 apples
> ````

### Evidence r52

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b11 · lines 377–382 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Figure 1.2  A simplified illustration of how a reasoning LLM might tackle a multistep reasoning task 
> using a chain of thought. Rather than just recalling a fact, the model combines several intermediate 
> reasoning steps to arrive at the correct conclusion. The intermediate reasoning steps may or may not be 
> shown to the user, depending on the implementation.
> ````

### Evidence r53

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b12 · lines 386–391 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> In contrast to a symbolic logic engine, an LLM generates reasoning autoregressively, 
> which means it predicts one token at a time based on statistical patterns in its training 
> data. As a result, the LLM’s “reasoning steps” are not guaranteed to be logically sound, 
> even if they look convincing.
> ````

### Evidence r54

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b13 · lines 395–401 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> This book focuses on explaining and implementing the fundamental techniques 
> that improve LLM-based reasoning and make LLMs better at handling complex tasks. 
> My hope is that by gaining hands-on experience with these methods, you will be bet­
> ter prepared to understand and improve the reasoning methods being developed and 
> maybe even explore how they compare to human reasoning.
> ````

### Evidence r56

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · b15 · lines 411–420 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> ````text
> Reasoning processes in LLMs may superficially resemble human thought, particularly 
> in how intermediate steps are articulated. But it is important to recognize a key differ­
> ence: humans can engage in deterministic reasoning by deliberately applying rules of 
> logic or by reasoning over an internal model of the world. Deterministic, here, means 
> that if we start with the same facts and follow the same steps, we will always reach 
> the same conclusion. In contrast, current LLM reasoning is probabilistic, meaning 
> that it generates one token at a time based on statistical patterns in training data, 
> without guarantees of logical consistency.
> ````

### Evidence r57

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 29 · printed page 4 · visual evidence · lines 424–424 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|PDF page 29]]

> Page inventory records 0 embedded image placements and 27 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|View original page]]

### Evidence r59

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b02 · lines 436–441 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Humans often reason by consciously manipulating concepts, intuitively understand­
> ing abstract relationships, or generalizing from a few examples. LLMs, by contrast, 
> work by picking up patterns from huge amounts of text rather than relying on built-in 
> reasoning rules or any kind of conscious thought.
> ````

### Evidence r60

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b03 · lines 445–449 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> In short, although the outputs of reasoning-enhanced LLMs can appear human-
> like, the underlying mechanisms differ substantially and remain an active area of 
> exploration.
> ````

### Evidence r61

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b04 · lines 453–456 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> 1.2	
> Understanding the standard LLM training pipeline
> ````

### Evidence r62

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b05 · lines 460–465 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Let’s briefly look at how conventional (nonreasoning) LLMs are typically trained so 
> that we can understand where their limitations lie. This background will also help 
> frame our upcoming discussions on the differences between pattern matching and 
> logical reasoning.
> ````

### Evidence r63

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b06 · lines 469–475 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Before applying any specific reasoning methodology, conventional LLM training is 
> usually structured into two stages: pretraining and post-training, which are illustrated in 
> figure 1.3. Some recent papers also distinguish a mid-training stage between the other 
> two, such as to continue training a model on code, math, or long-context data, but I’ll 
> group that stage under pretraining to keep the terminology simple in this book.
> ````

### Evidence r64

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b07 · lines 479–481 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Post-training
> ````

### Evidence r65

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b08 · lines 485–488 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Initial LLM
> Pretraining
> ````

### Evidence r66

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b09 · lines 492–494 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Instruction tuning
> ````

### Evidence r67

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b10 · lines 498–500 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Preference tuning
> ````

### Evidence r68

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b11 · lines 504–509 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> The LLM is initialized with
> random weights that are
> updated in the pretraining
> and post-training stages.
> ````

### Evidence r69

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b12 · lines 513–518 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> The LLM is trained on large
> amounts of text, with the
> objective of predicting the
> next token.
> ````

### Evidence r70

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b13 · lines 522–527 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> The pretrained LLM is “refined”
> or fine-tuned in the post-training
> stage to follow human instructions
> and adhere to human preferences.
> ````

### Evidence r71

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b14 · lines 531–536 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> Figure 1.3  Overview of a typical LLM training pipeline. The process begins with a model initialized with 
> random weights, followed by pretraining on large-scale text data to learn language patterns by predicting 
> the next token. Post-training then refines the model through instruction fine-tuning and preference fine-
> tuning, enabling the LLM to better follow human instructions and align with human preferences.
> ````

### Evidence r72

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · b15 · lines 540–546 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> ````text
> In the pretraining stage of a typical LLM training pipeline, LLMs are trained on mas­
> sive amounts of unlabeled text, often many terabytes of data or trillions of tokens, 
> including books, websites, research articles, and many other sources. The pretraining 
> objective for the LLM is to learn to predict the next word (that is, the next token) in 
> these texts.
> ````

### Evidence r73

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 30 · printed page 5 · visual evidence · lines 550–550 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|PDF page 30]]

> Page inventory records 0 embedded image placements and 19 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|View original page]]

### Evidence r76

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b03 · lines 567–571 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> A token is a small unit of text that a language model processes. A token can be a 
> full word, part of a word, or even punctuation, depending on how the text is split by a 
> tokenizer.
> ````

### Evidence r77

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b04 · lines 575–579 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> For example, the sentence “An LLM can be useful.” might be broken into tokens like 
> “An”, “ L”, “LM”, “ can”, “ be”, “ useful”, and “.” by a common tokenizer. These tokens 
> are then converted into numerical IDs that the model can ingest.
> ````

### Evidence r78

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b05 · lines 583–587 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> A tokenizer is not part of the LLM itself, but it is nonetheless a critical component of 
> the LLM text-processing and generation pipeline. We will see how tokenization works 
> in the next chapter.
> ````

### Evidence r79

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b06 · lines 591–599 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> LLMs become highly capable when they’re pretrained on massive datasets, which typ­
> ically involve several terabytes of text (equivalent to trillions of tokens). This training 
> requires thousands of GPUs running for many months and can cost millions of dollars. 
> Here, “capable” means that LLMs begin to generate text that closely resembles human 
> writing. To some extent, pretrained LLMs also begin to exhibit so-called emergent prop­
> erties, which means they can perform tasks that they were not explicitly trained to do, 
> including translation and code generation.
> ````

### Evidence r80

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b07 · lines 603–608 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> These pretrained models serve as base models for the post-training stage, which uses 
> two key techniques: supervised fine-tuning (often abbreviated as SFT in the literature and 
> also known as instruction tuning) and preference tuning to teach LLMs to respond to user 
> queries.
> ````

### Evidence r81

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b08 · lines 612–619 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> As shown in figure 1.4, instruction tuning improves an LLM’s capabilities for 
> personal-­assistance tasks such as question answering, summarizing, translating text, 
> and more. The preference-tuning stage then refines these capabilities. As the term 
> implies, preference tuning helps tailor responses to user preferences. Some readers 
> may be familiar with the term reinforcement learning with human feedback (RLHF), 
> which is a specific technique for implementing preference tuning.
> ````

### Evidence r82

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b09 · lines 623–629 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> In short, we can think of pretraining as “raw language prediction” (via next-token 
> prediction) that gives the LLM some basic properties and capabilities to produce 
> coherent texts. The post-training stage then improves the task understanding of LLMs 
> via instruction tuning and refines the LLM to create answers with preferred stylistic 
> choices via preference tuning.
> ````

### Evidence r83

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 31 · printed page 6 · b10 · lines 633–639 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|PDF page 31]]

> ````text
> It is worth noting that even an instruction-tuned model is not yet a “chatbot.” A 
> chat interface adds another layer that guides the model’s responses in an interac­
> tive, multi-turn setting. This typically involves a system prompt, conversation his­
> tory management, and other orchestration (an example of this is implemented in 
> appendix G).
> ````

### Evidence r86

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b02 · lines 655–658 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Prompt: Summarize the relationship
> between sleep and health.
> ````

### Evidence r87

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b03 · lines 662–664 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> User
> ````

### Evidence r88

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b04 · lines 668–670 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Pretrained LLM
> ````

### Evidence r89

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b05 · lines 674–681 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Sleep is an essential function that allows your body
> and mind to recharge, leaving you refreshed and alert
> when you wake up. Healthy sleep also helps the body
> remain healthy and stave off diseases. Without enough
> sleep, the brain cannot function properly, affecting
> concentration and memory.
> ````

### Evidence r90

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b06 · lines 685–690 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Factual and coherent,
> but not actually a
> summary. Feels like an
> excerpt from an article.
> ````

### Evidence r91

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b07 · lines 694–696 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Instruction-trained LLM
> ````

### Evidence r92

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b08 · lines 700–706 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Sleep plays a critical role in maintaining physical and
> mental health. Poor sleep is linked to problems like
> weakened immunity, weight gain, and impaired brain
> function, while good sleep supports memory, mood,
> and overall well-being.
> ````

### Evidence r93

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b09 · lines 710–714 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Concise and relevant and
> actually summarizes the
> relationship
> ````

### Evidence r94

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b10 · lines 718–720 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Preference-tuned LLM
> ````

### Evidence r95

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b11 · lines 724–726 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
>  
> ````

### Evidence r96

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b12 · lines 730–733 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Uses an engaging tone
> and helpful framing
> ````

### Evidence r97

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b13 · lines 737–743 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Sure!      Getting enough good-quality sleep is super
> important for your health. It helps your brain stay
> sharp, keeps your mood balanced, and even supports
> your immune system. On the flip side, not sleeping well
> can lead to stress, low energy, and trouble focusing.
> ````

### Evidence r98

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b14 · lines 747–753 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Figure 1.4  Example responses from a language model at different training stages. The prompt asks for a summary 
> of the relationship between sleep and health. The pretrained LLM produces a relevant but unfocused answer 
> without directly following the instructions. The instruction-tuned LLM generates a concise, accurate summary 
> aligned with the prompt. The preference-tuned LLM further improves the response by using a friendly tone and 
> engaging language, making the answer more relatable and user centered.
> ````

### Evidence r99

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b15 · lines 757–764 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> NOTE  These pretraining and post-training stages are covered in my book Build 
> a Large Language Model (From Scratch), published by Manning (http://mng.bz/
> orYv). The book you are reading now does not require detailed knowledge of 
> those stages. Here, we will load a model that has already undergone the expen­
> sive pretraining and post-training stages so that we can focus on the methodol­
> ogy specific to reasoning models. 
> ````

### Evidence r100

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b16 · lines 768–771 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> 1.3	
> Improving LLM reasoning with training and inference techniques
> ````

### Evidence r101

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · b17 · lines 775–781 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> ````text
> Reasoning, in the context of LLMs, entered the public eye with the announcement 
> of OpenAI’s o1 in ChatGPT on September 12, 2024. In the announcement arti­
> cle, OpenAI stated, “We’ve developed a new series of AI models designed to spend 
> more time thinking before they respond” (https://openai.com/index/introducing
> -openai-o1-preview/). Furthermore, OpenAI wrote, “These enhanced reasoning 
> ````

### Evidence r102

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 32 · printed page 7 · visual evidence · lines 785–785 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|PDF page 32]]

> Page inventory records 2 embedded image placements and 23 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|View original page]]

### Evidence r104

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b02 · lines 796–799 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> capabilities may be particularly useful if you’re tackling complex problems in science, 
> coding, math, and similar fields.”
> ````

### Evidence r105

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b03 · lines 803–811 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> A few months later, in January 2025, DeepSeek released the DeepSeek-R1 model 
> and technical report, which details training methods for developing reasoning mod­
> els (https://arxiv.org/abs/2501.12948). This made big waves because the company not 
> only made freely and openly available a model that competes with and exceeds the per­
> formance of the proprietary o1 model but they also shared a blueprint for training such 
> a model. In this book, we’ll look at how the methodologies used to develop reasoning 
> models work by implementing similar methods from scratch.
> ````

### Evidence r106

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b04 · lines 815–820 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> The different approaches to developing and improving an LLM’s reasoning capa­
> bilities can be grouped into three broad categories, as illustrated in figure 1.5. These 
> methods are typically applied to LLMs that have undergone the conventional pretrain­
> ing and post-training phases, including instruction and preference tuning.
> ````

### Evidence r107

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b05 · lines 824–827 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> The main stages in developing
> conventional LLMs
> ````

### Evidence r108

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b06 · lines 831–833 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> Post-training
> ````

### Evidence r109

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b07 · lines 837–840 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> Initial LLM
> Pretraining
> ````

### Evidence r110

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b08 · lines 844–846 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> Instruction tuning
> ````

### Evidence r111

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b09 · lines 850–852 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> Preference tuning
> ````

### Evidence r112

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b10 · lines 856–859 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> 1
> Inference-compute scaling
> ````

### Evidence r113

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b11 · lines 863–866 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> 2
> Reinforcement learning
> ````

### Evidence r114

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b12 · lines 870–873 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> Distillation
> 3
> ````

### Evidence r115

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b13 · lines 877–881 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> Three different methods
> for enhancing reasoning
> in LLMs
> ````

### Evidence r116

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b14 · lines 885–890 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> Figure 1.5  Three approaches are commonly used to improve reasoning capabilities in LLMs: inference-compute 
> scaling, reinforcement learning, and distillation. These methods are typically applied after the conventional training 
> stages (initial model training, pretraining, and post-training with instruction and preference tuning), but reasoning 
> techniques can also be applied to the pretrained base model.
> ````

### Evidence r117

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b15 · lines 894–896 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> We will examine these common approaches in more detail throughout the book:
> ````

### Evidence r118

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b16 · lines 900–902 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> ¡ Inference-time compute scaling (also often called inference-compute scaling, test-time 
> ````

### Evidence r119

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · b17 · lines 906–909 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> ````text
> scaling, and other variations) includes methods that improve the model’s rea­
> soning capabilities at inference time (when a user prompts the model) without 
> ````

### Evidence r120

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 33 · printed page 8 · visual evidence · lines 913–913 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|PDF page 33]]

> Page inventory records 0 embedded image placements and 26 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|View original page]]

### Evidence r122

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 34 · printed page 9 · b02 · lines 925–931 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|PDF page 34]]

> ````text
> training or modifying the underlying model weights. The core idea is to trade 
> increased computational resources for improved performance, making even 
> fixed models more capable through techniques such as chain-of-thought rea­
> soning and various sampling procedures. This will be the focus of chapters 4 
> and 5.
> ````

### Evidence r123

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 34 · printed page 9 · b03 · lines 935–937 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|PDF page 34]]

> ````text
> ¡ Reinforcement learning (RL) refers to training methods that improve a model’s rea­
> ````

### Evidence r124

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 34 · printed page 9 · b04 · lines 941–951 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|PDF page 34]]

> ````text
> soning capabilities by encouraging it to take actions that lead to high-reward sig­
> nals. These rewards can be broad, such as task success or heuristic scores, or they 
> can be narrowly defined and verifiable, such as correct answers in math problems 
> or coding tasks.
> Unlike inference-time compute scaling, which can improve reasoning perfor­
> mance without modifying the model, RL updates the model’s weights during 
> training. This enables the model to learn and refine reasoning strategies through 
> trial and error based on the feedback it receives from the environment. We will 
> explore RL in more detail in chapters 6 and 7.
> ````

### Evidence r125

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 34 · printed page 9 · b05 · lines 955–957 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|PDF page 34]]

> ````text
> ¡ Distillation involves transferring complex reasoning patterns learned by larger, 
> ````

### Evidence r126

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 34 · printed page 9 · b06 · lines 961–971 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|PDF page 34]]

> ````text
> more capable models into smaller or more efficient models. In the context 
> of LLMs, this typically means performing supervised fine-tuning (SFT) using 
> high-quality labeled instruction datasets generated by a larger, more capa­
> ble model. This technique is commonly referred to as knowledge distillation 
> or simply distillation in LLM literature. It’s important to note that this differs 
> slightly from traditional knowledge distillation in deep learning, where a 
> smaller (“student”) model typically learns from both the outputs and the log­
> its produced by a larger (“teacher”) model. This topic is discussed further in 
> chapter 8.
> ````

### Evidence r128

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 34 · printed page 9 · b08 · lines 981–988 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|PDF page 34]]

> ````text
> In the context of developing reasoning models, it is important to distinguish the rein­
> forcement learning (RL) approach from reinforcement learning with human feedback 
> (RLHF), which is used during preference tuning when developing a conventional LLM. 
> Both settings use the same underlying process (RL), but they differ primarily in how 
> the reward is obtained and validated (human judgments for RLHF versus automated 
> verifiers or environments for reasoning RL).
> ````

### Evidence r129

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 34 · printed page 9 · b09 · lines 992–1002 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|PDF page 34]]

> ````text
> RLHF incorporates explicit human evaluations or the rankings of model outputs as 
> reward signals, directly guiding the model toward human-preferred behaviors. In con­
> trast, RL in the context of reasoning models typically relies on automated or envi­
> ronment-based reward signals, which can be more objective but less aligned with 
> human preferences. For instance, RL in a reasoning-model development pipeline 
> might train a model to excel at mathematical proofs by providing explicit rewards 
> for correctness. By contrast, RLHF would involve human evaluators ranking various 
> responses to encourage outputs that align closely with human standards and subjec­
> tive preferences.
> ````

### Evidence r132

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b02 · lines 1017–1020 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> 1.4	
> Pattern matching vs. logical reasoning
> ````

### Evidence r133

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b03 · lines 1024–1030 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> During pretraining, LLMs are exposed to vast quantities of text and learn to predict 
> the next token by identifying and reproducing statistical associations in that data. This 
> process enables them to generate fluent and coherent text, but it is fundamentally 
> based on learned statistical regularities rather than explicit rules or guaranteed logical 
> inference.
> ````

### Evidence r134

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b04 · lines 1034–1040 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> LLMs respond to prompts by generating text continuations that are statistically 
> consistent with the patterns seen during training. This includes many premise-to-­
> conclusion patterns that can look like logical inference. The key difference is that the 
> model does not explicitly represent premises and apply formal rules but instead pre­
> dicts likely continuations from similar examples in its training data.
> ````

### Evidence r135

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b05 · lines 1044–1046 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> Consider the following example:
> ````

### Evidence r136

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b06 · lines 1050–1052 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> 	 The capital of Germany is…
> ````

### Evidence r137

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b07 · lines 1056–1058 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> 	 Berlin.
> ````

### Evidence r138

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b08 · lines 1062–1067 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> An LLM producing the answer “Berlin” is not logically deducing the answer. Instead, 
> it is recalling a strong statistical association learned from training data. This behavior 
> reflects what we refer to as pattern matching, which means that the model completes text 
> based on learned correlations and not by applying structured reasoning steps.
> ````

### Evidence r139

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b09 · lines 1071–1075 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> But what about tasks that go beyond pattern recognition, tasks where a correct 
> answer depends on drawing conclusions from given facts? This brings us to a different 
> kind of capability: logical reasoning.
> ````

### Evidence r140

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b10 · lines 1079–1083 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> Logical reasoning involves systematically coming up with conclusions using rules. 
> Unlike pattern matching, it depends on intermediate reasoning steps and the ability to 
> recognize contradictions or draw implications based on formal relationships.
> ````

### Evidence r141

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b11 · lines 1087–1089 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> Consider the following prompt as an example:
> ````

### Evidence r142

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b12 · lines 1093–1095 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> 	 All birds can fly. A penguin is a bird. Can a penguin fly?
> ````

### Evidence r143

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b13 · lines 1099–1101 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> There are two ways to evaluate this.
> ````

### Evidence r144

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b14 · lines 1105–1108 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> First, in a closed-world (prompt-only) setting, given the two premises (claims or 
> assumptions) in the prompt, the valid answer is “Yes, a penguin can fly.”
> ````

### Evidence r145

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b15 · lines 1112–1118 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> Second, in an open-world (with background knowledge) setting, if we allow knowledge 
> not included in the prompt (such as that penguins cannot fly), this external fact con­
> flicts with the conclusion derived from the premises, as shown in figure 1.6. A reasoning 
> system should notice the inconsistency and either ask for clarification or weaken the 
> first statement (for example, “Most birds can fly, with exceptions such as penguins.”). 
> ````

### Evidence r146

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · b16 · lines 1122–1127 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> ````text
> In contrast, a statistical (pattern-matching) LLM does not explicitly track contradic­
> tions but instead predicts based on learned text distributions. For instance, if informa­
> tion such as “All birds can fly” is strongly reinforced in the training data, the model may 
> confidently answer, “Yes, penguins can fly.”
> ````

### Evidence r147

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 35 · printed page 10 · visual evidence · lines 1131–1131 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|PDF page 35]]

> Page inventory records 3 embedded image placements and 0 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|View original page]]

### Evidence r149

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b02 · lines 1143–1145 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> Prompt: “All birds can fly. A penguin is a bird. Can a penguin fly?”
> ````

### Evidence r150

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b03 · lines 1149–1152 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> 1
> 2
> ````

### Evidence r151

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b04 · lines 1156–1159 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> Premise 1: All birds can fly
> Premise 2: A penguin is a bird
> ````

### Evidence r152

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b05 · lines 1163–1166 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> This is an established
> fact outside the premises.
> ````

### Evidence r153

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b06 · lines 1170–1173 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> 3
> 4
> ````

### Evidence r154

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b07 · lines 1177–1180 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> Inference: A penguin can fly
> Fact: A penguin cannot fly
> ````

### Evidence r155

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b08 · lines 1184–1186 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> 5
> ````

### Evidence r156

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b09 · lines 1190–1196 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> A conclusion reached
> from the premises
> The known fact contradicts
> the conclusion inferred
> from the premises.
> ````

### Evidence r157

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b10 · lines 1200–1202 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> Result: Contradiction
> ````

### Evidence r158

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b11 · lines 1206–1210 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> Figure 1.6  Contradictory premises lead to a logical inconsistency. From “All birds can fly” and “A 
> penguin is a bird,” we infer “A penguin can fly.” This conclusion conflicts with the established fact “A 
> penguin cannot fly,” which results in a contradiction.
> ````

### Evidence r159

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b12 · lines 1214–1217 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> In the next section, we’ll look at an example of how an LLM handles this “All birds can 
> fly...” prompt.
> ````

### Evidence r161

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b14 · lines 1227–1237 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> Why are explicit rule-based systems not more popular? Rule-based systems were 
> widely used in the ’80s and ’90s for medical diagnosis, legal decisions, and engi­
> neering. They are still used in critical domains (medicine, law, aerospace), which often 
> require explicit inference and transparent decision processes. They are hard to imple­
> ment because they largely rely on human-crafted heuristics. (Heuristics are simple 
> decision rules that give a good-enough answer quickly without guaranteeing an opti­
> mal one.) In contrast, deep neural networks, including LLMs, do not implement hand­
> written rules; they learn decision patterns from data and can be highly flexible when 
> trained at scale.
> ````

### Evidence r162

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b15 · lines 1241–1244 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> 1.5	
> Simulating reasoning without explicit rules
> ````

### Evidence r163

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b16 · lines 1248–1252 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> We saw how contradictory premises can lead to logical inconsistencies. A conventional 
> LLM does not explicitly track contradictions but generates responses based on learned 
> text distributions.
> ````

### Evidence r164

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · b17 · lines 1256–1260 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> ````text
> Figure 1.7 shows how a non-reasoning-enhanced LLM like GPT-4o in OpenAI’s 
> ChatGPT responds to the “All birds can fly...” prompt discussed in the previous section. 
> As you can see, GPT-4o appears to answer correctly even though it is not considered a 
> ````

### Evidence r165

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 36 · printed page 11 · visual evidence · lines 1264–1264 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|PDF page 36]]

> Page inventory records 0 embedded image placements and 32 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|View original page]]

### Evidence r167

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 37 · printed page 12 · b02 · lines 1275–1278 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|PDF page 37]]

> ````text
> reasoning model (unlike OpenAI’s other offerings, such as o1, o3, o4-mini, and the 
> more recent GPT-5, which have been explicitly developed with reasoning methodology).
> ````

### Evidence r168

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 37 · printed page 12 · b03 · lines 1282–1285 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|PDF page 37]]

> ````text
> Figure 1.7  An illustrative example of how a language model (GPT-4o in ChatGPT) appears to “reason” 
> about a contradictory premise
> ````

### Evidence r169

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 37 · printed page 12 · b04 · lines 1289–1293 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|PDF page 37]]

> ````text
> So how did the 4o model generate its answer? Does this mean GPT-4o explicitly rea­
> sons logically? No, not necessarily. At a minimum, GPT-4o is highly effective at simulat­
> ing logical reasoning in familiar contexts.
> ````

### Evidence r170

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 37 · printed page 12 · b05 · lines 1297–1308 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|PDF page 37]]

> ````text
> GPT-4o does not implement explicit contradiction checking; it instead generates 
> answers based on probability-weighted patterns. This approach works well enough if 
> the training data includes many instances that correct the contradiction (for example, 
> text like “penguins cannot fly”) so that the model learns a statistical association between 
> “penguins” and “not flying.” In other words, the model recognizes the contradiction 
> implicitly because it has frequently encountered this exact reasoning scenario during 
> training. This effect relies heavily on statistical associations built from extensive expo­
> sure to reasoning-like patterns in training data. So, even when a conventional LLM 
> seems to perform logical deduction, as shown in figure 1.7, it’s not executing explicit, 
> rule-based logic but instead leveraging patterns from its vast training data.
> ````

### Evidence r171

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 37 · printed page 12 · b06 · lines 1312–1316 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|PDF page 37]]

> ````text
> Still, GPT-4o’s success here is a good illustration of how powerful implicit pattern 
> matching can become when trained at a massive scale. These pattern-based reasoning 
> models usually struggle in a couple of scenarios:
> ````

### Evidence r172

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 37 · printed page 12 · visual evidence · lines 1320–1320 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|PDF page 37]]

> Page inventory records 1 embedded image placements and 0 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|View original page]]

### Evidence r174

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b02 · lines 1332–1334 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> ¡ When the logical scenario is novel (not previously encountered in training data)
> ````

### Evidence r175

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b03 · lines 1338–1340 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> ¡ When reasoning complexity is high, involving intricate, multistep logical 
> ````

### Evidence r176

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b04 · lines 1344–1346 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> relationships
> ````

### Evidence r177

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b05 · lines 1350–1352 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> Logical reasoning vs. reasoning models currently available today
> ````

### Evidence r178

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b06 · lines 1356–1365 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> Although GPT-4o is not officially labeled as a reasoning model, OpenAI offers several 
> dedicated reasoning models, including o1, o3, o4-mini, and GPT-5. Moreover, other 
> companies have been developing LLMs with explicit reasoning capabilities. As of this 
> writing, popular examples include Anthropic’s Claude 4, xAI’s Grok 4, Google’s Gemini 
> 2.5, DeepSeek’s R1, Alibaba’s Qwen3, and many more. The techniques employed by 
> these models are the focus of this book. As we’ll see, this happens without imple­
> menting a rule-based reasoning pipeline. Instead, the LLM will learn or improve its 
> reasoning capabilities through modified inference and training methodologies.
> ````

### Evidence r179

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b07 · lines 1369–1374 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> We might say that LLMs simulate logical reasoning through learned patterns. We can 
> improve this further with specific reasoning methods, including inference-compute 
> scaling and post-training strategies such as reinforcement learning, but the LLMs are 
> not explicitly executing any rule-based logic internally.
> ````

### Evidence r180

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b08 · lines 1378–1388 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> Moreover, LLMs exist on a spectrum. Even before the advent of dedicated reasoning 
> models such as OpenAI’s o1 and DeepSeek-R1, LLMs were capable of simulating rea­
> soning behavior. These models exhibited behaviors aligning with the chapter’s earlier 
> definition of reasoning in section 1.1, namely, generating intermediate steps before 
> producing a final answer. What we now explicitly label a “reasoning model” is essentially 
> a more refined version of this capability. These improved reasoning capabilities are 
> achieved by using specific inference-compute scaling techniques (discussed in chapters 
> 4 and 5) and targeted post-training methods, such as reinforcement learning (chapters 
> 6 and 7), designed to improve and reinforce reasoning-like behavior.
> ````

### Evidence r181

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b09 · lines 1392–1395 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> 1.6	
> Why build reasoning models from scratch?
> ````

### Evidence r182

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b10 · lines 1399–1404 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> Following the release of DeepSeek-R1 in January 2025, improving the reasoning abil­
> ities of LLMs has become one of the hottest topics in AI, and for good reason. Stron­
> ger reasoning skills allow LLMs to tackle more complex problems, making them more 
> capable across various tasks that users care about.
> ````

### Evidence r183

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b11 · lines 1408–1410 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> This shift is also reflected in a February 12, 2025, statement from OpenAI’s CEO:
> ````

### Evidence r184

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b12 · lines 1414–1419 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> We will next ship GPT-4.5, the model we called Orion internally, as our last non-
> chain-of-thought model. After that, a top goal for us is to unify o-series models and 
> GPT-series models by creating systems that can use all our tools, know when to think 
> for a long time or not, and generally be useful for a very wide range of tasks.
> ````

### Evidence r185

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 38 · printed page 13 · b13 · lines 1423–1426 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|PDF page 38]]

> ````text
> The preceding quote underlines the major shift among leading LLM providers toward 
> reasoning models. Here, “chain-of-thought” refers to a prompting technique that 
> ````

### Evidence r188

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b02 · lines 1441–1444 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> guides language models to reason step by step to improve their reasoning capabilities; 
> we’ll cover it in more detail in chapters 4 and 5.
> ````

### Evidence r189

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b03 · lines 1448–1459 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Also noteworthy is the mention of knowing “when to think for a long time or not.” 
> This hints at an important design consideration: reasoning is not always necessary or 
> desirable. For instance, reasoning models are designed for complex tasks such as solv­
> ing puzzles, advanced math problems, and challenging coding tasks. They are also 
> often useful in agent systems, especially for task decomposition, planning, and choos­
> ing which tools to use. They are not necessary for simpler tasks like summarization, 
> translation, or knowledge-based question answering. In fact, using reasoning models 
> for everything can be inefficient and expensive. For instance, they are typically more 
> expensive to use, more verbose, and sometimes more prone to errors due to “overthink­
> ing.” Here, the simple rule applies: use the right tool (or type of LLM) for the task.
> ````

### Evidence r190

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b04 · lines 1463–1470 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Reasoning models are often more expensive than non-reasoning models for two 
> reasons. First, they tend to produce longer outputs because they include intermediate 
> steps that explain how an answer is derived. As figure 1.8 illustrates, LLMs generate text 
> one token at a time, and each token requires a full forward pass. If a reasoning model’s 
> answer is twice as long, generation involves roughly twice as many forward passes, which 
> increases compute costs.
> ````

### Evidence r191

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b05 · lines 1474–1477 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> LLMs generate one token at a time; here
> the added token is “is”.
> ````

### Evidence r192

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b06 · lines 1481–1483 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> 4
> ````

### Evidence r193

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b07 · lines 1487–1491 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> 2
> 3
> 4
> ````

### Evidence r194

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b08 · lines 1495–1498 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> The capital of
> Germany is Berlin.
> ````

### Evidence r195

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b09 · lines 1502–1505 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> The capital of
> Germany is Berlin
> ````

### Evidence r196

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b10 · lines 1509–1512 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> The capital of
> Germany is
> ````

### Evidence r197

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b11 · lines 1516–1521 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Output
> from LLM
> Output
> from LLM
> ````

### Evidence r198

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b12 · lines 1525–1528 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Output
> from LLM
> ````

### Evidence r199

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b13 · lines 1532–1535 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> LLM
> LLM
> ````

### Evidence r200

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b14 · lines 1539–1541 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> LLM
> ````

### Evidence r201

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b15 · lines 1545–1547 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Input to
> ````

### Evidence r202

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b16 · lines 1551–1553 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Input to
> ````

### Evidence r203

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b17 · lines 1557–1559 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Input to
> ````

### Evidence r204

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b18 · lines 1563–1565 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> LLM
> ````

### Evidence r205

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b19 · lines 1569–1571 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> LLM
> ````

### Evidence r206

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b20 · lines 1575–1578 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> LLM
> 1
> ````

### Evidence r207

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b21 · lines 1582–1585 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> The capital of
> Germany
> ````

### Evidence r208

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b22 · lines 1589–1592 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> The input prompt
> provided to the LLM
> ````

### Evidence r209

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b23 · lines 1596–1599 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> The generated output is then passed to the
> LLM as input to generate the next token.
> ````

### Evidence r210

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · b24 · lines 1603–1609 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> ````text
> Figure 1.8  Token-by-token generation in an LLM. At each step, the LLM takes the full sequence 
> generated so far and predicts the next token, which may represent a word, subword, or punctuation 
> mark, depending on the tokenizer. The newly generated token is appended to the sequence and used as 
> input for the next step. This iterative decoding process is used in both standard language models and 
> reasoning-focused models.
> ````

### Evidence r211

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 39 · printed page 14 · visual evidence · lines 1613–1613 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|PDF page 39]]

> Page inventory records 0 embedded image placements and 26 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|View original page]]

### Evidence r213

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b02 · lines 1625–1630 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Second, many reasoning workflows require running the model several times for a 
> single task, such as to sample multiple candidate solutions, call tools, or run a veri­
> fier. These additional calls multiply the total number of tokens processed and further 
> increase cost beyond the single-call behavior shown in figure 1.8.
> ````

### Evidence r214

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b03 · lines 1634–1638 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> That’s exactly why it helps to implement these models and methods from scratch. It’s 
> one of the best ways to understand how they work. And if we understand how LLMs and 
> reasoning models work, we can better understand these tradeoffs.
> ````

### Evidence r215

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b04 · lines 1642–1645 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> 1.7	
> A road map to building reasoning models from scratch
> ````

### Evidence r216

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b05 · lines 1649–1656 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Now that we’ve discussed reasoning in LLMs from a bird’s-eye view, the subsequent 
> chapters will guide you through coding and applying reasoning methods from 
> scratch. At a high level, the road map is simple. We’ll start with a conventional LLM, 
> learn how to evaluate its reasoning behavior, and then explore two broad ways to 
> improve it: inference techniques and training techniques. Figure 1.9 illustrates the 
> main steps.
> ````

### Evidence r217

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b06 · lines 1660–1665 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Stage 3: Implement
> reasoning-enhancing
> techniques that do not
> require training the LLM.
> ````

### Evidence r218

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b07 · lines 1669–1673 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Stage 4: Implement
> techniques that improve
> reasoning via training.
> ````

### Evidence r219

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b08 · lines 1677–1681 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Stage 1: Load a
> pretrained LLM
> as a base model.
> ````

### Evidence r220

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b09 · lines 1685–1691 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Stage 2: Implement
> techniques to evaluate the
> performance of the LLMs
> with and without reasoning
> techniques.
> ````

### Evidence r221

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b10 · lines 1695–1697 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> 4
> ````

### Evidence r222

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b11 · lines 1701–1703 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> 2
> ````

### Evidence r223

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b12 · lines 1707–1709 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Evaluation
> ````

### Evidence r224

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b13 · lines 1713–1716 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Training
> techniques
> ````

### Evidence r225

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b14 · lines 1720–1722 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> 1
> ````

### Evidence r226

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b15 · lines 1726–1728 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> 3
> ````

### Evidence r227

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b16 · lines 1732–1734 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Conventional
> ````

### Evidence r228

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b17 · lines 1738–1740 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> LLM
> ````

### Evidence r229

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b18 · lines 1744–1747 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Inference
> techniques
> ````

### Evidence r230

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b19 · lines 1751–1753 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Reasoning
> ````

### Evidence r231

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b20 · lines 1757–1763 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> model
> LLM with better
> reasoning abilities
> Apply evaluation methods to
> LLMs in later stages as well.
> ````

### Evidence r232

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b21 · lines 1767–1771 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Figure 1.9  A high-level road map of what we’ll build in this book. We’ll start with a conventional LLM, 
> add evaluation methods so we can measure its progress, and then explore two broad families of reasoning 
> improvements: inference techniques and training techniques.
> ````

### Evidence r233

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b22 · lines 1775–1780 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Stage 1 is an explicit step in figure 1.9 because, in practice, reasoning methods are 
> usually applied to an existing base LLM rather than one trained from scratch. We’ll 
> begin with a conventional LLM that has already been pretrained, and we’ll treat it as 
> the baseline we want to improve.
> ````

### Evidence r234

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · b23 · lines 1784–1787 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> ````text
> Stage 2 implements the evaluation tools needed to tell whether a method actually 
> helps. That’s why stages 3 and 4 loop back to evaluation: after improving reasoning 
> ````

### Evidence r235

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 40 · printed page 15 · visual evidence · lines 1791–1791 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|PDF page 40]]

> Page inventory records 0 embedded image placements and 42 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|View original page]]

### Evidence r237

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b02 · lines 1802–1805 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> behavior through inference-time methods or additional training, we return to stage 2 
> to measure whether the change helped.
> ````

### Evidence r238

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b03 · lines 1809–1813 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Stage 3 improves reasoning behavior at inference time without changing the model 
> weights, while stage 4 improves the model itself through additional training, turning 
> the pretrained LLM into a dedicated reasoning model.
> ````

### Evidence r239

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b04 · lines 1817–1820 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Figure 1.10 provides more detail and summarizes the different substeps covered in 
> each chapter.
> ````

### Evidence r240

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b05 · lines 1824–1830 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Stage 1: We load the
> pretrained LLM and
> implement the text
> generation functions
> (chapter 2).
> ````

### Evidence r241

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b06 · lines 1834–1840 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Stage 2: We implement
> evaluation methods that we
> will use for evaluating the
> models throughout this book
> (chapter 3).
> ````

### Evidence r242

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b07 · lines 1844–1850 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Stage 3: We implement and
> apply reasoning-enhancing
> techniques that do not
> require training the LLM
> (chapters 4 and 5).
> ````

### Evidence r243

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b08 · lines 1854–1860 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Stage 4: We cover two
> main categories of training
> techniques to improve the
> reasoning capabilities of
> LLMs (chapters 6 to 8).
> ````

### Evidence r244

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b09 · lines 1864–1866 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> 4
> ````

### Evidence r245

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b10 · lines 1870–1872 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> 2
> ````

### Evidence r246

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b11 · lines 1876–1878 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Evaluation
> ````

### Evidence r247

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b12 · lines 1882–1885 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Training
> techniques
> ````

### Evidence r248

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b13 · lines 1889–1891 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> 1
> ````

### Evidence r249

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b14 · lines 1895–1897 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> 3
> ````

### Evidence r250

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b15 · lines 1901–1903 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Conventional
> ````

### Evidence r251

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b16 · lines 1907–1909 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> LLM
> ````

### Evidence r252

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b17 · lines 1913–1916 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Inference
> techniques
> ````

### Evidence r253

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b18 · lines 1920–1922 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Reinforcement
> ````

### Evidence r254

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b19 · lines 1926–1928 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Benchmark-based
> ````

### Evidence r255

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b20 · lines 1932–1934 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> learning
> ````

### Evidence r256

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b21 · lines 1938–1940 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> evaluation
> ````

### Evidence r257

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b22 · lines 1944–1946 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Loading pretrained
> ````

### Evidence r258

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b23 · lines 1950–1952 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> weights
> ````

### Evidence r259

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b24 · lines 1956–1959 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Advanced text
> generation and voting
> ````

### Evidence r260

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b25 · lines 1963–1965 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Judgment-based
> ````

### Evidence r261

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b26 · lines 1969–1971 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Distillation
> ````

### Evidence r262

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b27 · lines 1975–1977 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> evaluation
> ````

### Evidence r263

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b28 · lines 1981–1983 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Text generation
> ````

### Evidence r264

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b29 · lines 1987–1989 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Self-refinement
> ````

### Evidence r265

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · b30 · lines 1993–1997 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> ````text
> Figure 1.10  A detailed road map of the chapter-level substeps. After loading the base model, we’ll cover 
> benchmark-based and judgment-based evaluation, then inference-time methods such as advanced text generation, 
> voting, and self-refinement, and finally training-time methods based on reinforcement learning and distillation.
> ````

### Evidence r277

[[AI Engineer - Raw/Raschka — Reasoning Model — CH01 Understanding reasoning models|Source note]] · PDF page 41 · printed page 16 · visual evidence · lines 2068–2068 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|PDF page 41]]

> Page inventory records 0 embedded image placements and 42 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|View original page]]

<!-- kg-data
{
  "id": "raschka-reasoningbook-ch01",
  "raw": "Raschka — Reasoning Model — CH01 Understanding reasoning models.md",
  "title": "Raschka · Understanding reasoning models (PDF 26–42)",
  "source_kind": "book",
  "published": "2026",
  "pdf": {
    "path": "AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf",
    "sha256": "907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75",
    "first": 26,
    "last": 42
  },
  "entities": {
    "raschka-reasoningbook-ch01": [
      "Understanding reasoning models",
      "artifact",
      "The understanding reasoning models section in Raschka’s Build a Reasoning Model (From Scratch)."
    ],
    "raschka-reasoningbook-ch01-s1-1": [
      "Defining reasoning in the context of LLMs",
      "artifact",
      "Section 1.1 in Raschka’s reasoning model book."
    ],
    "raschka-reasoningbook-ch01-s1-2": [
      "Understanding the standard LLM training pipeline",
      "artifact",
      "Section 1.2 in Raschka’s reasoning model book."
    ],
    "raschka-reasoningbook-ch01-s1-3": [
      "Improving LLM reasoning with training and inference techniques",
      "artifact",
      "Section 1.3 in Raschka’s reasoning model book."
    ],
    "raschka-reasoningbook-ch01-s1-4": [
      "Pattern matching vs. logical reasoning",
      "artifact",
      "Section 1.4 in Raschka’s reasoning model book."
    ],
    "raschka-reasoningbook-ch01-s1-5": [
      "Simulating reasoning without explicit rules",
      "artifact",
      "Section 1.5 in Raschka’s reasoning model book."
    ],
    "raschka-reasoningbook-ch01-s1-6": [
      "Why build reasoning models from scratch?",
      "artifact",
      "Section 1.6 in Raschka’s reasoning model book."
    ],
    "raschka-reasoningbook-ch01-s1-7": [
      "A road map to building reasoning models from scratch",
      "artifact",
      "Section 1.7 in Raschka’s reasoning model book."
    ],
    "chain-of-thought": [
      "Chain-of-thought reasoning",
      "method",
      "Generate intermediate reasoning tokens or steps before a final answer."
    ],
    "llm-inference-time-scaling": [
      "Inference-time compute scaling",
      "method",
      "Spend additional inference resources to improve a fixed model’s answers."
    ],
    "llm-autoregressive-decoding": [
      "Autoregressive LLM decoding",
      "process",
      "Generate tokens sequentially conditioned on the previously available sequence."
    ],
    "llm-preference-tuning": [
      "Preference tuning",
      "method",
      "Refine a language model’s outputs to align with user preferences."
    ],
    "llm-pattern-matching": [
      "Statistical pattern matching in LLMs",
      "concept",
      "Generating plausible continuations based on statistical regularities learned from data."
    ],
    "formal-logical-reasoning": [
      "Formal logical reasoning",
      "method",
      "Deriving conclusions by applying explicit rules of inference to premises."
    ],
    "llm-reasoning-roadmap": [
      "Reasoning model development workflow",
      "process",
      "Load a pretrained baseline, construct evaluation, and iteratively apply inference-time or training-time reasoning methods."
    ],
    "reasoning-roadmap-base": [
      "Load and generate from a baseline model",
      "step",
      "Load pretrained parameters and implement text generation."
    ],
    "reasoning-roadmap-evaluate": [
      "Evaluate baseline or improved model",
      "step",
      "Measure reasoning quality using evaluation methods."
    ],
    "reasoning-roadmap-inference": [
      "Improve reasoning at inference time",
      "step",
      "Apply prompting, sampling, voting, or refinement to fixed model weights."
    ],
    "reasoning-roadmap-train": [
      "Improve reasoning by training",
      "step",
      "Update model parameters with reinforcement learning or distillation."
    ],
    "llm-tokenizer": [
      "LLM tokenizer",
      "implementation",
      "Encode text into token IDs and decode token IDs into text."
    ],
    "llm-training-pipeline": [
      "LLM training pipeline",
      "process",
      "Learn language from pretraining and refine behavior through instruction and preference tuning."
    ],
    "llm-rlhf": [
      "Reinforcement learning from human feedback",
      "method",
      "Train a model with reward signals based on human evaluations or preferences."
    ],
    "rl-verifiable-rewards": [
      "Reinforcement learning with verifiable rewards",
      "method",
      "Use automatically checkable outcomes as the reward signal for reinforcement learning."
    ],
    "llm-reasoning-cost": [
      "Reasoning inference compute cost",
      "metric",
      "Resources consumed by reasoning-token generation and additional model invocations."
    ],
    "raschka-contradictory-premises": [
      "Contradictory bird premise example",
      "experiment",
      "Illustrates how prompt-world logical implications can conflict with background facts."
    ]
  },
  "claims": [
    [
      "build-reasoning-model-book",
      "contains",
      "raschka-reasoningbook-ch01",
      "description",
      [
        "r01"
      ],
      {
        "section": "ch01"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "raschka-reasoningbook-ch01-s1-1",
      "description",
      [
        "r23"
      ],
      {
        "section": "1.1"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "raschka-reasoningbook-ch01-s1-2",
      "description",
      [
        "r61"
      ],
      {
        "section": "1.2"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "raschka-reasoningbook-ch01-s1-3",
      "description",
      [
        "r100"
      ],
      {
        "section": "1.3"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "raschka-reasoningbook-ch01-s1-4",
      "description",
      [
        "r132"
      ],
      {
        "section": "1.4"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "raschka-reasoningbook-ch01-s1-5",
      "description",
      [
        "r162"
      ],
      {
        "section": "1.5"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "raschka-reasoningbook-ch01-s1-6",
      "description",
      [
        "r181"
      ],
      {
        "section": "1.6"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "raschka-reasoningbook-ch01-s1-7",
      "description",
      [
        "r215"
      ],
      {
        "section": "1.7"
      }
    ],
    [
      "raschka-reasoningbook-ch01",
      "contains",
      "llm-reasoning-roadmap",
      "description",
      [
        "r215",
        "r216",
        "r239"
      ],
      {}
    ],
    [
      "reasoning-model",
      "uses",
      "chain-of-thought",
      "description",
      [
        "r24",
        "r25",
        "r26",
        "r31"
      ],
      {}
    ],
    [
      "reasoning-model",
      "has_value",
      {
        "value": "A reasoning-enhanced model generates intermediate solution steps before the final answer. The steps may be displayed or enclosed in <think> tags, and improve performance on some multistep tasks. The ability exists on a continuum and often aids agent planning, tool use and error recovery.",
        "datatype": "text"
      },
      "definition",
      [
        "r13",
        "r17",
        "r18",
        "r20",
        "r21",
        "r22",
        "r24",
        "r25",
        "r26",
        "r27",
        "r178",
        "r179",
        "r180"
      ],
      {}
    ],
    [
      "chain-of-thought",
      "has_value",
      {
        "value": "Figures 1.1 and 1.2 contrast a direct answer of eight apples with an intermediate computation: Alice starts with three and Bob five, the transfer leaves two and six, and their sum stays eight. Generated intermediate steps may or may not be visible.",
        "datatype": "text"
      },
      "illustration",
      [
        "r29",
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
        "r43",
        "r44",
        "r45",
        "r46",
        "r47",
        "r48",
        "r49",
        "r50",
        "r51",
        "r52",
        "r57"
      ],
      {
        "figures": "1.1–1.2"
      }
    ],
    [
      "llm-pattern-matching",
      "has_value",
      {
        "value": "LLMs predict statistically plausible next tokens, including familiar chains of inference. This mechanism can simulate deliberation and still generate invalid steps, especially for novel or long logical problems. Human and rule-based reasoning involve explicit manipulations and constraints; similarity of generated text to human reasoning is an open research question.",
        "datatype": "text"
      },
      "description",
      [
        "r53",
        "r54",
        "r56",
        "r59",
        "r60",
        "r133",
        "r134",
        "r138",
        "r139",
        "r146",
        "r169",
        "r170",
        "r171",
        "r174",
        "r175",
        "r176",
        "r177",
        "r178",
        "r179",
        "r180"
      ],
      {}
    ],
    [
      "formal-logical-reasoning",
      "has_value",
      {
        "value": "Logical conclusions follow from formal premises. Rule-based systems maintain explicit relations and can identify contradictory knowledge. Building and maintaining those rule sets requires manual effort.",
        "datatype": "text"
      },
      "description",
      [
        "r140",
        "r161"
      ],
      {}
    ],
    [
      "raschka-contradictory-premises",
      "compares",
      "formal-logical-reasoning",
      "description",
      [
        "r144",
        "r145",
        "r158"
      ],
      {}
    ],
    [
      "raschka-contradictory-premises",
      "compares",
      "llm-pattern-matching",
      "description",
      [
        "r146",
        "r164",
        "r168"
      ],
      {}
    ],
    [
      "raschka-contradictory-premises",
      "has_value",
      {
        "value": "Given universal bird flight and penguin membership, a closed-world deduction implies penguins fly; external knowledge of flightless penguins contradicts the premise. The book uses GPT-4o’s response as an example of implicit correction through learned patterns.",
        "datatype": "text"
      },
      "illustration",
      [
        "r141",
        "r142",
        "r143",
        "r144",
        "r145",
        "r146",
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
        "r165",
        "r163",
        "r164",
        "r167",
        "r168",
        "r169",
        "r170",
        "r171",
        "r172"
      ],
      {
        "figures": "1.6–1.7"
      }
    ],
    [
      "llm-training-pipeline",
      "has_part",
      "pretraining",
      "description",
      [
        "r63",
        "r69",
        "r71",
        "r72"
      ],
      {}
    ],
    [
      "llm-training-pipeline",
      "has_part",
      "lifecycle-model-post-training",
      "description",
      [
        "r63",
        "r70",
        "r71",
        "r80"
      ],
      {}
    ],
    [
      "lifecycle-model-post-training",
      "uses",
      "supervised-fine-tuning",
      "description",
      [
        "r80",
        "r81",
        "r82"
      ],
      {}
    ],
    [
      "lifecycle-model-post-training",
      "uses",
      "llm-preference-tuning",
      "description",
      [
        "r80",
        "r81",
        "r82"
      ],
      {}
    ],
    [
      "llm-training-pipeline",
      "has_value",
      {
        "value": "Initialize randomly, pretrain at next-token prediction scale, optionally continue on specialized mid-training data, and post-train for instruction adherence and preference alignment. Figure 1.4 illustrates an unfocused pretrained response becoming a concise requested summary and then a preference-aligned style. A chat interface adds system prompts and multi-turn context management.",
        "datatype": "text"
      },
      "description",
      [
        "r62",
        "r63",
        "r64",
        "r65",
        "r66",
        "r67",
        "r68",
        "r69",
        "r70",
        "r71",
        "r72",
        "r73",
        "r79",
        "r80",
        "r81",
        "r82",
        "r83",
        "r86",
        "r87",
        "r88",
        "r89",
        "r90",
        "r91",
        "r92",
        "r93",
        "r94",
        "r95",
        "r96",
        "r97",
        "r98",
        "r99",
        "r102"
      ],
      {
        "figures": "1.3–1.4"
      }
    ],
    [
      "llm-tokenizer",
      "has_value",
      {
        "value": "Tokens may be words, word fragments or punctuation. Encode them as numerical IDs for the language model, and decode IDs into text.",
        "datatype": "text"
      },
      "description",
      [
        "r76",
        "r77",
        "r78"
      ],
      {}
    ],
    [
      "reasoning-model",
      "uses",
      "llm-inference-time-scaling",
      "description",
      [
        "r106",
        "r116",
        "r118",
        "r119",
        "r122"
      ],
      {}
    ],
    [
      "reasoning-model",
      "uses",
      "reinforcement-learning",
      "description",
      [
        "r116",
        "r123",
        "r124"
      ],
      {}
    ],
    [
      "reasoning-model",
      "uses",
      "distillation",
      "description",
      [
        "r116",
        "r125",
        "r126"
      ],
      {}
    ],
    [
      "llm-inference-time-scaling",
      "has_value",
      {
        "value": "Increase inference compute through chain-of-thought generation, sampling, evaluation, or refinement while keeping weights fixed. Training methods modify weights instead. The book discusses how public reasoning models o1 and DeepSeek-R1 motivated this development, citing announcements dated September 12 2024 and January 2025.",
        "datatype": "text"
      },
      "description",
      [
        "r100",
        "r101",
        "r104",
        "r105",
        "r106",
        "r107",
        "r108",
        "r109",
        "r110",
        "r111",
        "r112",
        "r113",
        "r114",
        "r115",
        "r116",
        "r117",
        "r118",
        "r119",
        "r120",
        "r122",
        "r182",
        "r183",
        "r184",
        "r185"
      ],
      {
        "figure": "1.5",
        "scope": "Historical account in the textbook"
      }
    ],
    [
      "rl-verifiable-rewards",
      "subtype_of",
      "reinforcement-learning",
      "description",
      [
        "r123",
        "r124"
      ],
      {}
    ],
    [
      "rl-verifiable-rewards",
      "uses",
      "verifiable-reward-function",
      "description",
      [
        "r124",
        "r129"
      ],
      {}
    ],
    [
      "llm-rlhf",
      "subtype_of",
      "reinforcement-learning",
      "description",
      [
        "r128",
        "r129"
      ],
      {}
    ],
    [
      "llm-rlhf",
      "has_value",
      {
        "value": "Human feedback can mean rankings or judgments of responses for preference alignment; verifiable reasoning rewards can use outcomes such as answers or code execution to guide training.",
        "datatype": "text"
      },
      "description",
      [
        "r128",
        "r129"
      ],
      {}
    ],
    [
      "distillation",
      "uses",
      "supervised-fine-tuning",
      "description",
      [
        "r125",
        "r126"
      ],
      {}
    ],
    [
      "llm-reasoning-cost",
      "has_value",
      {
        "value": "More generated reasoning tokens require more sequential decoding forward passes. Multiple sampled solutions, model calls, tool calls and verification also consume compute. Complex problems can warrant the expense, while simple prompts can be handled by a shorter direct generation.",
        "datatype": "text"
      },
      "description",
      [
        "r188",
        "r189",
        "r190",
        "r191",
        "r192",
        "r193",
        "r194",
        "r195",
        "r196",
        "r197",
        "r198",
        "r199",
        "r200",
        "r201",
        "r202",
        "r203",
        "r204",
        "r205",
        "r206",
        "r207",
        "r208",
        "r209",
        "r210",
        "r211",
        "r213",
        "r214"
      ],
      {
        "figure": "1.8"
      }
    ],
    [
      "llm-autoregressive-decoding",
      "uses",
      "llm-tokenizer",
      "description",
      [
        "r210"
      ],
      {}
    ],
    [
      "llm-autoregressive-decoding",
      "has_value",
      {
        "value": "Repeatedly predict a new token conditioned on the input and previously generated tokens, append it and use the enlarged sequence for the next prediction.",
        "datatype": "text"
      },
      "description",
      [
        "r209",
        "r210"
      ],
      {}
    ],
    [
      "llm-reasoning-roadmap",
      "has_step",
      "reasoning-roadmap-base",
      "description",
      [
        "r233",
        "r240"
      ],
      {}
    ],
    [
      "llm-reasoning-roadmap",
      "has_step",
      "reasoning-roadmap-evaluate",
      "description",
      [
        "r234",
        "r241"
      ],
      {}
    ],
    [
      "llm-reasoning-roadmap",
      "has_step",
      "reasoning-roadmap-inference",
      "description",
      [
        "r217",
        "r242"
      ],
      {}
    ],
    [
      "llm-reasoning-roadmap",
      "has_step",
      "reasoning-roadmap-train",
      "description",
      [
        "r218",
        "r243"
      ],
      {}
    ],
    [
      "reasoning-roadmap-base",
      "precedes",
      "reasoning-roadmap-evaluate",
      "description",
      [
        "r232",
        "r233",
        "r234"
      ],
      {
        "workflow": "llm-reasoning-roadmap"
      }
    ],
    [
      "reasoning-roadmap-evaluate",
      "precedes",
      "reasoning-roadmap-inference",
      "description",
      [
        "r237",
        "r238",
        "r242"
      ],
      {
        "workflow": "llm-reasoning-roadmap"
      }
    ],
    [
      "reasoning-roadmap-evaluate",
      "precedes",
      "reasoning-roadmap-train",
      "description",
      [
        "r237",
        "r238",
        "r243"
      ],
      {
        "workflow": "llm-reasoning-roadmap"
      }
    ],
    [
      "reasoning-roadmap-inference",
      "repeats",
      "reasoning-roadmap-evaluate",
      "description",
      [
        "r234",
        "r237"
      ],
      {
        "workflow": "llm-reasoning-roadmap",
        "condition": "After applying a reasoning-enhancement technique, evaluate its effects."
      }
    ],
    [
      "reasoning-roadmap-train",
      "repeats",
      "reasoning-roadmap-evaluate",
      "description",
      [
        "r234",
        "r237"
      ],
      {
        "workflow": "llm-reasoning-roadmap",
        "condition": "After applying a reasoning-enhancement technique, evaluate its effects."
      }
    ],
    [
      "llm-reasoning-roadmap",
      "has_value",
      {
        "value": "The book starts with a pretrained model and generation functions, adds an answer verifier and benchmark, then applies chain-of-thought prompting, sampling and self-consistency, and confidence-guided iterative refinement. It moves to reinforcement learning and distillation with continued evaluation of improvement.",
        "datatype": "text"
      },
      "description",
      [
        "r216",
        "r217",
        "r218",
        "r219",
        "r220",
        "r221",
        "r222",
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
        "r233",
        "r234",
        "r235",
        "r237",
        "r238",
        "r239",
        "r240",
        "r241",
        "r242",
        "r243",
        "r244",
        "r245",
        "r246",
        "r247",
        "r248",
        "r249",
        "r250",
        "r251",
        "r252",
        "r253",
        "r254",
        "r255",
        "r256",
        "r257",
        "r258",
        "r259",
        "r260",
        "r261",
        "r262",
        "r263",
        "r264",
        "r265",
        "r277"
      ],
      {
        "figures": "1.9–1.10"
      }
    ],
    [
      "llm-pattern-matching",
      "has_value",
      {
        "value": "A completion of ‘The capital of Germany is…’ with Berlin illustrates recall of a learned association.",
        "datatype": "text"
      },
      "illustration",
      [
        "r135",
        "r136",
        "r137",
        "r138",
        "r147"
      ],
      {
        "scope": "Pattern-matching example"
      }
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r03": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r04": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r05": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r06": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r07": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r08": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r09": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r10": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r11": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r12": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r14": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r15": [
      "metadata",
      "Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved."
    ],
    "r16": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r19": [
      "metadata",
      "Author’s cross-reference to earlier architecture book and closing greeting."
    ],
    "r28": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r42": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r55": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r58": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r74": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r75": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r84": [
      "metadata",
      "Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved."
    ],
    "r85": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r103": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r121": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r127": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r130": [
      "metadata",
      "Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved."
    ],
    "r131": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r148": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r160": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r166": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r173": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r186": [
      "metadata",
      "Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved."
    ],
    "r187": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r212": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r236": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r266": [
      "metadata",
      "Author’s cross-reference to earlier architecture book and closing greeting."
    ],
    "r267": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r268": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r269": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r270": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r271": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r272": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r273": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r274": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r275": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r276": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r278": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r279": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r280": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r281": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r282": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r283": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r284": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r285": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r286": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r287": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r288": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
    ],
    "r289": [
      "restatement",
      "Chapter summary repeats the preceding training, reasoning and inference-time distinctions and workflow."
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
  "raw_sha256": "05ee99818b636112e8a3957832bbbaa77a36d230a1bf7b68537a82342d9e0b3d",
  "summary_sha256": "d40328a98c400a1027ca5099027db411cf2b053920689e3a48d190541e6e43f4"
}
-->
