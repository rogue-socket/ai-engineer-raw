---
type: kg-source
kg_id: raschka-reasoningbook-appe
document_key: "pdf:907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75"
raw_sha256: f963b42e24a96198bf49ed04c4ceaebee197c7ff729c4a096395983de7e7a949
summary_sha256: 632dfbb83ca24ea16910aa51d76bbd2d66d124dcd332b7877d1ce90bf5df7b12
source_kind: book
tags: ["kg/source", "source/book", "topic/reasoning-models", "topic/model-serving"]
source_url: null
published: "2026"
---
# Raschka · Batching and throughput-oriented execution (PDF 390–401)

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Raw note]] · [[AI Engineer - Structured/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Structured note]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF pages 390–401]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/build-reasoning-model-book|Build a Reasoning Model (From Scratch)]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] · description · section = appe · [[#Evidence r01|r01]] [[#Evidence r02|r02]] ^a-b7f43539f335
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-1|Listing E.1 — Single-example generation]] · description · listing = E.1 · [[#Evidence r47|r47]] ^a-ba5a4ffaaad4
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-2|Listing E.2 — shows the corresponding batched version. The overall workflow is similar, but now we switch to reasoning_from_scratch.qwen3_batche]] · description · listing = E.2 · [[#Evidence r57|r57]] ^a-be03ac226d72
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-3|Listing E.3 — Downloading the single-example evaluation script]] · description · listing = E.3 · [[#Evidence r175|r175]] ^a-e49beefccb90
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-4|Listing E.4 — Downloading the evaluation script with batch support]] · description · listing = E.4 · [[#Evidence r182|r182]] ^a-350e0585cb95
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-5|Listing E.5 — Downloading self-consistency sampling with batch support]] · description · listing = E.5 · [[#Evidence r194|r194]] ^a-19eb5b844533
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-6|Listing E.6 — Downloading the RLVR script with batch support]] · description · listing = E.6 · [[#Evidence r204|r204]] ^a-a3aa92d22397
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appe|Batching and throughput-oriented execution]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-7|Listing E.7 — Downloading the distillation script with batch support]] · description · listing = E.7 · [[#Evidence r214|r214]] ^a-4d1d0528b738
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-padding-mask|Padding-aware attention mask]] · description · [[#Evidence r40|r40]] [[#Evidence r147|r147]] [[#Evidence r174|r174]] ^a-b550cbc70ce8
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-batched|Qwen3 padding-aware batched model]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] · description · [[#Evidence r45|r45]] [[#Evidence r57|r57]] ^a-87ca90df2609
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] **has value** Single-example generation favors simplicity, debugability and latency, while batching improves aggregate throughput by running rows in parallel, subject to available memory and hardware utilization. Tokenize prompts, left-pad to common length, use rectangular tensor with padding-aware execution, then decode each row through first EOS. Example problems 2+2? and 3+3=6? produce 4 and 6. · description · listings = E.1–E.2 · figure = E.1 · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] ^a-bbb6d0629aa1
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batch-early-stop|Early-stop batched generation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-eos-token|End-of-sequence token]] · description · [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r71|r71]] [[#Evidence r118|r118]] ^a-5114b3849414
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batch-early-stop|Early-stop batched generation]] **has value** Regular generate_text_basic_batched_cache forces completed rows to generate EOS until all finish, then truncates extra results. The _stop variant removes completed rows from the active batch and reduces unnecessary decoding work; conceptually the three strategies are sequential, fixed batch and shrinking active batch. · description · figure = E.2 · [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r122|r122]] ^a-70a69364c5fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-padding-mask|Padding-aware attention mask]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-causal-mask|Causal attention mask]] · description · [[#Evidence r146|r146]] [[#Evidence r148|r148]] [[#Evidence r174|r174]] ^a-0d2e408fb1db
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-padding-mask|Padding-aware attention mask]] **has value** For single example 2+2? input IDs [17,10,17,30], use upper-triangular future-token mask. In a mixed-length batch, left-pad shorter row, track positions in attn_mask (True = padding in code), combine with causal mask so real tokens cannot attend to padding. Figure E.4 shows a six-position row with two padded positions and an ordinary causal mask for a full-length row. · description · figures = E.3–E.4 · [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r152|r152]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r179|r179]] ^a-ec3375662fa4
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-evaluate-math500-stream|evaluate_math500_stream]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] · description · variant = evaluate_math500_batched.py · [[#Evidence r175|r175]] [[#Evidence r182|r182]] [[#Evidence r185|r185]] ^a-ceb2725bbe83
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-batched|Qwen3 padding-aware batched model]] **has value** Batched evaluator supports unrelated problem lengths (e.g., --batch_size 64). Self-consistency repeats a single prompt num_samples times (no padding) and uses temperature/top-p diversity; GRPO similarly batches rollouts for one prompt, e.g., 8 rollouts at batch size 4. Self-refinement has sequential dependence across critique iterations. Distillation needs padded mixed-length examples with answer-only loss masking, e.g., batch size 32 if memory permits. Companion scripts are provided for all these workloads. · description · listings = E.3–E.7 · [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] ^a-2b125c89a617
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-batch-performance|Batched versus sequential runtime comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-batched-inference|Batched LLM inference]] · description · [[#Evidence r224|r224]] [[#Evidence r231|r231]] [[#Evidence r240|r240]] ^a-9512bd971dc8
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-batch-performance|Batched versus sequential runtime comparison]] **has value** Table E.1 reports RAM and H100 runtime and DGX Spark runtime (minutes) in that order: evaluate single (1.8 GB,90 min,174 min), batch64 (23.39 GB,16,108); self-consistency single (1.79 GB,252,340), batch3 (2.45 GB,129,243); GRPO single (43.35 GB,68,63), batch4 (44.91 GB,19,23); distill single (8.29 GB,10,32), batch4 (8.34 GB,9,28). The book observes throughput gains with greater RAM and smaller gains on distillation in this comparison. · reported · table = E.1 · [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] ^a-cbf392455830
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-e-2|Listing E.2 — shows the corresponding batched version. The overall workflow is similar, but now we switch to reasoning_from_scratch.qwen3_batche]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-batched|Qwen3 padding-aware batched model]] · description · scope = Printed implementation or calculation in the listing. · [[#Evidence r58|r58]] [[#Evidence r60|r60]] [[#Evidence r64|r64]] ^a-2341df23964d

## Coverage

- r01 · Raw 5–8 · PDF page 390 · printed page 365 · b01 · [[#Evidence r01|evidence]] for [[#^a-b7f43539f335|a-b7f43539f335]]
- r02 · Raw 12–14 · PDF page 390 · printed page 365 · b02 · [[#Evidence r02|evidence]] for [[#^a-b7f43539f335|a-b7f43539f335]]
- r03 · Raw 18–25 · PDF page 390 · printed page 365 · b03 · [[#Evidence r03|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r04 · Raw 29–35 · PDF page 390 · printed page 365 · b04 · [[#Evidence r04|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r05 · Raw 39–42 · PDF page 390 · printed page 365 · b05 · [[#Evidence r05|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r06 · Raw 46–49 · PDF page 390 · printed page 365 · b06 · [[#Evidence r06|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r07 · Raw 53–56 · PDF page 390 · printed page 365 · b07 · [[#Evidence r07|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r08 · Raw 60–62 · PDF page 390 · printed page 365 · b08 · [[#Evidence r08|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r09 · Raw 66–68 · PDF page 390 · printed page 365 · b09 · [[#Evidence r09|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r10 · Raw 72–75 · PDF page 390 · printed page 365 · b10 · [[#Evidence r10|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r11 · Raw 79–81 · PDF page 390 · printed page 365 · b11 · [[#Evidence r11|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r12 · Raw 85–85 · PDF page 390 · printed page 365 · visual evidence · [[#Evidence r12|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r13 · Raw 89–92 · PDF page 391 · printed page 366 · b01 · navigation · Running header or printed page number at the page margin.
- r14 · Raw 96–98 · PDF page 391 · printed page 366 · b02 · [[#Evidence r14|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r15 · Raw 102–104 · PDF page 391 · printed page 366 · b03 · [[#Evidence r15|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r16 · Raw 108–110 · PDF page 391 · printed page 366 · b04 · [[#Evidence r16|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r17 · Raw 114–116 · PDF page 391 · printed page 366 · b05 · [[#Evidence r17|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r18 · Raw 120–124 · PDF page 391 · printed page 366 · b06 · [[#Evidence r18|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r19 · Raw 128–130 · PDF page 391 · printed page 366 · b07 · [[#Evidence r19|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r20 · Raw 134–136 · PDF page 391 · printed page 366 · b08 · [[#Evidence r20|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r21 · Raw 140–142 · PDF page 391 · printed page 366 · b09 · [[#Evidence r21|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r22 · Raw 146–148 · PDF page 391 · printed page 366 · b10 · [[#Evidence r22|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r23 · Raw 152–154 · PDF page 391 · printed page 366 · b11 · [[#Evidence r23|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r24 · Raw 158–161 · PDF page 391 · printed page 366 · b12 · [[#Evidence r24|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r25 · Raw 165–167 · PDF page 391 · printed page 366 · b13 · [[#Evidence r25|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r26 · Raw 171–173 · PDF page 391 · printed page 366 · b14 · [[#Evidence r26|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r27 · Raw 177–180 · PDF page 391 · printed page 366 · b15 · [[#Evidence r27|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r28 · Raw 184–187 · PDF page 391 · printed page 366 · b16 · [[#Evidence r28|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r29 · Raw 191–193 · PDF page 391 · printed page 366 · b17 · [[#Evidence r29|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r30 · Raw 197–201 · PDF page 391 · printed page 366 · b18 · [[#Evidence r30|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r31 · Raw 205–209 · PDF page 391 · printed page 366 · b19 · [[#Evidence r31|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r32 · Raw 213–217 · PDF page 391 · printed page 366 · b20 · [[#Evidence r32|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r33 · Raw 221–226 · PDF page 391 · printed page 366 · b21 · [[#Evidence r33|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r34 · Raw 230–235 · PDF page 391 · printed page 366 · b22 · [[#Evidence r34|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r35 · Raw 239–241 · PDF page 391 · printed page 366 · b23 · [[#Evidence r35|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r36 · Raw 245–248 · PDF page 391 · printed page 366 · b24 · [[#Evidence r36|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r37 · Raw 252–256 · PDF page 391 · printed page 366 · b25 · [[#Evidence r37|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r38 · Raw 260–260 · PDF page 391 · printed page 366 · visual evidence · [[#Evidence r38|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r39 · Raw 264–268 · PDF page 392 · printed page 367 · b01 · navigation · Running header or printed page number at the page margin.
- r40 · Raw 272–275 · PDF page 392 · printed page 367 · b02 · [[#Evidence r40|evidence]] for [[#^a-b550cbc70ce8|a-b550cbc70ce8]] [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r41 · Raw 279–283 · PDF page 392 · printed page 367 · b03 · [[#Evidence r41|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r42 · Raw 287–290 · PDF page 392 · printed page 367 · b04 · [[#Evidence r42|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r43 · Raw 294–297 · PDF page 392 · printed page 367 · b05 · [[#Evidence r43|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r44 · Raw 301–304 · PDF page 392 · printed page 367 · b06 · [[#Evidence r44|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r45 · Raw 308–313 · PDF page 392 · printed page 367 · b07 · [[#Evidence r45|evidence]] for [[#^a-87ca90df2609|a-87ca90df2609]] [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r46 · Raw 317–321 · PDF page 392 · printed page 367 · b08 · [[#Evidence r46|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r47 · Raw 325–327 · PDF page 392 · printed page 367 · b09 · [[#Evidence r47|evidence]] for [[#^a-ba5a4ffaaad4|a-ba5a4ffaaad4]] [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r48 · Raw 331–334 · PDF page 392 · printed page 367 · b10 · [[#Evidence r48|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r49 · Raw 338–367 · PDF page 392 · printed page 367 · b11 · [[#Evidence r49|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r50 · Raw 371–371 · PDF page 392 · printed page 367 · visual evidence · [[#Evidence r50|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r51 · Raw 375–378 · PDF page 393 · printed page 368 · b01 · navigation · Running header or printed page number at the page margin.
- r52 · Raw 382–384 · PDF page 393 · printed page 368 · b02 · [[#Evidence r52|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r53 · Raw 388–397 · PDF page 393 · printed page 368 · b03 · [[#Evidence r53|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r54 · Raw 401–403 · PDF page 393 · printed page 368 · b04 · [[#Evidence r54|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r55 · Raw 407–410 · PDF page 393 · printed page 368 · b05 · [[#Evidence r55|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r56 · Raw 414–419 · PDF page 393 · printed page 368 · b06 · [[#Evidence r56|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r57 · Raw 423–427 · PDF page 393 · printed page 368 · b07 · [[#Evidence r57|evidence]] for [[#^a-be03ac226d72|a-be03ac226d72]] [[#^a-87ca90df2609|a-87ca90df2609]] [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r58 · Raw 431–433 · PDF page 393 · printed page 368 · b08 · [[#Evidence r58|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]] [[#^a-2341df23964d|a-2341df23964d]]
- r59 · Raw 437–440 · PDF page 393 · printed page 368 · b09 · [[#Evidence r59|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r60 · Raw 444–472 · PDF page 393 · printed page 368 · b10 · [[#Evidence r60|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]] [[#^a-2341df23964d|a-2341df23964d]]
- r61 · Raw 476–476 · PDF page 393 · printed page 368 · visual evidence · [[#Evidence r61|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r62 · Raw 480–484 · PDF page 394 · printed page 369 · b01 · navigation · Running header or printed page number at the page margin.
- r63 · Raw 488–491 · PDF page 394 · printed page 369 · b02 · [[#Evidence r63|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r64 · Raw 495–505 · PDF page 394 · printed page 369 · b03 · [[#Evidence r64|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]] [[#^a-2341df23964d|a-2341df23964d]]
- r65 · Raw 509–511 · PDF page 394 · printed page 369 · b04 · [[#Evidence r65|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r66 · Raw 515–518 · PDF page 394 · printed page 369 · b05 · [[#Evidence r66|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r67 · Raw 522–527 · PDF page 394 · printed page 369 · b06 · [[#Evidence r67|evidence]] for [[#^a-bbb6d0629aa1|a-bbb6d0629aa1]]
- r68 · Raw 531–533 · PDF page 394 · printed page 369 · b07 · [[#Evidence r68|evidence]] for [[#^a-5114b3849414|a-5114b3849414]] [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r69 · Raw 537–540 · PDF page 394 · printed page 369 · b08 · [[#Evidence r69|evidence]] for [[#^a-5114b3849414|a-5114b3849414]] [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r70 · Raw 544–547 · PDF page 394 · printed page 369 · b09 · [[#Evidence r70|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r71 · Raw 551–558 · PDF page 394 · printed page 369 · b10 · [[#Evidence r71|evidence]] for [[#^a-5114b3849414|a-5114b3849414]] [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r72 · Raw 562–565 · PDF page 394 · printed page 369 · b11 · [[#Evidence r72|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r73 · Raw 569–572 · PDF page 394 · printed page 369 · b12 · [[#Evidence r73|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r74 · Raw 576–579 · PDF page 394 · printed page 369 · b13 · [[#Evidence r74|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r75 · Raw 583–585 · PDF page 394 · printed page 369 · b14 · [[#Evidence r75|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r76 · Raw 589–596 · PDF page 394 · printed page 369 · b15 · [[#Evidence r76|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r77 · Raw 600–600 · PDF page 394 · printed page 369 · visual evidence · metadata · Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved.
- r78 · Raw 604–607 · PDF page 395 · printed page 370 · b01 · navigation · Running header or printed page number at the page margin.
- r79 · Raw 611–614 · PDF page 395 · printed page 370 · b02 · [[#Evidence r79|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r80 · Raw 618–623 · PDF page 395 · printed page 370 · b03 · [[#Evidence r80|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r81 · Raw 627–629 · PDF page 395 · printed page 370 · b04 · [[#Evidence r81|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r82 · Raw 633–639 · PDF page 395 · printed page 370 · b05 · [[#Evidence r82|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r83 · Raw 643–647 · PDF page 395 · printed page 370 · b06 · [[#Evidence r83|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r84 · Raw 651–656 · PDF page 395 · printed page 370 · b07 · [[#Evidence r84|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r85 · Raw 660–662 · PDF page 395 · printed page 370 · b08 · [[#Evidence r85|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r86 · Raw 666–668 · PDF page 395 · printed page 370 · b09 · [[#Evidence r86|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r87 · Raw 672–674 · PDF page 395 · printed page 370 · b10 · [[#Evidence r87|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r88 · Raw 678–680 · PDF page 395 · printed page 370 · b11 · [[#Evidence r88|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r89 · Raw 684–686 · PDF page 395 · printed page 370 · b12 · [[#Evidence r89|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r90 · Raw 690–692 · PDF page 395 · printed page 370 · b13 · [[#Evidence r90|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r91 · Raw 696–698 · PDF page 395 · printed page 370 · b14 · [[#Evidence r91|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r92 · Raw 702–704 · PDF page 395 · printed page 370 · b15 · [[#Evidence r92|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r93 · Raw 708–710 · PDF page 395 · printed page 370 · b16 · [[#Evidence r93|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r94 · Raw 714–716 · PDF page 395 · printed page 370 · b17 · [[#Evidence r94|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r95 · Raw 720–722 · PDF page 395 · printed page 370 · b18 · [[#Evidence r95|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r96 · Raw 726–728 · PDF page 395 · printed page 370 · b19 · [[#Evidence r96|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r97 · Raw 732–734 · PDF page 395 · printed page 370 · b20 · [[#Evidence r97|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r98 · Raw 738–740 · PDF page 395 · printed page 370 · b21 · [[#Evidence r98|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r99 · Raw 744–746 · PDF page 395 · printed page 370 · b22 · [[#Evidence r99|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r100 · Raw 750–752 · PDF page 395 · printed page 370 · b23 · [[#Evidence r100|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r101 · Raw 756–758 · PDF page 395 · printed page 370 · b24 · [[#Evidence r101|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r102 · Raw 762–764 · PDF page 395 · printed page 370 · b25 · [[#Evidence r102|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r103 · Raw 768–772 · PDF page 395 · printed page 370 · b26 · [[#Evidence r103|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r104 · Raw 776–781 · PDF page 395 · printed page 370 · b27 · [[#Evidence r104|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r105 · Raw 785–787 · PDF page 395 · printed page 370 · b28 · [[#Evidence r105|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r106 · Raw 791–793 · PDF page 395 · printed page 370 · b29 · [[#Evidence r106|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r107 · Raw 797–799 · PDF page 395 · printed page 370 · b30 · [[#Evidence r107|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r108 · Raw 803–805 · PDF page 395 · printed page 370 · b31 · [[#Evidence r108|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r109 · Raw 809–811 · PDF page 395 · printed page 370 · b32 · [[#Evidence r109|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r110 · Raw 815–817 · PDF page 395 · printed page 370 · b33 · [[#Evidence r110|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r111 · Raw 821–823 · PDF page 395 · printed page 370 · b34 · [[#Evidence r111|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r112 · Raw 827–829 · PDF page 395 · printed page 370 · b35 · [[#Evidence r112|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r113 · Raw 833–835 · PDF page 395 · printed page 370 · b36 · [[#Evidence r113|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r114 · Raw 839–841 · PDF page 395 · printed page 370 · b37 · [[#Evidence r114|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r115 · Raw 845–847 · PDF page 395 · printed page 370 · b38 · [[#Evidence r115|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r116 · Raw 851–853 · PDF page 395 · printed page 370 · b39 · [[#Evidence r116|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r117 · Raw 857–859 · PDF page 395 · printed page 370 · b40 · [[#Evidence r117|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r118 · Raw 863–867 · PDF page 395 · printed page 370 · b41 · [[#Evidence r118|evidence]] for [[#^a-5114b3849414|a-5114b3849414]] [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r119 · Raw 871–877 · PDF page 395 · printed page 370 · b42 · [[#Evidence r119|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r120 · Raw 881–884 · PDF page 395 · printed page 370 · b43 · [[#Evidence r120|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r121 · Raw 888–890 · PDF page 395 · printed page 370 · b44 · [[#Evidence r121|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r122 · Raw 894–894 · PDF page 395 · printed page 370 · visual evidence · [[#Evidence r122|evidence]] for [[#^a-70a69364c5fa|a-70a69364c5fa]]
- r123 · Raw 898–902 · PDF page 396 · printed page 371 · b01 · navigation · Running header or printed page number at the page margin.
- r124 · Raw 906–909 · PDF page 396 · printed page 371 · b02 · [[#Evidence r124|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r125 · Raw 913–915 · PDF page 396 · printed page 371 · b03 · [[#Evidence r125|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r126 · Raw 919–921 · PDF page 396 · printed page 371 · b04 · [[#Evidence r126|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r127 · Raw 925–929 · PDF page 396 · printed page 371 · b05 · [[#Evidence r127|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r128 · Raw 933–935 · PDF page 396 · printed page 371 · b06 · [[#Evidence r128|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r129 · Raw 939–941 · PDF page 396 · printed page 371 · b07 · [[#Evidence r129|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r130 · Raw 945–947 · PDF page 396 · printed page 371 · b08 · [[#Evidence r130|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r131 · Raw 951–953 · PDF page 396 · printed page 371 · b09 · [[#Evidence r131|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r132 · Raw 957–962 · PDF page 396 · printed page 371 · b10 · [[#Evidence r132|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r133 · Raw 966–968 · PDF page 396 · printed page 371 · b11 · [[#Evidence r133|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r134 · Raw 972–974 · PDF page 396 · printed page 371 · b12 · [[#Evidence r134|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r135 · Raw 978–983 · PDF page 396 · printed page 371 · b13 · [[#Evidence r135|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r136 · Raw 987–989 · PDF page 396 · printed page 371 · b14 · [[#Evidence r136|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r137 · Raw 993–995 · PDF page 396 · printed page 371 · b15 · [[#Evidence r137|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r138 · Raw 999–1004 · PDF page 396 · printed page 371 · b16 · [[#Evidence r138|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r139 · Raw 1008–1013 · PDF page 396 · printed page 371 · b17 · [[#Evidence r139|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r140 · Raw 1017–1019 · PDF page 396 · printed page 371 · b18 · [[#Evidence r140|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r141 · Raw 1023–1028 · PDF page 396 · printed page 371 · b19 · [[#Evidence r141|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r142 · Raw 1032–1034 · PDF page 396 · printed page 371 · b20 · [[#Evidence r142|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r143 · Raw 1038–1045 · PDF page 396 · printed page 371 · b21 · [[#Evidence r143|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r144 · Raw 1049–1052 · PDF page 396 · printed page 371 · b22 · [[#Evidence r144|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r145 · Raw 1056–1060 · PDF page 396 · printed page 371 · b23 · [[#Evidence r145|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r146 · Raw 1064–1067 · PDF page 396 · printed page 371 · b24 · [[#Evidence r146|evidence]] for [[#^a-0d2e408fb1db|a-0d2e408fb1db]] [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r147 · Raw 1071–1074 · PDF page 396 · printed page 371 · b25 · [[#Evidence r147|evidence]] for [[#^a-b550cbc70ce8|a-b550cbc70ce8]] [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r148 · Raw 1078–1085 · PDF page 396 · printed page 371 · b26 · [[#Evidence r148|evidence]] for [[#^a-0d2e408fb1db|a-0d2e408fb1db]] [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r149 · Raw 1089–1092 · PDF page 396 · printed page 371 · b27 · [[#Evidence r149|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r150 · Raw 1096–1099 · PDF page 396 · printed page 371 · b28 · [[#Evidence r150|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r151 · Raw 1103–1107 · PDF page 396 · printed page 371 · b29 · [[#Evidence r151|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r152 · Raw 1111–1111 · PDF page 396 · printed page 371 · visual evidence · [[#Evidence r152|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r153 · Raw 1115–1118 · PDF page 397 · printed page 372 · b01 · navigation · Running header or printed page number at the page margin.
- r154 · Raw 1122–1124 · PDF page 397 · printed page 372 · b02 · [[#Evidence r154|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r155 · Raw 1128–1130 · PDF page 397 · printed page 372 · b03 · [[#Evidence r155|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r156 · Raw 1134–1138 · PDF page 397 · printed page 372 · b04 · [[#Evidence r156|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r157 · Raw 1142–1147 · PDF page 397 · printed page 372 · b05 · [[#Evidence r157|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r158 · Raw 1151–1153 · PDF page 397 · printed page 372 · b06 · [[#Evidence r158|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r159 · Raw 1157–1159 · PDF page 397 · printed page 372 · b07 · [[#Evidence r159|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r160 · Raw 1163–1168 · PDF page 397 · printed page 372 · b08 · [[#Evidence r160|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r161 · Raw 1172–1174 · PDF page 397 · printed page 372 · b09 · [[#Evidence r161|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r162 · Raw 1178–1182 · PDF page 397 · printed page 372 · b10 · [[#Evidence r162|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r163 · Raw 1186–1194 · PDF page 397 · printed page 372 · b11 · [[#Evidence r163|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r164 · Raw 1198–1202 · PDF page 397 · printed page 372 · b12 · [[#Evidence r164|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r165 · Raw 1206–1210 · PDF page 397 · printed page 372 · b13 · [[#Evidence r165|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r166 · Raw 1214–1223 · PDF page 397 · printed page 372 · b14 · [[#Evidence r166|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r167 · Raw 1227–1232 · PDF page 397 · printed page 372 · b15 · [[#Evidence r167|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r168 · Raw 1236–1238 · PDF page 397 · printed page 372 · b16 · [[#Evidence r168|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r169 · Raw 1242–1246 · PDF page 397 · printed page 372 · b17 · [[#Evidence r169|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r170 · Raw 1250–1252 · PDF page 397 · printed page 372 · b18 · [[#Evidence r170|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r171 · Raw 1256–1261 · PDF page 397 · printed page 372 · b19 · [[#Evidence r171|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r172 · Raw 1265–1274 · PDF page 397 · printed page 372 · b20 · [[#Evidence r172|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r173 · Raw 1278–1282 · PDF page 397 · printed page 372 · b21 · [[#Evidence r173|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r174 · Raw 1286–1289 · PDF page 397 · printed page 372 · b22 · [[#Evidence r174|evidence]] for [[#^a-b550cbc70ce8|a-b550cbc70ce8]] [[#^a-0d2e408fb1db|a-0d2e408fb1db]] [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r175 · Raw 1293–1295 · PDF page 397 · printed page 372 · b23 · [[#Evidence r175|evidence]] for [[#^a-e49beefccb90|a-e49beefccb90]] [[#^a-ceb2725bbe83|a-ceb2725bbe83]] [[#^a-2b125c89a617|a-2b125c89a617]]
- r176 · Raw 1299–1309 · PDF page 397 · printed page 372 · b24 · [[#Evidence r176|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r177 · Raw 1313–1317 · PDF page 397 · printed page 372 · b25 · [[#Evidence r177|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r178 · Raw 1321–1325 · PDF page 397 · printed page 372 · b26 · [[#Evidence r178|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r179 · Raw 1329–1329 · PDF page 397 · printed page 372 · visual evidence · [[#Evidence r179|evidence]] for [[#^a-ec3375662fa4|a-ec3375662fa4]]
- r180 · Raw 1333–1337 · PDF page 398 · printed page 373 · b01 · navigation · Running header or printed page number at the page margin.
- r181 · Raw 1341–1345 · PDF page 398 · printed page 373 · b02 · [[#Evidence r181|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r182 · Raw 1349–1351 · PDF page 398 · printed page 373 · b03 · [[#Evidence r182|evidence]] for [[#^a-350e0585cb95|a-350e0585cb95]] [[#^a-ceb2725bbe83|a-ceb2725bbe83]] [[#^a-2b125c89a617|a-2b125c89a617]]
- r183 · Raw 1355–1359 · PDF page 398 · printed page 373 · b04 · [[#Evidence r183|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r184 · Raw 1363–1367 · PDF page 398 · printed page 373 · b05 · [[#Evidence r184|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r185 · Raw 1371–1376 · PDF page 398 · printed page 373 · b06 · [[#Evidence r185|evidence]] for [[#^a-ceb2725bbe83|a-ceb2725bbe83]] [[#^a-2b125c89a617|a-2b125c89a617]]
- r186 · Raw 1380–1384 · PDF page 398 · printed page 373 · b07 · [[#Evidence r186|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r187 · Raw 1388–1391 · PDF page 398 · printed page 373 · b08 · [[#Evidence r187|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r188 · Raw 1395–1398 · PDF page 398 · printed page 373 · b09 · [[#Evidence r188|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r189 · Raw 1402–1405 · PDF page 398 · printed page 373 · b10 · [[#Evidence r189|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r190 · Raw 1409–1413 · PDF page 398 · printed page 373 · b11 · [[#Evidence r190|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r191 · Raw 1417–1420 · PDF page 398 · printed page 373 · b12 · [[#Evidence r191|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r192 · Raw 1424–1428 · PDF page 398 · printed page 373 · b13 · [[#Evidence r192|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r193 · Raw 1432–1434 · PDF page 398 · printed page 373 · b14 · [[#Evidence r193|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r194 · Raw 1438–1440 · PDF page 398 · printed page 373 · b15 · [[#Evidence r194|evidence]] for [[#^a-19eb5b844533|a-19eb5b844533]] [[#^a-2b125c89a617|a-2b125c89a617]]
- r195 · Raw 1444–1449 · PDF page 398 · printed page 373 · b16 · [[#Evidence r195|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r196 · Raw 1453–1453 · PDF page 398 · printed page 373 · visual evidence · [[#Evidence r196|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r197 · Raw 1457–1460 · PDF page 399 · printed page 374 · b01 · navigation · Running header or printed page number at the page margin.
- r198 · Raw 1464–1467 · PDF page 399 · printed page 374 · b02 · [[#Evidence r198|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r199 · Raw 1471–1474 · PDF page 399 · printed page 374 · b03 · [[#Evidence r199|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r200 · Raw 1478–1486 · PDF page 399 · printed page 374 · b04 · [[#Evidence r200|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r201 · Raw 1490–1493 · PDF page 399 · printed page 374 · b05 · [[#Evidence r201|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r202 · Raw 1497–1503 · PDF page 399 · printed page 374 · b06 · [[#Evidence r202|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r203 · Raw 1507–1512 · PDF page 399 · printed page 374 · b07 · [[#Evidence r203|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r204 · Raw 1516–1518 · PDF page 399 · printed page 374 · b08 · [[#Evidence r204|evidence]] for [[#^a-a3aa92d22397|a-a3aa92d22397]] [[#^a-2b125c89a617|a-2b125c89a617]]
- r205 · Raw 1522–1527 · PDF page 399 · printed page 374 · b09 · [[#Evidence r205|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r206 · Raw 1531–1534 · PDF page 399 · printed page 374 · b10 · [[#Evidence r206|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r207 · Raw 1538–1540 · PDF page 399 · printed page 374 · b11 · [[#Evidence r207|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r208 · Raw 1544–1549 · PDF page 399 · printed page 374 · b12 · [[#Evidence r208|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r209 · Raw 1553–1557 · PDF page 399 · printed page 374 · b13 · [[#Evidence r209|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r210 · Raw 1561–1561 · PDF page 399 · printed page 374 · visual evidence · [[#Evidence r210|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r211 · Raw 1565–1569 · PDF page 400 · printed page 375 · b01 · navigation · Running header or printed page number at the page margin.
- r212 · Raw 1573–1576 · PDF page 400 · printed page 375 · b02 · [[#Evidence r212|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r213 · Raw 1580–1586 · PDF page 400 · printed page 375 · b03 · [[#Evidence r213|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r214 · Raw 1590–1592 · PDF page 400 · printed page 375 · b04 · [[#Evidence r214|evidence]] for [[#^a-4d1d0528b738|a-4d1d0528b738]] [[#^a-2b125c89a617|a-2b125c89a617]]
- r215 · Raw 1596–1606 · PDF page 400 · printed page 375 · b05 · [[#Evidence r215|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r216 · Raw 1610–1613 · PDF page 400 · printed page 375 · b06 · [[#Evidence r216|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r217 · Raw 1617–1625 · PDF page 400 · printed page 375 · b07 · [[#Evidence r217|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r218 · Raw 1629–1634 · PDF page 400 · printed page 375 · b08 · [[#Evidence r218|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r219 · Raw 1638–1641 · PDF page 400 · printed page 375 · b09 · [[#Evidence r219|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r220 · Raw 1645–1651 · PDF page 400 · printed page 375 · b10 · [[#Evidence r220|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r221 · Raw 1655–1659 · PDF page 400 · printed page 375 · b11 · [[#Evidence r221|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r222 · Raw 1663–1663 · PDF page 400 · printed page 375 · visual evidence · [[#Evidence r222|evidence]] for [[#^a-2b125c89a617|a-2b125c89a617]]
- r223 · Raw 1667–1670 · PDF page 401 · printed page 376 · b01 · navigation · Running header or printed page number at the page margin.
- r224 · Raw 1674–1676 · PDF page 401 · printed page 376 · b02 · [[#Evidence r224|evidence]] for [[#^a-9512bd971dc8|a-9512bd971dc8]] [[#^a-cbf392455830|a-cbf392455830]]
- r225 · Raw 1680–1682 · PDF page 401 · printed page 376 · b03 · [[#Evidence r225|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r226 · Raw 1686–1689 · PDF page 401 · printed page 376 · b04 · [[#Evidence r226|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r227 · Raw 1693–1697 · PDF page 401 · printed page 376 · b05 · [[#Evidence r227|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r228 · Raw 1701–1703 · PDF page 401 · printed page 376 · b06 · [[#Evidence r228|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r229 · Raw 1707–1709 · PDF page 401 · printed page 376 · b07 · [[#Evidence r229|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r230 · Raw 1713–1720 · PDF page 401 · printed page 376 · b08 · [[#Evidence r230|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r231 · Raw 1724–1731 · PDF page 401 · printed page 376 · b09 · [[#Evidence r231|evidence]] for [[#^a-9512bd971dc8|a-9512bd971dc8]] [[#^a-cbf392455830|a-cbf392455830]]
- r232 · Raw 1735–1742 · PDF page 401 · printed page 376 · b10 · [[#Evidence r232|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r233 · Raw 1746–1751 · PDF page 401 · printed page 376 · b11 · [[#Evidence r233|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r234 · Raw 1755–1759 · PDF page 401 · printed page 376 · b12 · [[#Evidence r234|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r235 · Raw 1763–1770 · PDF page 401 · printed page 376 · b13 · [[#Evidence r235|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r236 · Raw 1774–1779 · PDF page 401 · printed page 376 · b14 · [[#Evidence r236|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r237 · Raw 1783–1787 · PDF page 401 · printed page 376 · b15 · [[#Evidence r237|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r238 · Raw 1791–1798 · PDF page 401 · printed page 376 · b16 · [[#Evidence r238|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r239 · Raw 1802–1809 · PDF page 401 · printed page 376 · b17 · [[#Evidence r239|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- r240 · Raw 1813–1820 · PDF page 401 · printed page 376 · b18 · [[#Evidence r240|evidence]] for [[#^a-9512bd971dc8|a-9512bd971dc8]] [[#^a-cbf392455830|a-cbf392455830]]
- r241 · Raw 1824–1824 · PDF page 401 · printed page 376 · visual evidence · [[#Evidence r241|evidence]] for [[#^a-cbf392455830|a-cbf392455830]]
- s01 · Structured 3–3 · Batching and throughput-oriented execution · navigation · Book index and original PDF link.
- s02 · Structured 5–5 · Batching and throughput-oriented execution · navigation · Book index and original PDF link.

### Evidence r01

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b01 · lines 5–8 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> appendix E
> Batching and throughput-
> ````

### Evidence r02

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b02 · lines 12–14 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> oriented execution
> ````

### Evidence r03

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b03 · lines 18–25 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> In the code implemented through the book’s chapters, we usually processed one 
> prompt or example at a time. This kept the code compact and easier to understand, 
> and it also helped keep the resource requirements more manageable. The code in 
> this book is already expensive to run, so adding batching support everywhere would 
> often increase complexity without providing much real benefit, depending on your 
> available hardware.
> ````

### Evidence r04

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b04 · lines 29–35 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> That being said, if you have access to relatively modern GPUs with enough mem­
> ory, batched execution, illustrated in figure E.1, can be very useful. For example, if 
> we want to evaluate many problems, sample several responses per prompt, or train 
> on multiple examples at once, batching can help increase throughput and reduce 
> the overall time required.
> ````

### Evidence r05

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b05 · lines 39–42 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> This appendix explains the broad idea behind batching and shows how you can use 
> the batched implementations in the supplementary materials across various chapters.
> ````

### Evidence r06

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b06 · lines 46–49 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> E.1	
> Why batching helps
> ````

### Evidence r07

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b07 · lines 53–56 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> When we talk about computational performance, it helps to separate the following 
> overall goals:
> ````

### Evidence r08

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b08 · lines 60–62 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> ¡ Latency: how quickly we get the answer for one prompt
> ````

### Evidence r09

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b09 · lines 66–68 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> ¡ Throughput: how many prompts we can process in a fixed amount of time
> ````

### Evidence r10

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b10 · lines 72–75 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> Single-example generation is often best used for understanding the conceptual imple­
> mentation of a concept, minimizing latency, and debugging. Batching can be seen
> ````

### Evidence r11

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · b11 · lines 79–81 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> ````text
> 365
> ````

### Evidence r12

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 390 · printed page 365 · visual evidence · lines 85–85 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|PDF page 390]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|View original page]]

### Evidence r14

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b02 · lines 96–98 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Single-example generation
> ````

### Evidence r15

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b03 · lines 102–104 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> x = 4
> ````

### Evidence r16

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b04 · lines 108–110 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> 24
> ````

### Evidence r17

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b05 · lines 114–116 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> 8.
> ````

### Evidence r18

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b06 · lines 120–124 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> 1
> 2
> 3
> ````

### Evidence r19

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b07 · lines 128–130 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> LLM
> ````

### Evidence r20

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b08 · lines 134–136 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> LLM
> ````

### Evidence r21

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b09 · lines 140–142 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> LLM
> ````

### Evidence r22

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b10 · lines 146–148 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Solve 2x + 3 = 11
> ````

### Evidence r23

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b11 · lines 152–154 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Compute 7^2 - 5^2
> ````

### Evidence r24

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b12 · lines 158–161 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Simplify 12/3 + 4
> implify 12/3 + 
> ````

### Evidence r25

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b13 · lines 165–167 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Batched generation
> ````

### Evidence r26

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b14 · lines 171–173 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> x = 4
> ````

### Evidence r27

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b15 · lines 177–180 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> In the regular, sequential model,
> one prompt is processed at a time.
> ````

### Evidence r28

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b16 · lines 184–187 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> 24
> 8.
> ````

### Evidence r29

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b17 · lines 191–193 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> LLM
> ````

### Evidence r30

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b18 · lines 197–201 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> In the batched mode,
> multiple prompts are
> processed simultaneously.
> ````

### Evidence r31

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b19 · lines 205–209 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Solve 2x + 3 = 11
> Compute 7^2 - 5^2
> Simplify 12/3 + 4
> ````

### Evidence r32

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b20 · lines 213–217 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Figure E.1  An overview of single-example versus batched generation. In batched generation, several 
> prompts are packed into one batch, processed in parallel, and then decoded together to improve 
> throughput.
> ````

### Evidence r33

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b21 · lines 221–226 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> as an extension of single-example generation that primarily targets throughput. For 
> example, if we want to evaluate hundreds of problems on MATH-500, generate several 
> self-consistency samples, or train on a larger distillation dataset, batching can reduce 
> total runtime substantially on suitable hardware.
> ````

### Evidence r34

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b22 · lines 230–235 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> But batching is not automatically faster on every device. Small models on CPUs or 
> less optimized GPUs may benefit only a little, or not at all, because they introduce addi­
> tional code complexity, including padding and other overheads, that can offset the 
> gains from batching parallelism.
> ````

### Evidence r35

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b23 · lines 239–241 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> Batching is best understood as a throughput optimization, not as a universal speedup.
> ````

### Evidence r36

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b24 · lines 245–248 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> E.2	
> Running batched generation
> ````

### Evidence r37

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · b25 · lines 252–256 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> ````text
> The main technical obstacle in batching is that prompts usually have different lengths. 
> One math problem may tokenize to 40 tokens while another may tokenize to 120 
> tokens, but PyTorch tensors still have to be rectangular. So if we want to run several 
> ````

### Evidence r38

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 391 · printed page 366 · visual evidence · lines 260–260 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|PDF page 391]]

> Page inventory records 0 embedded image placements and 47 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|View original page]]

### Evidence r40

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b02 · lines 272–275 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> prompts together, we need a way to pad shorter rows and keep track of which positions 
> are real tokens and which are just padding tokens.
> ````

### Evidence r41

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b03 · lines 279–283 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> Padding tokens are placeholder tokens that are added to a prompt to make it a 
> certain length. For example, to extend a three-token prompt "3 + 3" to a five-token 
> prompt, we may add two additional padding tokens to the right or the left: "<pad><pad> 
> ````

### Evidence r42

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b04 · lines 287–290 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> 3 + 3". (In practice, it doesn’t matter which token we use as a padding token; it’s com­
> mon to use an end-of-sequence token like <eos> or <|endoftext|>.)
> ````

### Evidence r43

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b05 · lines 294–297 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> Conceptually, padding and keeping track of padded positions make batched gener­
> ation more complicated than single-prompt generation. In the book, we used the Qwen­
> ````

### Evidence r44

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b06 · lines 301–304 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> 3Model class from reasoning_from_scratch.qwen3, which is the plain single-­example 
> implementation explained in appendix C.
> ````

### Evidence r45

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b07 · lines 308–313 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> For batched generation, the book’s supplementary materials therefore include a 
> separate Qwen3Model class in reasoning_from_scratch.qwen3_batched. It can be used as 
> a drop-in replacement, and it adds the bookkeeping needed for padding-aware execu­
> tion in batching.
> ````

### Evidence r46

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b08 · lines 317–321 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> Let’s look at a single-sequence example that looks very similar to the code we used 
> earlier in book. In the following listing, we apply it to two very small prompts, but we still 
> run them one after the other.
> ````

### Evidence r47

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b09 · lines 325–327 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> Listing E.1  Single-example generation
> ````

### Evidence r48

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b10 · lines 331–334 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> The two prompts we 
> sequentially process
> ````

### Evidence r49

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · b11 · lines 338–367 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> ````text
> import torch
>  
> from reasoning_from_scratch.ch02 import (
>     get_device,
>     generate_text_basic_stream_cache,
> )
> from reasoning_from_scratch.ch03 import (
>     load_model_and_tokenizer,
>     render_prompt,
> )
>  
> device = get_device()
> model, tokenizer = load_model_and_tokenizer(
>     which_model="base",
>     device=device,
>     use_compile=False,
> )
>  
> for problem in ["2+2?", "3+3=6?"]:  
>     prompt = render_prompt(problem)
>     input_ids = torch.tensor(
>         tokenizer.encode(prompt),
>         dtype=torch.long,
>         device=device,
>     ).unsqueeze(0)
>  
>     for token in generate_text_basic_stream_cache(
>         model=model,
> ````

### Evidence r50

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 392 · printed page 367 · visual evidence · lines 371–371 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|PDF page 392]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|View original page]]

### Evidence r52

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b02 · lines 382–384 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
> Force a new line after each answer.
> ````

### Evidence r53

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b03 · lines 388–397 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
>         token_ids=input_ids,
>         max_new_tokens=32,
>         eos_token_id=tokenizer.eos_token_id,
>     ):
>         next_token_id = token.squeeze(0)
>         print(tokenizer.decode(next_token_id.tolist()), end="", flush=True)
>  
>     print()  
> ````

### Evidence r54

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b04 · lines 401–403 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
> This is the resulting output:
> ````

### Evidence r55

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b05 · lines 407–410 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
>  \boxed{4}
>  \boxed{6}
> ````

### Evidence r56

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b06 · lines 414–419 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
> The code in listing E.1 is still ordinary single-example generation. We render the 
> prompt, tokenize it, add a batch dimension of size 1, and then stream the generated 
> tokens as they arrive. This is conceptually simple, which is why we used this style in the 
> book.
> ````

### Evidence r57

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b07 · lines 423–427 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
> Listing E.2 shows the corresponding batched version. The overall workflow is similar, 
> but now we switch to reasoning_from_scratch.qwen3_batched, tokenize both prompts 
> up front, left-pad them to the same length, and generate them together.
> ````

### Evidence r58

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b08 · lines 431–433 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
> Listing E.2  Batched generation
> ````

### Evidence r59

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b09 · lines 437–440 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
> Left-pad shorter sequences so all prompts 
> in the batch have the same length.
> ````

### Evidence r60

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · b10 · lines 444–472 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> ````text
> from reasoning_from_scratch.qwen3_batched import (
>     generate_text_basic_batched_cache,
>     load_model_and_tokenizer,
> )
>  
> model, tokenizer = load_model_and_tokenizer(
>     which_model="base",
>     device=device,
>     use_compile=False,
> )
>  
> problems = ["2+2?", "3+3=6?"]
> prompts = [render_prompt(problem) for problem in problems]
> tokenized = [tokenizer.encode(p) for p in prompts]
> pad_id = tokenizer.pad_token_id
> max_len = max(len(t) for t in tokenized)
>  
> left_padded = [  
>     [pad_id] * (max_len - len(t)) + t
>     for t in tokenized
> ]
> input_ids = torch.tensor(left_padded, dtype=torch.long, device=device)
>  
> generated = generate_text_basic_batched_cache(
>     model=model,
>     token_ids=input_ids,
>     max_new_tokens=32,
> ````

### Evidence r61

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 393 · printed page 368 · visual evidence · lines 476–476 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|PDF page 393]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|View original page]]

### Evidence r63

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b02 · lines 488–491 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> Needed so generation can 
> distinguish real tokens from padding
> ````

### Evidence r64

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b03 · lines 495–505 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
>     eos_token_id=tokenizer.eos_token_id,
>     pad_id=pad_id,  
> )
>  
> for row in generated:
>     eos_pos = (row == tokenizer.eos_token_id).nonzero(as_tuple=True)[0]
>     if len(eos_pos) > 0:
>         row = row[:eos_pos[0]]
>     print(tokenizer.decode(row.tolist()))
> ````

### Evidence r65

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b04 · lines 509–511 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> The results are the same as before, but this time they are produced in parallel:
> ````

### Evidence r66

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b05 · lines 515–518 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
>  \boxed{4}
>  \boxed{6}
> ````

### Evidence r67

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b06 · lines 522–527 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> In this example, we used the nonstreaming batched helper, so we need to wait until 
> the whole batch is finished before decoding and printing the results. That keeps the 
> example simple and makes it easier to see the role of the padding before we dig into 
> the internal masking logic.
> ````

### Evidence r68

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b07 · lines 531–533 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> There is also a more optimized variant of the text generation function, generate_
> ````

### Evidence r69

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b08 · lines 537–540 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> text_basic_batched_cache_stop, which removes finished rows from the active compute 
> batch instead of carrying them along until the longest row finishes. In contrast, the 
> ````

### Evidence r70

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b09 · lines 544–547 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> generate_text_basic_batched_cache we used in listing E.2 keeps every row in the active 
> batch for every decode step.
> ````

### Evidence r71

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b10 · lines 551–558 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> In generate_text_basic_batched_cache, once a row has emitted EOS, the imple­
> mentation forces that row to keep producing EOS so that the batch shape stays aligned, 
> even though the row is already finished from the perspective of the final decoded out­
> put. The difference between these two functions is illustrated in figure E.2. Note that 
> Qwen3 uses <|endoftext|> as the EOS token for the base model, but figure E.2 labels it 
> simply as <eos> for visual compactness.
> ````

### Evidence r72

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b11 · lines 562–565 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> The next section goes into a bit more detail about how the padding is handled 
> internally.
> ````

### Evidence r73

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b12 · lines 569–572 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> E.3	
> Padding and attention masks
> ````

### Evidence r74

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b13 · lines 576–579 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> In single-example mode, if we tokenize a short prompt such as "2+2?", we can pass it to 
> the model as a simple tensor of shape (1, 4):
> ````

### Evidence r75

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b14 · lines 583–585 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> input_ids = torch.tensor([​[17, 10, 17, 30]])
> ````

### Evidence r76

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 394 · printed page 369 · b15 · lines 589–596 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|PDF page 394]]

> ````text
> Internally, the model builds a standard causal attention mask so that each position 
> can attend only to itself and earlier tokens. If you are unfamiliar with causal atten­
> tion masks and self-attention, my article titled “Understanding and Coding Self-­
> Attention, Multi-Head Attention, Causal-Attention, and Cross-Attention in LLMs,” 
> provides more background information: https://magazine.sebastianraschka.com/p/
> understanding-and-coding-self-attention.
> ````

### Evidence r79

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b02 · lines 611–614 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> In single-sequence generation via generate_text_basic_stream_cache,
> we keep on generating until we encounter an end-of-sequence token (<eos>).
> ````

### Evidence r80

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b03 · lines 618–623 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> Step 1
> Step 2
> Step 3
> Step 4
> ````

### Evidence r81

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b04 · lines 627–629 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 1
> ````

### Evidence r82

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b05 · lines 633–639 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "Solve 2x + 3 = 11" 
> x
> =
>  4
> <eos> 
> ````

### Evidence r83

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b06 · lines 643–647 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> In batched generation via generate_text_basic_batched_cache, we keep
> on generating until all sequences omit an <eos> token. Then we remove all
> extra tokens generated in postprocessing.
> ````

### Evidence r84

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b07 · lines 651–656 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> Step 1
> Step 2
> Step 3
> Step 4
> ````

### Evidence r85

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b08 · lines 660–662 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 4
> ````

### Evidence r86

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b09 · lines 666–668 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r87

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b10 · lines 672–674 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> x
> ````

### Evidence r88

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b11 · lines 678–680 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> =
> ````

### Evidence r89

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b12 · lines 684–686 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "Solve 2x + 3 = 11"
> ````

### Evidence r90

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b13 · lines 690–692 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r91

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b14 · lines 696–698 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r92

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b15 · lines 702–704 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 24
> ````

### Evidence r93

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b16 · lines 708–710 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r94

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b17 · lines 714–716 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 2
> ````

### Evidence r95

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b18 · lines 720–722 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
>  
> ````

### Evidence r96

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b19 · lines 726–728 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
>  
> ````

### Evidence r97

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b20 · lines 732–734 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "Compute 7^2 - 5^2"
> ````

### Evidence r98

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b21 · lines 738–740 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r99

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b22 · lines 744–746 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r100

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b23 · lines 750–752 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 8
> ````

### Evidence r101

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b24 · lines 756–758 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> .
> ````

### Evidence r102

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b25 · lines 762–764 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "Simplify 12/3 + 4"
> ````

### Evidence r103

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b26 · lines 768–772 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> In batched generation via generate_text_basic_batched_cache_stop, we
> remove sequences from further generation steps once they have generated an <eos>
> token.
> ````

### Evidence r104

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b27 · lines 776–781 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> Step 1
> Step 2
> Step 3
> Step 4
> ````

### Evidence r105

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b28 · lines 785–787 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r106

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b29 · lines 791–793 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 4 
> ````

### Evidence r107

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b30 · lines 797–799 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "Solve 2x + 3 = 11"
> ````

### Evidence r108

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b31 · lines 803–805 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> x
> ````

### Evidence r109

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b32 · lines 809–811 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> = 
> ````

### Evidence r110

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b33 · lines 815–817 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 3
> ````

### Evidence r111

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b34 · lines 821–823 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "Compute 7^2 - 5^2"
> ````

### Evidence r112

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b35 · lines 827–829 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 24
> ````

### Evidence r113

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b36 · lines 833–835 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos> 
> ````

### Evidence r114

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b37 · lines 839–841 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "Simplify 12/3 + 4"
> ````

### Evidence r115

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b38 · lines 845–847 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> 8
> ````

### Evidence r116

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b39 · lines 851–853 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> .
> ````

### Evidence r117

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b40 · lines 857–859 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> <eos>
> ````

### Evidence r118

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b41 · lines 863–867 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> Figure E.2  Sequential generation (1) versus regular batched generation (2) and early-stop batched generation 
> (3). The regular batched helper (2) keeps finished rows in the batch as placeholder EOS rows, whereas the _stop 
> variant (3) removes finished rows from the active compute batch as soon as they emit EOS.
> ````

### Evidence r119

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b42 · lines 871–877 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> The causal attention mask for the "2+2?" prompt is illustrated in figure E.3. In the 
> causal mask, the value 1 means “masked out” and 0 means “allowed.” In this figure, 
> the first token cannot look ahead to later positions, the second token can look only 
> at the first two positions, and so on. This is the standard autoregressive masking 
> pattern.
> ````

### Evidence r120

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b43 · lines 881–884 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> Batching changes the situation because different prompts usually have differ­
> ent lengths. Suppose we process "2+2?" together with the slightly longer prompt, 
> ````

### Evidence r121

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · b44 · lines 888–890 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> ````text
> "3+3=6?".
> ````

### Evidence r122

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 395 · printed page 370 · visual evidence · lines 894–894 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|PDF page 395]]

> Page inventory records 0 embedded image placements and 28 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|View original page]]

### Evidence r124

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b02 · lines 906–909 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> Token IDs corresponding to the input prompt,
> obtained via tokenizer.encode(prompt)
> ````

### Evidence r125

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b03 · lines 913–915 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 1
> ````

### Evidence r126

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b04 · lines 919–921 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> prompt = "2+2?"
> ````

### Evidence r127

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b05 · lines 925–929 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> Tokenized prompt
> converted into an input
> tensor as LLM input
> ````

### Evidence r128

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b06 · lines 933–935 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 2
> ````

### Evidence r129

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b07 · lines 939–941 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> tokenized = [17, 10, 17, 30]
> ````

### Evidence r130

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b08 · lines 945–947 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 3
> ````

### Evidence r131

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b09 · lines 951–953 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> input_ids = torch.tensor([​[17, 10, 17, 30]])
> ````

### Evidence r132

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b10 · lines 957–962 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> The token “2” (token ID 17)
> can only attend itself, not
> future tokens in the
> sequence.
> ````

### Evidence r133

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b11 · lines 966–968 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 17   10   17   30
> ````

### Evidence r134

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b12 · lines 972–974 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 17 
> ````

### Evidence r135

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b13 · lines 978–983 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 0
> 1
> 1
> 1
> ````

### Evidence r136

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b14 · lines 987–989 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 4
> ````

### Evidence r137

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b15 · lines 993–995 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 10 
> ````

### Evidence r138

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b16 · lines 999–1004 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 0
> 0
> 1
> 1
> ````

### Evidence r139

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b17 · lines 1008–1013 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 0
> 0
> 0
> 1
> ````

### Evidence r140

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b18 · lines 1017–1019 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 17 
> ````

### Evidence r141

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b19 · lines 1023–1028 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 0
> 0
> 0
> 0
> ````

### Evidence r142

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b20 · lines 1032–1034 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> 30
> ````

### Evidence r143

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b21 · lines 1038–1045 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> causal_mask = [
>     [0, 1, 1, 1],
>     [0, 0, 1, 1],
>     [0, 0, 0, 1],
>     [0, 0, 0, 0],
> ]
> ````

### Evidence r144

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b22 · lines 1049–1052 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> Causal mask for a
> 4-token prompt
> ````

### Evidence r145

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b23 · lines 1056–1060 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> Positions with a “1” are
> masked, meaning they are
> hidden.
> ````

### Evidence r146

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b24 · lines 1064–1067 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> Figure E.3  The causal mask used in single-example generation. Tokens can attend only to themselves 
> and earlier positions, which is the standard autoregressive setup.
> ````

### Evidence r147

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b25 · lines 1071–1074 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> Since PyTorch tensors must be rectangular, the shorter row has to be padded to match 
> the longer one, as illustrated in figure E.4 with left padding.
> ````

### Evidence r148

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b26 · lines 1078–1085 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> Figure E.4 shows that we keep an additional attn_mask internally. This mask is used 
> to keep track of the padded positions, where True means padded and False means 
> not padded. We use this additional attn_mask to identify the tokens in the causal 
> mask that correspond to pad token IDs. Masking padded keys and zeroing padded 
> queries are important steps to make batching behave similarly to the single-example 
> execution.
> ````

### Evidence r149

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b27 · lines 1089–1092 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> In the remainder of this appendix, you will see how to use scripts from the book’s sup­
> plementary materials that implement the optional batched variants for different chapters.
> ````

### Evidence r150

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b28 · lines 1096–1099 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> E.4	
> Chapter 3: Batched MATH-500 evaluation
> ````

### Evidence r151

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · b29 · lines 1103–1107 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> ````text
> The book’s supplementary materials include a script for the single-example evaluation 
> method from chapter 3 that you can download and run directly using the download 
> function we introduced in chapter 7.
> ````

### Evidence r152

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 396 · printed page 371 · visual evidence · lines 1111–1111 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|PDF page 396]]

> Page inventory records 0 embedded image placements and 74 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|View original page]]

### Evidence r154

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b02 · lines 1122–1124 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> 1
> ````

### Evidence r155

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b03 · lines 1128–1130 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> prompts = ["2+2?", "3+3=6?"]
> ````

### Evidence r156

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b04 · lines 1134–1138 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> We now have two prompts
> being tokenized via
> tokenizer.encode(prompt).
> ````

### Evidence r157

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b05 · lines 1142–1147 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> Internally, the attn_mask is then used to identify
> which positions in the causal mask should be masked
> (because we want to ignore padding tokens in the
> computation).
> ````

### Evidence r158

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b06 · lines 1151–1153 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> 2
> ````

### Evidence r159

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b07 · lines 1157–1159 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> 4
> ````

### Evidence r160

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b08 · lines 1163–1168 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> tokenized = [
>     [17, 10, 17, 30],
>     [18, 10, 18, 28, 21, 30],
> ]
> ````

### Evidence r161

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b09 · lines 1172–1174 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
>  0, 1, 1, 1],
> ````

### Evidence r162

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b10 · lines 1178–1182 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> We add padding tokens to
> the first prompt so that all
> prompts have equal lengths.
> ````

### Evidence r163

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b11 · lines 1186–1194 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> The padding tokens are
> masked out via the 1’s;
> inside the larger causal
> mask, we have a causal
> mask that looks like the
> 4-token causal mask
> from before.
> ````

### Evidence r164

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b12 · lines 1198–1202 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
>  
>  
>  
> ````

### Evidence r165

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b13 · lines 1206–1210 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> 0, 0, 1, 1],
> 0, 0, 0, 1],
> 0, 0, 0, 0],
> ````

### Evidence r166

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b14 · lines 1214–1223 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> mask_prompt_1 = [
>     [1, 1, 1, 1, 1, 1],
>     [1, 1, 1, 1, 1, 1],
>     [1, 1,
>     [1, 1,
>     [1, 1,
>     [1, 1,
> ]
> ````

### Evidence r167

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b15 · lines 1227–1232 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> padded = [
>     [151643, 151643, 17, 10, 17, 30],
>     [    18,     10, 18, 28, 21, 30],
> ]
> ````

### Evidence r168

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b16 · lines 1236–1238 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> 5
> ````

### Evidence r169

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b17 · lines 1242–1246 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> The attn_mask stores information about
> which prompt token IDs are padding
> tokens (0) and which are “real” token IDs (1).
> ````

### Evidence r170

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b18 · lines 1250–1252 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> 3
> ````

### Evidence r171

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b19 · lines 1256–1261 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> attn_mask = torch.tensor([
>     [True, True,   False, False, False, False],
>     [False, False, False, False, False, False],
> ])
> ````

### Evidence r172

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b20 · lines 1265–1274 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> mask_prompt_2 = [
>     [0, 1, 1, 1, 1, 1],
>     [0, 0, 1, 1, 1, 1],
>     [0, 0, 0, 1, 1, 1],
>     [0, 0, 0, 0, 1, 1],
>     [0, 0, 0, 0, 0, 1],
>     [0, 0, 0, 0, 0, 1],
> ]
> ````

### Evidence r173

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b21 · lines 1278–1282 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> There are no padding tokens
> in the second prompt, so this
> looks like a regular causal mask.
> ````

### Evidence r174

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b22 · lines 1286–1289 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> Figure E.4  Left padding in batched generation. The shorter row is padded up to the maximum sequence length in 
> the batch, and the padding-aware mask ensures that these padded positions do not affect attention.
> ````

### Evidence r175

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b23 · lines 1293–1295 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> Listing E.3  Downloading the single-example evaluation script
> ````

### Evidence r176

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b24 · lines 1299–1309 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> from reasoning_from_scratch.ch07 import download_from_github
>  
> download_from_github(
>     "ch03/02_math500-verifier-scripts/evaluate_math500.py"
> )
> download_from_github(
>     "ch03/01_main-chapter-code/math500_test.json",
>     out="math500_test.json",
> )
> ````

### Evidence r177

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b25 · lines 1313–1317 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> After downloading the script and dataset via listing E.3, we can run the single-example 
> evaluation from the terminal as follows (if you are not using uv, simply replace uv run 
> with python):
> ````

### Evidence r178

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · b26 · lines 1321–1325 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> ````text
> uv run evaluate_math500.py \
>   --dataset_size 500 \
>   --which_model "reasoning"
> ````

### Evidence r179

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 397 · printed page 372 · visual evidence · lines 1329–1329 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|PDF page 397]]

> Page inventory records 0 embedded image placements and 38 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|View original page]]

### Evidence r181

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b02 · lines 1341–1345 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> The supplementary material also includes a batched version that applies the batch­
> ing method we discussed previously. The download is almost identical, except that we 
> replace evaluate_math500.py with evaluate_math500_batched.py.
> ````

### Evidence r182

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b03 · lines 1349–1351 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> Listing E.4  Downloading the evaluation script with batch support
> ````

### Evidence r183

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b04 · lines 1355–1359 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> download_from_github(
>     "ch03/02_math500-verifier-scripts/evaluate_math500_batched.py"
> )
> ````

### Evidence r184

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b05 · lines 1363–1367 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> The use of the batched script is very similar to the nonbatched version, except that we 
> now provide an additional --batch_size argument to specify how many prompts and 
> answers the model should process in parallel:
> ````

### Evidence r185

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b06 · lines 1371–1376 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> uv run evaluate_math500_batched.py \
>   --dataset_size 500 \
>   --which_model "reasoning" \
>   --batch_size 64
> ````

### Evidence r186

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b07 · lines 1380–1384 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> The ideal batch size depends entirely on what your hardware can handle, so it’s best to 
> start with a smaller value and scale upward until you hit the throughput and memory 
> limit that makes sense for your setup.
> ````

### Evidence r187

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b08 · lines 1388–1391 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> We will return to a comparison of single-example and batched generation perfor­
> mance at the end of this appendix.
> ````

### Evidence r188

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b09 · lines 1395–1398 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> E.5	
> Chapter 4: Batched self-consistency sampling
> ````

### Evidence r189

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b10 · lines 1402–1405 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> The optional self_consistency_math500_batched.py script for chapter 4 does not mix 
> different prompts into one padded tensor. Instead, it repeats the same prompt num_
> ````

### Evidence r190

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b11 · lines 1409–1413 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> samples times and samples several continuations in parallel for self-consistency voting, 
> because parallelizing over the different numbers of samples for each prompt is a natu­
> ral angle we can take advantage of.
> ````

### Evidence r191

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b12 · lines 1417–1420 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> Because every row starts from the same prompt length, this script can use the regu­
> lar Qwen3Model from reasoning_from_scratch.qwen3 instead of reasoning_from_scratch
> ````

### Evidence r192

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b13 · lines 1424–1428 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> .qwen3_batched. In other words, the batch dimension here is used for multiple sampled 
> rollouts of the same prompt, not for padding together unrelated prompts of different 
> lengths.
> ````

### Evidence r193

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b14 · lines 1432–1434 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> You can download the script as shown next.
> ````

### Evidence r194

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b15 · lines 1438–1440 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> Listing E.5  Downloading self-consistency sampling with batch support
> ````

### Evidence r195

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · b16 · lines 1444–1449 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> ````text
> download_from_github(
>     "ch04/02_math500-inference-scaling-scripts/"
>     "self_consistency_math500_batched.py"
> )
> ````

### Evidence r196

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 398 · printed page 373 · visual evidence · lines 1453–1453 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|PDF page 398]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|View original page]]

### Evidence r198

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b02 · lines 1464–1467 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> To download the nonbatched version instead, simply remove the "_batched" part from 
> the filename in listing E.5.
> ````

### Evidence r199

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b03 · lines 1471–1474 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> We can run the batched script as follows, and the syntax for the nonbatched script is 
> otherwise the same:
> ````

### Evidence r200

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b04 · lines 1478–1486 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> uv run self_consistency_math500_batched.py \
>   --which_model base \
>   --temperature 0.9 \
>   --top_p 0.9 \
>   --num_samples 3 \
>   --dataset_size 500 \
>   --prompt_suffix "\n\nExplain step by step."
> ````

### Evidence r201

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b05 · lines 1490–1493 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> E.6	
> Chapter 6: Batched GRPO rollouts
> ````

### Evidence r202

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b06 · lines 1497–1503 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> Self-refinement in chapter 5 is fundamentally sequential and therefore does not ben­
> efit much from simple batching. In principle, you could run self-refinement loops for 
> multiple inputs in parallel, but that is nontrivial to implement and is therefore not part 
> of the book’s supplementary material. Instead, the next batched example appears in 
> the chapter 6 RLVR code.
> ````

### Evidence r203

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b07 · lines 1507–1512 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> In chapter 6, we again use the same prompt for multiple rollouts, so no padding is 
> required. As in section E.5, the code can therefore stay with the regular Qwen3Model 
> class from reasoning_from_scratch.qwen3. The relevant scripts can be fetched as 
> follows.
> ````

### Evidence r204

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b08 · lines 1516–1518 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> Listing E.6  Downloading the RLVR script with batch support
> ````

### Evidence r205

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b09 · lines 1522–1527 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> download_from_github(
>     "ch06/02_rlvr_grpo_scripts_intro/"
>     "rlvr_grpo_original_no_kl_batched.py"
> )
> ````

### Evidence r206

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b10 · lines 1531–1534 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> As before, to download the single-generation script, simply drop "_batched" from the 
> filename in listing E.6.
> ````

### Evidence r207

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b11 · lines 1538–1540 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> A typical batched run looks like this:
> ````

### Evidence r208

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b12 · lines 1544–1549 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> uv run rlvr_grpo_original_no_kl_batched.py \
>   --num_rollouts 8 \
>   --batch_size 4 \
>   --max_new_tokens 512
> ````

### Evidence r209

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · b13 · lines 1553–1557 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> ````text
> Here, --batch_size controls how many rollouts are generated in parallel within one 
> training step. This improves throughput, but it also increases memory pressure, so you 
> may need to reduce --num_rollouts or --max_new_tokens.
> ````

### Evidence r210

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 399 · printed page 374 · visual evidence · lines 1561–1561 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|PDF page 399]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|View original page]]

### Evidence r212

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b02 · lines 1573–1576 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> E.7	
> Chapter 8: Batched distillation
> ````

### Evidence r213

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b03 · lines 1580–1586 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> Chapter 8 returns to the padding-aware style from chapter 3 because the distillation 
> examples have different prompt and answer lengths. In other words, we are again 
> batching unrelated examples of different lengths into a single rectangular tensor, 
> which means that masking and padding matter again. You can download the batched 
> training script and fetch a sample training dataset as follows.
> ````

### Evidence r214

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b04 · lines 1590–1592 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> Listing E.7  Downloading the distillation script with batch support
> ````

### Evidence r215

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b05 · lines 1596–1606 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> from reasoning_from_scratch.ch08 import load_distill_data
>  
> download_from_github(
>     "ch08/04_train_with_distillation/distill_batched.py"
> )
> _ = load_distill_data(
>     partition="deepseek-r1-math-train",
>     local_path="deepseek-r1-math-train.json",
> )
> ````

### Evidence r216

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b06 · lines 1610–1613 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> For the nonbatched version, remove the "_batched" part from the filename in listing 
> E.7. A representative run of the batched version looks like this:
> ````

### Evidence r217

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b07 · lines 1617–1625 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> uv run distill_batched.py \
>   --data_path deepseek-r1-math-train.json \
>   --dataset_size 500 \
>   --validation_size 10 \
>   --epochs 2 \
>   --use_think_tokens \
>   --batch_size 32
> ````

### Evidence r218

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b08 · lines 1629–1634 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> Here, --batch_size lets us process multiple distillation examples per optimization 
> step. But because training also has to store activations, the resource demands can be 
> much higher than in the chapter 3 evaluator, so chapter 8 introduces the training ana­
> logue of the padding-aware batching strategy discussed earlier in this appendix.
> ````

### Evidence r219

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b09 · lines 1638–1641 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> E.8	
> Single-sequence vs. batch generation
> ````

### Evidence r220

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b10 · lines 1645–1651 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> The supplementary scripts in chapters 3 and 8 batch together different-length exam­
> ples, so they need padding-aware attention masks and more careful bookkeeping. 
> Chapters 4 and 6 batch repeated copies of the same prompt or rollout setup, so they 
> can stay with the regular model implementation and avoid the more complicated pad­
> ding logic.
> ````

### Evidence r221

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · b11 · lines 1655–1659 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> ````text
> Either way, batched generation can result in higher throughput and shorter run­
> times, at the cost of increased RAM use. Table 8.1 compares single to batched genera­
> tion using the settings shown in the previous sections.
> ````

### Evidence r222

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 400 · printed page 375 · visual evidence · lines 1663–1663 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|PDF page 400]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|View original page]]

### Evidence r224

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b02 · lines 1674–1676 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> Table E.1  RAM use and runtime comparison
> ````

### Evidence r225

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b03 · lines 1680–1682 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> DGX Spark 
> ````

### Evidence r226

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b04 · lines 1686–1689 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> Script
> Batch 
> ````

### Evidence r227

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b05 · lines 1693–1697 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> size
> RAM
> H100 total 
> ````

### Evidence r228

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b06 · lines 1701–1703 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> time
> ````

### Evidence r229

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b07 · lines 1707–1709 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> total time
> ````

### Evidence r230

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b08 · lines 1713–1720 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 1
> evaluate_math500.py
> -
> 1.8 GB
> 90 min
> 174 min
> ````

### Evidence r231

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b09 · lines 1724–1731 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 2
> evaluate_math500_batched.py
> 64
> 23.39 GB
> 16 min
> 108 min
> ````

### Evidence r232

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b10 · lines 1735–1742 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 3
> self_consistency_math500.py
> -
> 1.79 GB
> 252 min
> 340 min
> ````

### Evidence r233

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b11 · lines 1746–1751 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 3
> 2.45 GB
> 129 min
> 243 min
> ````

### Evidence r234

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b12 · lines 1755–1759 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 4
> self_consistency_math500_
> batched.py
> ````

### Evidence r235

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b13 · lines 1763–1770 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 5
> rlvr_grpo_original_no_kl.py
> -
> 43.35 GB
> 68 min
> 63 min
> ````

### Evidence r236

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b14 · lines 1774–1779 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 4
> 44.91 GB
> 19 min
> 23 min
> ````

### Evidence r237

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b15 · lines 1783–1787 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 6
> rlvr_grpo_original_no_kl_
> batched.py
> ````

### Evidence r238

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b16 · lines 1791–1798 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 7
> distill.py
> -
> 8.29 GB
> 10 min
> 32 min
> ````

### Evidence r239

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b17 · lines 1802–1809 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> 8
> distill_batched.py
> 4
> 8.34 GB
> 9 min
> 28 min
> ````

### Evidence r240

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · b18 · lines 1813–1820 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> ````text
> As shown in table E.1, the batched variants are always faster than the single-sequence 
> variants. In most cases, the difference is very noticeable. One exception is distilla­
> tion (rows 7 and 8), where batching only yields a modest advantage. This could be 
> because the GPU is already well utilized in single-batch mode, and the extra overhead 
> of batched generation from the additional mask generation is not worth it, given the 
> small size of the Qwen3 6-billion-parameter model.
> ````

### Evidence r241

[[AI Engineer - Raw/Raschka — Reasoning Model — APPE Batching and throughput-oriented execution|Source note]] · PDF page 401 · printed page 376 · visual evidence · lines 1824–1824 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|PDF page 401]]

> Page inventory records 0 embedded image placements and 79 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|View original page]]

<!-- kg-data
{
  "id": "raschka-reasoningbook-appe",
  "raw": "Raschka — Reasoning Model — APPE Batching and throughput-oriented execution.md",
  "title": "Raschka · Batching and throughput-oriented execution (PDF 390–401)",
  "source_kind": "book",
  "published": "2026",
  "pdf": {
    "path": "AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf",
    "sha256": "907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75",
    "first": 390,
    "last": 401
  },
  "entities": {
    "raschka-reasoningbook-appe": [
      "Batching and throughput-oriented execution",
      "artifact",
      "The batching and throughput-oriented execution section in Raschka’s Build a Reasoning Model (From Scratch)."
    ],
    "raschka-reasoningbook-listing-e-1": [
      "Listing E.1 — Single-example generation",
      "artifact",
      "Code listing E.1 in the supplied textbook: Single-example generation"
    ],
    "raschka-reasoningbook-listing-e-2": [
      "Listing E.2 — shows the corresponding batched version. The overall workflow is similar, but now we switch to reasoning_from_scratch.qwen3_batche",
      "artifact",
      "Code listing E.2 in the supplied textbook: shows the corresponding batched version. The overall workflow is similar, but now we switch to reasoning_from_scratch.qwen3_batched, tokenize both prompts up front, left-pad them to the same length, and generate them together."
    ],
    "raschka-reasoningbook-listing-e-3": [
      "Listing E.3 — Downloading the single-example evaluation script",
      "artifact",
      "Code listing E.3 in the supplied textbook: Downloading the single-example evaluation script"
    ],
    "raschka-reasoningbook-listing-e-4": [
      "Listing E.4 — Downloading the evaluation script with batch support",
      "artifact",
      "Code listing E.4 in the supplied textbook: Downloading the evaluation script with batch support"
    ],
    "raschka-reasoningbook-listing-e-5": [
      "Listing E.5 — Downloading self-consistency sampling with batch support",
      "artifact",
      "Code listing E.5 in the supplied textbook: Downloading self-consistency sampling with batch support"
    ],
    "raschka-reasoningbook-listing-e-6": [
      "Listing E.6 — Downloading the RLVR script with batch support",
      "artifact",
      "Code listing E.6 in the supplied textbook: Downloading the RLVR script with batch support"
    ],
    "raschka-reasoningbook-listing-e-7": [
      "Listing E.7 — Downloading the distillation script with batch support",
      "artifact",
      "Code listing E.7 in the supplied textbook: Downloading the distillation script with batch support"
    ],
    "llm-batched-inference": [
      "Batched LLM inference",
      "method",
      "Process multiple prompts or multiple samples together for throughput."
    ],
    "llm-padding-mask": [
      "Padding-aware attention mask",
      "rule",
      "Mask padded positions while retaining causal attention over real tokens."
    ],
    "llm-batch-early-stop": [
      "Early-stop batched generation",
      "method",
      "Remove finished sequences from the active generation batch after EOS."
    ],
    "raschka-qwen3-batched": [
      "Qwen3 padding-aware batched model",
      "implementation",
      "Companion implementation of Qwen3 with padding-aware masking and batched generation."
    ],
    "raschka-batch-performance": [
      "Batched versus sequential runtime comparison",
      "experiment",
      "Compares runtime and RAM of evaluation, sampling, GRPO rollouts and distillation on the book’s hardware."
    ]
  },
  "claims": [
    [
      "build-reasoning-model-book",
      "contains",
      "raschka-reasoningbook-appe",
      "description",
      [
        "r01",
        "r02"
      ],
      {
        "section": "appe"
      }
    ],
    [
      "raschka-reasoningbook-appe",
      "contains",
      "raschka-reasoningbook-listing-e-1",
      "description",
      [
        "r47"
      ],
      {
        "listing": "E.1"
      }
    ],
    [
      "raschka-reasoningbook-appe",
      "contains",
      "raschka-reasoningbook-listing-e-2",
      "description",
      [
        "r57"
      ],
      {
        "listing": "E.2"
      }
    ],
    [
      "raschka-reasoningbook-appe",
      "contains",
      "raschka-reasoningbook-listing-e-3",
      "description",
      [
        "r175"
      ],
      {
        "listing": "E.3"
      }
    ],
    [
      "raschka-reasoningbook-appe",
      "contains",
      "raschka-reasoningbook-listing-e-4",
      "description",
      [
        "r182"
      ],
      {
        "listing": "E.4"
      }
    ],
    [
      "raschka-reasoningbook-appe",
      "contains",
      "raschka-reasoningbook-listing-e-5",
      "description",
      [
        "r194"
      ],
      {
        "listing": "E.5"
      }
    ],
    [
      "raschka-reasoningbook-appe",
      "contains",
      "raschka-reasoningbook-listing-e-6",
      "description",
      [
        "r204"
      ],
      {
        "listing": "E.6"
      }
    ],
    [
      "raschka-reasoningbook-appe",
      "contains",
      "raschka-reasoningbook-listing-e-7",
      "description",
      [
        "r214"
      ],
      {
        "listing": "E.7"
      }
    ],
    [
      "llm-batched-inference",
      "uses",
      "llm-padding-mask",
      "description",
      [
        "r40",
        "r147",
        "r174"
      ],
      {}
    ],
    [
      "raschka-qwen3-batched",
      "implements",
      "llm-batched-inference",
      "description",
      [
        "r45",
        "r57"
      ],
      {}
    ],
    [
      "llm-batched-inference",
      "has_value",
      {
        "value": "Single-example generation favors simplicity, debugability and latency, while batching improves aggregate throughput by running rows in parallel, subject to available memory and hardware utilization. Tokenize prompts, left-pad to common length, use rectangular tensor with padding-aware execution, then decode each row through first EOS. Example problems 2+2? and 3+3=6? produce 4 and 6.",
        "datatype": "text"
      },
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r06",
        "r07",
        "r08",
        "r09",
        "r10",
        "r11",
        "r12",
        "r14",
        "r15",
        "r16",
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
        "r40",
        "r41",
        "r42",
        "r43",
        "r44",
        "r45",
        "r46",
        "r47",
        "r48",
        "r49",
        "r50",
        "r52",
        "r53",
        "r54",
        "r55",
        "r56",
        "r57",
        "r58",
        "r59",
        "r60",
        "r61",
        "r63",
        "r64",
        "r65",
        "r66",
        "r67"
      ],
      {
        "listings": "E.1–E.2",
        "figure": "E.1"
      }
    ],
    [
      "llm-batch-early-stop",
      "uses",
      "llm-eos-token",
      "description",
      [
        "r68",
        "r69",
        "r71",
        "r118"
      ],
      {}
    ],
    [
      "llm-batch-early-stop",
      "has_value",
      {
        "value": "Regular generate_text_basic_batched_cache forces completed rows to generate EOS until all finish, then truncates extra results. The _stop variant removes completed rows from the active batch and reduces unnecessary decoding work; conceptually the three strategies are sequential, fixed batch and shrinking active batch.",
        "datatype": "text"
      },
      "description",
      [
        "r68",
        "r69",
        "r70",
        "r71",
        "r72",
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
        "r91",
        "r92",
        "r93",
        "r94",
        "r95",
        "r96",
        "r97",
        "r98",
        "r99",
        "r100",
        "r101",
        "r102",
        "r103",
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
        "r122"
      ],
      {
        "figure": "E.2"
      }
    ],
    [
      "llm-padding-mask",
      "uses",
      "qwen3-causal-mask",
      "description",
      [
        "r146",
        "r148",
        "r174"
      ],
      {}
    ],
    [
      "llm-padding-mask",
      "has_value",
      {
        "value": "For single example 2+2? input IDs [17,10,17,30], use upper-triangular future-token mask. In a mixed-length batch, left-pad shorter row, track positions in attn_mask (True = padding in code), combine with causal mask so real tokens cannot attend to padding. Figure E.4 shows a six-position row with two padded positions and an ordinary causal mask for a full-length row.",
        "datatype": "text"
      },
      "description",
      [
        "r73",
        "r74",
        "r75",
        "r76",
        "r119",
        "r120",
        "r121",
        "r124",
        "r125",
        "r126",
        "r127",
        "r128",
        "r129",
        "r130",
        "r131",
        "r132",
        "r133",
        "r134",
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
        "r148",
        "r149",
        "r152",
        "r154",
        "r155",
        "r156",
        "r157",
        "r158",
        "r159",
        "r160",
        "r161",
        "r162",
        "r163",
        "r164",
        "r165",
        "r166",
        "r167",
        "r168",
        "r169",
        "r170",
        "r171",
        "r172",
        "r173",
        "r174",
        "r179"
      ],
      {
        "figures": "E.3–E.4"
      }
    ],
    [
      "raschka-evaluate-math500-stream",
      "uses",
      "llm-batched-inference",
      "description",
      [
        "r175",
        "r182",
        "r185"
      ],
      {
        "variant": "evaluate_math500_batched.py"
      }
    ],
    [
      "raschka-qwen3-batched",
      "has_value",
      {
        "value": "Batched evaluator supports unrelated problem lengths (e.g., --batch_size 64). Self-consistency repeats a single prompt num_samples times (no padding) and uses temperature/top-p diversity; GRPO similarly batches rollouts for one prompt, e.g., 8 rollouts at batch size 4. Self-refinement has sequential dependence across critique iterations. Distillation needs padded mixed-length examples with answer-only loss masking, e.g., batch size 32 if memory permits. Companion scripts are provided for all these workloads.",
        "datatype": "text"
      },
      "description",
      [
        "r150",
        "r151",
        "r175",
        "r176",
        "r177",
        "r178",
        "r181",
        "r182",
        "r183",
        "r184",
        "r185",
        "r186",
        "r187",
        "r188",
        "r189",
        "r190",
        "r191",
        "r192",
        "r193",
        "r194",
        "r195",
        "r196",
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
        "r222"
      ],
      {
        "listings": "E.3–E.7"
      }
    ],
    [
      "raschka-batch-performance",
      "compares",
      "llm-batched-inference",
      "description",
      [
        "r224",
        "r231",
        "r240"
      ],
      {}
    ],
    [
      "raschka-batch-performance",
      "has_value",
      {
        "value": "Table E.1 reports RAM and H100 runtime and DGX Spark runtime (minutes) in that order: evaluate single (1.8 GB,90 min,174 min), batch64 (23.39 GB,16,108); self-consistency single (1.79 GB,252,340), batch3 (2.45 GB,129,243); GRPO single (43.35 GB,68,63), batch4 (44.91 GB,19,23); distill single (8.29 GB,10,32), batch4 (8.34 GB,9,28). The book observes throughput gains with greater RAM and smaller gains on distillation in this comparison.",
        "datatype": "text"
      },
      "reported",
      [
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
        "r236",
        "r237",
        "r238",
        "r239",
        "r240",
        "r241"
      ],
      {
        "table": "E.1"
      }
    ],
    [
      "raschka-reasoningbook-listing-e-2",
      "contains",
      "raschka-qwen3-batched",
      "description",
      [
        "r58",
        "r60",
        "r64"
      ],
      {
        "scope": "Printed implementation or calculation in the listing."
      }
    ]
  ],
  "dispositions": {
    "r13": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r39": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r51": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r62": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r77": [
      "metadata",
      "Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved."
    ],
    "r78": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r123": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r153": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r180": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r197": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r211": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r223": [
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
  "raw_sha256": "f963b42e24a96198bf49ed04c4ceaebee197c7ff729c4a096395983de7e7a949",
  "summary_sha256": "632dfbb83ca24ea16910aa51d76bbd2d66d124dcd332b7877d1ce90bf5df7b12"
}
-->
