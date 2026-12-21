---
type: kg-source
kg_id: raschka-reasoningbook-appd
document_key: "pdf:907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75"
raw_sha256: 8d93927d7ebf319365fba25772085e770f26c3d0c1612751e67200df03012568
summary_sha256: 26e98ed4e4a052bb1a7eae754ceb1fd9c4eaaa10d616980495bba360d157b9c2
source_kind: book
tags: ["kg/source", "source/book", "topic/reasoning-models", "topic/model-serving"]
source_url: null
published: "2026"
---
# Raschka · Using larger LLMs (PDF 383–389)

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Raw note]] · [[AI Engineer - Structured/Raschka — Reasoning Model — APPD Using larger LLMs|Structured note]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF pages 383–389]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/build-reasoning-model-book|Build a Reasoning Model (From Scratch)]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appd|Using larger LLMs]] · description · section = appd · [[#Evidence r01|r01]] ^a-6b5058994f1e
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appd|Using larger LLMs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-d-1|Listing D.1 — Downloading model weights]] · description · listing = D.1 · [[#Evidence r81|r81]] ^a-9ccd8faffa7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appd|Using larger LLMs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-d-2|Listing D.2 — Loading weights into Qwen3Model]] · description · listing = D.2 · [[#Evidence r85|r85]] ^a-5715cd9a7ef2
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appd|Using larger LLMs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-d-3|Listing D.3 — Loading the base tokenizer]] · description · listing = D.3 · [[#Evidence r93|r93]] ^a-00198713fce6
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appd|Using larger LLMs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-d-4|Listing D.4 — Generating text]] · description · listing = D.4 · [[#Evidence r98|r98]] ^a-44e948915097
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appd|Using larger LLMs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-d-5|Listing D.5 — Loading the reasoning tokenizer]] · description · listing = D.5 · [[#Evidence r113|r113]] ^a-290722b8229b
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · size = 0.6B · [[#Evidence r53|r53]] [[#Evidence r55|r55]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] ^a-4cb73165a5c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-1-7b|Qwen3 1.7B]] · description · size = 1.7B · [[#Evidence r15|r15]] [[#Evidence r25|r25]] [[#Evidence r53|r53]] [[#Evidence r55|r55]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] ^a-e1ddcf08b20a
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · description · size = 4B · [[#Evidence r16|r16]] [[#Evidence r26|r26]] [[#Evidence r53|r53]] [[#Evidence r55|r55]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] ^a-b25e3b1862b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-8b|Qwen3 8B]] · description · size = 8B · [[#Evidence r17|r17]] [[#Evidence r27|r27]] [[#Evidence r53|r53]] [[#Evidence r55|r55]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] ^a-a54f64ea1773
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-14b|Qwen3 14B]] · description · size = 14B · [[#Evidence r18|r18]] [[#Evidence r28|r28]] [[#Evidence r53|r53]] [[#Evidence r55|r55]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] ^a-dacdcddb9688
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-32b|Qwen3 32B]] · description · size = 32B · [[#Evidence r19|r19]] [[#Evidence r29|r29]] [[#Evidence r53|r53]] [[#Evidence r55|r55]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] ^a-8afbe3442749
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-model-scaling|Qwen3 dense model size comparison]] **has value** Dense sizes 0.6/1.7/4/8/14/32B have embedding widths [1024,2048,2560,4096,5120,5120], block counts [28,28,32,28,40,64], query heads [16,16,32,32,40,64], FF hidden widths [3072,6144,9728,12288,17408,25600]. Estimated BF16 weight memory for 1.7/4/8/14/32B [3.4,8,16,28,64] GB; actual runtime consumes additional activations, buffers, KV cache and potentially duplicate tensors when loading. Same dense architecture pattern; MoE variants need a different implementation. · description · tables = D.1–D.2 · figure = D.1 · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r70|r70]] ^a-8415ac0b9417
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-hf-weight-loading|Hugging Face checkpoint loading for Qwen3]] **has value** For official Qwen3 4B-Base, download snapshot to dedicated folder using download_from_huggingface_from_snapshots; support single or sharded safetensors. Create Qwen3Model(QWEN3_CONFIG_4B), map official tensor names via load_hf_weights_into_qwen, transfer to device and set eval. Copy tokenizer.json to tokenizer-base.json if needed, use unwrapped base tokenizer and the same cached text generation. Use the reasoning variant checkpoint and tokenizer with chat template, generation prompt and thinking enabled for reasoning. Same process applies to other supported dense sizes. · description · listings = D.1–D.5 · [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] ^a-2a707987f6eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-hf-weight-loading|Hugging Face checkpoint loading for Qwen3]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] · description · [[#Evidence r89|r89]] [[#Evidence r90|r90]] ^a-3a240e4bcbee
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-hf-weight-loading|Hugging Face checkpoint loading for Qwen3]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · description · [[#Evidence r80|r80]] [[#Evidence r82|r82]] [[#Evidence r89|r89]] ^a-46e67de5ce21
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-d-2|Listing D.2 — Loading weights into Qwen3Model]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-hf-weight-loading|Hugging Face checkpoint loading for Qwen3]] · description · scope = Printed implementation or calculation in the listing. · [[#Evidence r85|r85]] [[#Evidence r89|r89]] ^a-c5db2b62a24e

## Coverage

- r01 · Raw 5–8 · PDF page 383 · printed page 358 · b01 · [[#Evidence r01|evidence]] for [[#^a-6b5058994f1e|a-6b5058994f1e]]
- r02 · Raw 12–18 · PDF page 383 · printed page 358 · b02 · [[#Evidence r02|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r03 · Raw 22–25 · PDF page 383 · printed page 358 · b03 · [[#Evidence r03|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r04 · Raw 29–31 · PDF page 383 · printed page 358 · b04 · [[#Evidence r04|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r05 · Raw 35–37 · PDF page 383 · printed page 358 · b05 · [[#Evidence r05|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r06 · Raw 41–43 · PDF page 383 · printed page 358 · b06 · [[#Evidence r06|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r07 · Raw 47–51 · PDF page 383 · printed page 358 · b07 · [[#Evidence r07|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r08 · Raw 55–58 · PDF page 383 · printed page 358 · b08 · [[#Evidence r08|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r09 · Raw 62–67 · PDF page 383 · printed page 358 · b09 · [[#Evidence r09|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r10 · Raw 71–73 · PDF page 383 · printed page 358 · b10 · [[#Evidence r10|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r11 · Raw 77–77 · PDF page 383 · printed page 358 · visual evidence · [[#Evidence r11|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r12 · Raw 81–85 · PDF page 384 · printed page 359 · b01 · navigation · Running header or printed page number at the page margin.
- r13 · Raw 89–91 · PDF page 384 · printed page 359 · b02 · [[#Evidence r13|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r14 · Raw 95–98 · PDF page 384 · printed page 359 · b03 · [[#Evidence r14|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r15 · Raw 102–105 · PDF page 384 · printed page 359 · b04 · [[#Evidence r15|evidence]] for [[#^a-e1ddcf08b20a|a-e1ddcf08b20a]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r16 · Raw 109–112 · PDF page 384 · printed page 359 · b05 · [[#Evidence r16|evidence]] for [[#^a-b25e3b1862b7|a-b25e3b1862b7]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r17 · Raw 116–119 · PDF page 384 · printed page 359 · b06 · [[#Evidence r17|evidence]] for [[#^a-a54f64ea1773|a-a54f64ea1773]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r18 · Raw 123–126 · PDF page 384 · printed page 359 · b07 · [[#Evidence r18|evidence]] for [[#^a-dacdcddb9688|a-dacdcddb9688]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r19 · Raw 130–133 · PDF page 384 · printed page 359 · b08 · [[#Evidence r19|evidence]] for [[#^a-8afbe3442749|a-8afbe3442749]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r20 · Raw 137–143 · PDF page 384 · printed page 359 · b09 · [[#Evidence r20|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r21 · Raw 147–155 · PDF page 384 · printed page 359 · b10 · [[#Evidence r21|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r22 · Raw 159–163 · PDF page 384 · printed page 359 · b11 · [[#Evidence r22|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r23 · Raw 167–169 · PDF page 384 · printed page 359 · b12 · [[#Evidence r23|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r24 · Raw 173–176 · PDF page 384 · printed page 359 · b13 · [[#Evidence r24|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r25 · Raw 180–183 · PDF page 384 · printed page 359 · b14 · [[#Evidence r25|evidence]] for [[#^a-e1ddcf08b20a|a-e1ddcf08b20a]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r26 · Raw 187–190 · PDF page 384 · printed page 359 · b15 · [[#Evidence r26|evidence]] for [[#^a-b25e3b1862b7|a-b25e3b1862b7]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r27 · Raw 194–197 · PDF page 384 · printed page 359 · b16 · [[#Evidence r27|evidence]] for [[#^a-a54f64ea1773|a-a54f64ea1773]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r28 · Raw 201–204 · PDF page 384 · printed page 359 · b17 · [[#Evidence r28|evidence]] for [[#^a-dacdcddb9688|a-dacdcddb9688]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r29 · Raw 208–211 · PDF page 384 · printed page 359 · b18 · [[#Evidence r29|evidence]] for [[#^a-8afbe3442749|a-8afbe3442749]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r30 · Raw 215–223 · PDF page 384 · printed page 359 · b19 · [[#Evidence r30|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r31 · Raw 227–227 · PDF page 384 · printed page 359 · visual evidence · [[#Evidence r31|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r32 · Raw 231–234 · PDF page 385 · printed page 360 · b01 · navigation · Running header or printed page number at the page margin.
- r33 · Raw 238–240 · PDF page 385 · printed page 360 · b02 · [[#Evidence r33|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r34 · Raw 244–247 · PDF page 385 · printed page 360 · b03 · [[#Evidence r34|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r35 · Raw 251–253 · PDF page 385 · printed page 360 · b04 · [[#Evidence r35|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r36 · Raw 257–259 · PDF page 385 · printed page 360 · b05 · [[#Evidence r36|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r37 · Raw 263–265 · PDF page 385 · printed page 360 · b06 · [[#Evidence r37|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r38 · Raw 269–271 · PDF page 385 · printed page 360 · b07 · [[#Evidence r38|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r39 · Raw 275–277 · PDF page 385 · printed page 360 · b08 · [[#Evidence r39|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r40 · Raw 281–283 · PDF page 385 · printed page 360 · b09 · [[#Evidence r40|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r41 · Raw 287–289 · PDF page 385 · printed page 360 · b10 · [[#Evidence r41|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r42 · Raw 293–295 · PDF page 385 · printed page 360 · b11 · [[#Evidence r42|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r43 · Raw 299–301 · PDF page 385 · printed page 360 · b12 · [[#Evidence r43|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r44 · Raw 305–307 · PDF page 385 · printed page 360 · b13 · [[#Evidence r44|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r45 · Raw 311–313 · PDF page 385 · printed page 360 · b14 · [[#Evidence r45|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r46 · Raw 317–322 · PDF page 385 · printed page 360 · b15 · [[#Evidence r46|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r47 · Raw 326–328 · PDF page 385 · printed page 360 · b16 · [[#Evidence r47|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r48 · Raw 332–334 · PDF page 385 · printed page 360 · b17 · [[#Evidence r48|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r49 · Raw 338–340 · PDF page 385 · printed page 360 · b18 · [[#Evidence r49|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r50 · Raw 344–347 · PDF page 385 · printed page 360 · b19 · [[#Evidence r50|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r51 · Raw 351–353 · PDF page 385 · printed page 360 · b20 · [[#Evidence r51|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r52 · Raw 357–359 · PDF page 385 · printed page 360 · b21 · [[#Evidence r52|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r53 · Raw 363–370 · PDF page 385 · printed page 360 · b22 · [[#Evidence r53|evidence]] for [[#^a-4cb73165a5c4|a-4cb73165a5c4]] [[#^a-e1ddcf08b20a|a-e1ddcf08b20a]] [[#^a-b25e3b1862b7|a-b25e3b1862b7]] [[#^a-a54f64ea1773|a-a54f64ea1773]] [[#^a-dacdcddb9688|a-dacdcddb9688]] [[#^a-8afbe3442749|a-8afbe3442749]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r54 · Raw 374–376 · PDF page 385 · printed page 360 · b23 · [[#Evidence r54|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r55 · Raw 380–387 · PDF page 385 · printed page 360 · b24 · [[#Evidence r55|evidence]] for [[#^a-4cb73165a5c4|a-4cb73165a5c4]] [[#^a-e1ddcf08b20a|a-e1ddcf08b20a]] [[#^a-b25e3b1862b7|a-b25e3b1862b7]] [[#^a-a54f64ea1773|a-a54f64ea1773]] [[#^a-dacdcddb9688|a-dacdcddb9688]] [[#^a-8afbe3442749|a-8afbe3442749]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r56 · Raw 391–393 · PDF page 385 · printed page 360 · b25 · [[#Evidence r56|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r57 · Raw 397–399 · PDF page 385 · printed page 360 · b26 · [[#Evidence r57|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r58 · Raw 403–405 · PDF page 385 · printed page 360 · b27 · [[#Evidence r58|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r59 · Raw 409–412 · PDF page 385 · printed page 360 · b28 · [[#Evidence r59|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r60 · Raw 416–418 · PDF page 385 · printed page 360 · b29 · [[#Evidence r60|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r61 · Raw 422–424 · PDF page 385 · printed page 360 · b30 · [[#Evidence r61|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r62 · Raw 428–433 · PDF page 385 · printed page 360 · b31 · [[#Evidence r62|evidence]] for [[#^a-4cb73165a5c4|a-4cb73165a5c4]] [[#^a-e1ddcf08b20a|a-e1ddcf08b20a]] [[#^a-b25e3b1862b7|a-b25e3b1862b7]] [[#^a-a54f64ea1773|a-a54f64ea1773]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r63 · Raw 437–444 · PDF page 385 · printed page 360 · b32 · [[#Evidence r63|evidence]] for [[#^a-4cb73165a5c4|a-4cb73165a5c4]] [[#^a-e1ddcf08b20a|a-e1ddcf08b20a]] [[#^a-b25e3b1862b7|a-b25e3b1862b7]] [[#^a-a54f64ea1773|a-a54f64ea1773]] [[#^a-dacdcddb9688|a-dacdcddb9688]] [[#^a-8afbe3442749|a-8afbe3442749]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r64 · Raw 448–451 · PDF page 385 · printed page 360 · b33 · [[#Evidence r64|evidence]] for [[#^a-dacdcddb9688|a-dacdcddb9688]] [[#^a-8afbe3442749|a-8afbe3442749]] [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r65 · Raw 455–457 · PDF page 385 · printed page 360 · b34 · [[#Evidence r65|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r66 · Raw 461–464 · PDF page 385 · printed page 360 · b35 · [[#Evidence r66|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r67 · Raw 468–472 · PDF page 385 · printed page 360 · b36 · [[#Evidence r67|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r68 · Raw 476–478 · PDF page 385 · printed page 360 · b37 · [[#Evidence r68|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r69 · Raw 482–484 · PDF page 385 · printed page 360 · b38 · [[#Evidence r69|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r70 · Raw 488–488 · PDF page 385 · printed page 360 · visual evidence · [[#Evidence r70|evidence]] for [[#^a-8415ac0b9417|a-8415ac0b9417]]
- r71 · Raw 492–496 · PDF page 386 · printed page 361 · b01 · navigation · Running header or printed page number at the page margin.
- r72 · Raw 500–503 · PDF page 386 · printed page 361 · b02 · [[#Evidence r72|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r73 · Raw 507–509 · PDF page 386 · printed page 361 · b03 · [[#Evidence r73|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r74 · Raw 513–516 · PDF page 386 · printed page 361 · b04 · [[#Evidence r74|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r75 · Raw 520–522 · PDF page 386 · printed page 361 · b05 · [[#Evidence r75|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r76 · Raw 526–528 · PDF page 386 · printed page 361 · b06 · [[#Evidence r76|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r77 · Raw 532–534 · PDF page 386 · printed page 361 · b07 · [[#Evidence r77|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r78 · Raw 538–543 · PDF page 386 · printed page 361 · b08 · [[#Evidence r78|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r79 · Raw 547–550 · PDF page 386 · printed page 361 · b09 · [[#Evidence r79|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r80 · Raw 554–558 · PDF page 386 · printed page 361 · b10 · [[#Evidence r80|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]] [[#^a-46e67de5ce21|a-46e67de5ce21]]
- r81 · Raw 562–564 · PDF page 386 · printed page 361 · b11 · [[#Evidence r81|evidence]] for [[#^a-9ccd8faffa7f|a-9ccd8faffa7f]] [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r82 · Raw 568–583 · PDF page 386 · printed page 361 · b12 · [[#Evidence r82|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]] [[#^a-46e67de5ce21|a-46e67de5ce21]]
- r83 · Raw 587–591 · PDF page 386 · printed page 361 · b13 · [[#Evidence r83|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r84 · Raw 595–598 · PDF page 386 · printed page 361 · b14 · [[#Evidence r84|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r85 · Raw 602–604 · PDF page 386 · printed page 361 · b15 · [[#Evidence r85|evidence]] for [[#^a-5715cd9a7ef2|a-5715cd9a7ef2]] [[#^a-2a707987f6eb|a-2a707987f6eb]] [[#^a-c5db2b62a24e|a-c5db2b62a24e]]
- r86 · Raw 608–611 · PDF page 386 · printed page 361 · b16 · [[#Evidence r86|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r87 · Raw 615–615 · PDF page 386 · printed page 361 · visual evidence · [[#Evidence r87|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r88 · Raw 619–622 · PDF page 387 · printed page 362 · b01 · navigation · Running header or printed page number at the page margin.
- r89 · Raw 626–643 · PDF page 387 · printed page 362 · b02 · [[#Evidence r89|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]] [[#^a-3a240e4bcbee|a-3a240e4bcbee]] [[#^a-46e67de5ce21|a-46e67de5ce21]] [[#^a-c5db2b62a24e|a-c5db2b62a24e]]
- r90 · Raw 647–651 · PDF page 387 · printed page 362 · b03 · [[#Evidence r90|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]] [[#^a-3a240e4bcbee|a-3a240e4bcbee]]
- r91 · Raw 655–658 · PDF page 387 · printed page 362 · b04 · [[#Evidence r91|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r92 · Raw 662–664 · PDF page 387 · printed page 362 · b05 · [[#Evidence r92|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r93 · Raw 668–670 · PDF page 387 · printed page 362 · b06 · [[#Evidence r93|evidence]] for [[#^a-00198713fce6|a-00198713fce6]] [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r94 · Raw 674–685 · PDF page 387 · printed page 362 · b07 · [[#Evidence r94|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r95 · Raw 689–691 · PDF page 387 · printed page 362 · b08 · [[#Evidence r95|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r96 · Raw 695–698 · PDF page 387 · printed page 362 · b09 · [[#Evidence r96|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r97 · Raw 702–705 · PDF page 387 · printed page 362 · b10 · [[#Evidence r97|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r98 · Raw 709–711 · PDF page 387 · printed page 362 · b11 · [[#Evidence r98|evidence]] for [[#^a-44e948915097|a-44e948915097]] [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r99 · Raw 715–722 · PDF page 387 · printed page 362 · b12 · [[#Evidence r99|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r100 · Raw 726–726 · PDF page 387 · printed page 362 · visual evidence · [[#Evidence r100|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r101 · Raw 730–734 · PDF page 388 · printed page 363 · b01 · navigation · Running header or printed page number at the page margin.
- r102 · Raw 738–751 · PDF page 388 · printed page 363 · b02 · [[#Evidence r102|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r103 · Raw 755–758 · PDF page 388 · printed page 363 · b03 · [[#Evidence r103|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r104 · Raw 762–764 · PDF page 388 · printed page 363 · b04 · [[#Evidence r104|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r105 · Raw 768–773 · PDF page 388 · printed page 363 · b05 · [[#Evidence r105|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r106 · Raw 777–781 · PDF page 388 · printed page 363 · b06 · [[#Evidence r106|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r107 · Raw 785–788 · PDF page 388 · printed page 363 · b07 · [[#Evidence r107|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r108 · Raw 792–796 · PDF page 388 · printed page 363 · b08 · [[#Evidence r108|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r109 · Raw 800–803 · PDF page 388 · printed page 363 · b09 · [[#Evidence r109|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r110 · Raw 807–809 · PDF page 388 · printed page 363 · b10 · [[#Evidence r110|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r111 · Raw 813–815 · PDF page 388 · printed page 363 · b11 · [[#Evidence r111|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r112 · Raw 819–821 · PDF page 388 · printed page 363 · b12 · [[#Evidence r112|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r113 · Raw 825–827 · PDF page 388 · printed page 363 · b13 · [[#Evidence r113|evidence]] for [[#^a-290722b8229b|a-290722b8229b]] [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r114 · Raw 831–838 · PDF page 388 · printed page 363 · b14 · [[#Evidence r114|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r115 · Raw 842–845 · PDF page 388 · printed page 363 · b15 · [[#Evidence r115|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r116 · Raw 849–849 · PDF page 388 · printed page 363 · visual evidence · [[#Evidence r116|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r117 · Raw 853–856 · PDF page 389 · printed page 364 · b01 · navigation · Running header or printed page number at the page margin.
- r118 · Raw 860–863 · PDF page 389 · printed page 364 · b02 · [[#Evidence r118|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r119 · Raw 867–870 · PDF page 389 · printed page 364 · b03 · [[#Evidence r119|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r120 · Raw 874–877 · PDF page 389 · printed page 364 · b04 · [[#Evidence r120|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r121 · Raw 881–884 · PDF page 389 · printed page 364 · b05 · [[#Evidence r121|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r122 · Raw 888–894 · PDF page 389 · printed page 364 · b06 · [[#Evidence r122|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- r123 · Raw 898–903 · PDF page 389 · printed page 364 · b07 · [[#Evidence r123|evidence]] for [[#^a-2a707987f6eb|a-2a707987f6eb]]
- s01 · Structured 3–3 · Using larger LLMs · navigation · Book index and original PDF link.
- s02 · Structured 5–5 · Using larger LLMs · navigation · Book index and original PDF link.

### Evidence r01

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b01 · lines 5–8 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> appendix D
> Using larger LLMs
> ````

### Evidence r02

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b02 · lines 12–18 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> This book uses the 0.6-billion-parameter (0.6B) Qwen3 base model because it is the 
> smallest model in the Qwen3 family and therefore the easiest to run on consumer 
> hardware. But the same Qwen3Model implementation from appendix C is not limited 
> to the 0.6B checkpoint. We can also use it to load larger Qwen3 checkpoints with 
> the same PyTorch code we built from scratch. 
> ````

### Evidence r03

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b03 · lines 22–25 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> In practice, this means that once we understand how to work with the 0.6B model, 
> moving to a larger model mainly involves three changes:
> ````

### Evidence r04

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b04 · lines 29–31 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> ¡ Selecting the matching configuration dictionary
> ````

### Evidence r05

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b05 · lines 35–37 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> ¡ Downloading the larger checkpoint from Hugging Face
> ````

### Evidence r06

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b06 · lines 41–43 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> ¡ Loading the appropriate tokenizer for the base or reasoning variant
> ````

### Evidence r07

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b07 · lines 47–51 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> This appendix illustrates this process using the Qwen3 4B model as an example 
> because it is meaningfully stronger than the 0.6B model while still being easier to 
> handle than the larger 8B, 14B, and 32B variants.
> ````

### Evidence r08

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b08 · lines 55–58 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> D.1	
> Larger dense Qwen3 configurations
> ````

### Evidence r09

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b09 · lines 62–67 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> The book’s repository includes configuration dictionaries for several larger Qwen3 
> models in the reasoning_from_scratch.appendix_c Python library, listed in table 
> D.1. You can also view the source code directly at https://github.com/rasbt/
> reasoning-from-scratch/blob/main/reasoning_from_scratch/appendix_c.py.
> ````

### Evidence r10

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · b10 · lines 71–73 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> ````text
> 358
> ````

### Evidence r11

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 383 · printed page 358 · visual evidence · lines 77–77 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|PDF page 383]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|View original page]]

### Evidence r13

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b02 · lines 89–91 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> Table D.1  Qwen3 configurations (larger than 0.6B)
> ````

### Evidence r14

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b03 · lines 95–98 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> Model size
> Configuration Python dictionary
> ````

### Evidence r15

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b04 · lines 102–105 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 1.7B
> QWEN3_CONFIG_1_7B
> ````

### Evidence r16

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b05 · lines 109–112 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 4B
> QWEN3_CONFIG_4B
> ````

### Evidence r17

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b06 · lines 116–119 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 8B
> QWEN3_CONFIG_8B
> ````

### Evidence r18

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b07 · lines 123–126 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 14B
> QWEN3_CONFIG_14B
> ````

### Evidence r19

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b08 · lines 130–133 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 32B
> QWEN3_CONFIG_32B
> ````

### Evidence r20

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b09 · lines 137–143 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> The models listed in table D.1 are the dense Qwen3 variants, similar to the Qwen3 
> 0.6B model used in the book and discussed in appendix C. Here, “dense” means these 
> are not the sparse mixture-of-experts (MoE) variants of Qwen3. MoE models are not 
> supported by this book’s code, but a from-scratch implementation is available here: 
> https://github.com/rasbt/LLMs-from-scratch/tree/main/ch05/11_qwen3.
> ````

### Evidence r21

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b10 · lines 147–155 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> Figure D.1 summarizes the differences between the models in table D.1 more visu­
> ally. As you can see, the different Qwen3 size variants all use the same overall archi­
> tecture pattern as the 0.6B model from appendix C. They still use token embeddings, 
> grouped-query attention, rotary position embeddings, feedforward layers, and RMS 
> normalization. The differences involve the model dimensions, such as the embedding 
> size, the number of layers, the number of attention heads, and the feedforward hidden 
> dimension.
> ````

### Evidence r22

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b11 · lines 159–163 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> Table D.2 lists the estimated memory requirements for loading the models into RAM 
> (and GPU RAM). As a rough lower bound, storing weights in bfloat16 precision (the 
> common default for LLMs) requires about 2 bytes per parameter.
> ````

### Evidence r23

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b12 · lines 167–169 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> Table D.2  Qwen3 model sizes
> ````

### Evidence r24

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b13 · lines 173–176 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> Model size
> Approximate memory for weights in bfloat16
> ````

### Evidence r25

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b14 · lines 180–183 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 1.7B
> About 3.4 GB
> ````

### Evidence r26

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b15 · lines 187–190 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 4B
> About 8 GB
> ````

### Evidence r27

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b16 · lines 194–197 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 8B
> About 16 GB
> ````

### Evidence r28

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b17 · lines 201–204 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 14B
> About 28 GB
> ````

### Evidence r29

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b18 · lines 208–211 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> 32B
> About 64 GB
> ````

### Evidence r30

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · b19 · lines 215–223 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> ````text
> The numbers in table D.2 are only approximate lower bounds for the weights themselves. 
> Actual runtime memory use is higher because we also need memory for activations, 
> temporary buffers, the KV cache, and so on. In addition, model loading can temporar­
> ily increase memory use because tensors may exist in more than one place while they 
> are being copied into the Qwen3Model instance. See the supplementary materials for my 
> Build A Large Language Model (From Scratch) book for more details: https://github.com/
> rasbt/LLMs-from-scratch/tree/main/ch05/08_memory_efficient_weight_loading.
> ````

### Evidence r31

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 384 · printed page 359 · visual evidence · lines 227–227 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|PDF page 384]]

> Page inventory records 0 embedded image placements and 26 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|View original page]]

### Evidence r33

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b02 · lines 238–240 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Qwen3 (Dense)
> ````

### Evidence r34

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b03 · lines 244–247 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Vocabulary size
> of 151,000
> ````

### Evidence r35

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b04 · lines 251–253 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Linear output layer
> ````

### Evidence r36

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b05 · lines 257–259 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Linear layer
> ````

### Evidence r37

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b06 · lines 263–265 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Final RMSNorm
> ````

### Evidence r38

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b07 · lines 269–271 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> ×
> ````

### Evidence r39

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b08 · lines 275–277 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Linear layer
> ````

### Evidence r40

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b09 · lines 281–283 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> SiLU activation
> ````

### Evidence r41

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b10 · lines 287–289 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> +
> ````

### Evidence r42

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b11 · lines 293–295 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Linear layer
> ````

### Evidence r43

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b12 · lines 299–301 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Feedforward
> ````

### Evidence r44

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b13 · lines 305–307 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> RMSNorm 2
> ````

### Evidence r45

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b14 · lines 311–313 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Hidden layer dimension
> ````

### Evidence r46

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b15 · lines 317–322 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Recommended
> native context
> length of 32,000
> tokens
> ````

### Evidence r47

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b16 · lines 326–328 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> QKNorm
> ````

### Evidence r48

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b17 · lines 332–334 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> +
> ````

### Evidence r49

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b18 · lines 338–340 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Attention heads
> ````

### Evidence r50

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b19 · lines 344–347 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Masked
> grouped-query
> ````

### Evidence r51

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b20 · lines 351–353 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> RoPE
> ````

### Evidence r52

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b21 · lines 357–359 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> attention
> ````

### Evidence r53

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b22 · lines 363–370 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> 0.6B:  3,072
> 1.7B:  6,144
> 4B:  9,728
> 8B: 12,288
> 14B: 17,408
> 32B: 25,600
> ````

### Evidence r54

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b23 · lines 374–376 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> RMSNorm 1
> ````

### Evidence r55

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b24 · lines 380–387 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> 0.6B: 16
> 1.7B:  16
> 4B:  32
> 8B: 32
> 14B: 40
> 32B: 64
> ````

### Evidence r56

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b25 · lines 391–393 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Positional embedding layer
> ````

### Evidence r57

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b26 · lines 397–399 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Token embedding layer
> ````

### Evidence r58

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b27 · lines 403–405 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Embedding dimension
> ````

### Evidence r59

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b28 · lines 409–412 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Number of
> transformer blocks
> ````

### Evidence r60

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b29 · lines 416–418 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Tokenized text
> ````

### Evidence r61

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b30 · lines 422–424 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Sample input text
> ````

### Evidence r62

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b31 · lines 428–433 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> 0.6B: 1,024
> 1.7B: 2,048
>    4B: 2,560
>    8B: 4,096
> ````

### Evidence r63

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b32 · lines 437–444 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> 0.6B: 28 ×
> 1.7B: 28 ×
> 4B: 32 ×
> 8B: 28 ×
> 14B: 40 ×
> 32B: 64 ×
> ````

### Evidence r64

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b33 · lines 448–451 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> 14B: 5,120
> 32B: 5,120
> ````

### Evidence r65

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b34 · lines 455–457 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Figure D.1  Comparison of different Qwen3 variants, from 0.6 billion to 32 billion parameters
> ````

### Evidence r66

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b35 · lines 461–464 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> D.2	
> Downloading larger checkpoints overview
> ````

### Evidence r67

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b36 · lines 468–472 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> Unlike the 0.6B checkpoints used in this book, which I converted into PyTorch check­
> points to minimize external code dependencies, larger official Qwen3 models are typi­
> cally distributed as safetensors files, sometimes split across multiple shards.
> ````

### Evidence r68

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b37 · lines 476–478 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> The reasoning-from-scratch Python library provides a helper function, download_
> ````

### Evidence r69

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · b38 · lines 482–484 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> ````text
> from_huggingface_from_snapshots, to handle this. This function, which we’ll use in the 
> ````

### Evidence r70

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 385 · printed page 360 · visual evidence · lines 488–488 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|PDF page 385]]

> Page inventory records 0 embedded image placements and 93 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|View original page]]

### Evidence r72

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b02 · lines 500–503 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> next section, downloads the Hugging Face snapshot into a local directory and then 
> loads either a single model.safetensors file or multiple shards referenced via a model
> ````

### Evidence r73

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b03 · lines 507–509 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> .safetensors.index.json file.
> ````

### Evidence r74

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b04 · lines 513–516 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> Because this helper function relies on additional packages that were not required in 
> the earlier chapters, you may need to install them first:
> ````

### Evidence r75

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b05 · lines 520–522 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> uv add huggingface_hub safetensors
> ````

### Evidence r76

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b06 · lines 526–528 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> or
> ````

### Evidence r77

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b07 · lines 532–534 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> pip install huggingface_hub safetensors
> ````

### Evidence r78

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b08 · lines 538–543 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> Once these packages are installed, loading a larger checkpoint follows the same broad 
> pattern as before. You’ll need to download the files, instantiate the model, load the 
> weights, prepare the tokenizer, and then run the text generation, as you’ll see in the 
> next section.
> ````

### Evidence r79

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b09 · lines 547–550 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> D.3	
> Loading a larger base model
> ````

### Evidence r80

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b10 · lines 554–558 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> We will now walk through a complete example using the official Qwen3 4B base model. 
> The first step, shown in listing D.1, is to download the model snapshot from the Hug­
> ging Face Model hub (https://huggingface.co/Qwen/Qwen3-4B-Base).
> ````

### Evidence r81

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b11 · lines 562–564 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> Listing D.1  Downloading model weights
> ````

### Evidence r82

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b12 · lines 568–583 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> from pathlib import Path
> from reasoning_from_scratch.ch02 import get_device
> from reasoning_from_scratch.appendix_c import (
>     download_from_huggingface_from_snapshots,
> )
>  
>  
> device = get_device()
> local_dir = Path("qwen3-4b-base")
>  
> weights = download_from_huggingface_from_snapshots(
>     repo_id="Qwen/Qwen3-4B-Base",
>     local_dir=local_dir,
> )
> ````

### Evidence r83

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b13 · lines 587–591 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> The local_dir path specifies where the snapshot should be stored on disk. In this 
> example, we keep the 4B base model in a dedicated qwen3-4b-base folder so that it 
> stays separate from the smaller qwen3 directory used throughout the book.
> ````

### Evidence r84

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b14 · lines 595–598 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> Next, we use the code in listing D.2 to instantiate the 4B model and load the Hug­
> ging Face weights into the from-scratch Qwen3Model implementation.
> ````

### Evidence r85

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b15 · lines 602–604 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> Listing D.2  Loading weights into Qwen3Model
> ````

### Evidence r86

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · b16 · lines 608–611 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> ````text
> from reasoning_from_scratch.qwen3 import (
>     Qwen3Model,
> ````

### Evidence r87

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 386 · printed page 361 · visual evidence · lines 615–615 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|PDF page 386]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|View original page]]

### Evidence r89

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b02 · lines 626–643 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
>     load_hf_weights_into_qwen,
> )
> from reasoning_from_scratch.appendix_c import QWEN3_CONFIG_4B
>  
>  
> model = Qwen3Model(QWEN3_CONFIG_4B)
> load_hf_weights_into_qwen(
>     model,
>     param_config={
>         "n_layers": QWEN3_CONFIG_4B["n_layers"],
>         "hidden_dim": QWEN3_CONFIG_4B["hidden_dim"],
>     },
>     params=weights,
> )
> model.to(device)
> model.eval()
> ````

### Evidence r90

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b03 · lines 647–651 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> The QWEN3_CONFIG_4B dictionary defines the architecture dimensions for the 4B model. 
> The load_hf_weights_into_qwen helper then maps the Hugging Face parameter 
> names into the parameter names used by our own implementation. After that, model
> ````

### Evidence r91

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b04 · lines 655–658 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> .to(device) moves the model to the selected device, and model.eval() switches the 
> model into inference mode.
> ````

### Evidence r92

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b05 · lines 662–664 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> After the model is loaded, we prepare the tokenizer.
> ````

### Evidence r93

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b06 · lines 668–670 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> Listing D.3  Loading the base tokenizer
> ````

### Evidence r94

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b07 · lines 674–685 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> from reasoning_from_scratch.qwen3 import Qwen3Tokenizer
> import shutil
>  
> tokenizer_src = local_dir / "tokenizer.json"
> tokenizer_path = local_dir / "tokenizer-base.json"
>  
> if not tokenizer_path.exists():
>     shutil.copyfile(tokenizer_src, tokenizer_path)
>  
> tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
> ````

### Evidence r95

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b08 · lines 689–691 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> The Hugging Face snapshot stores the tokenizer under the generic name tokenizer
> ````

### Evidence r96

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b09 · lines 695–698 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> .json. In listing D.3, we copy it to tokenizer-base.json so that it is easy to distinguish 
> from the reasoning tokenizer that we’ll use in the next section.
> ````

### Evidence r97

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b10 · lines 702–705 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> We can now use the model for generation exactly as we did with the smaller 0.6B 
> model in chapter 2.
> ````

### Evidence r98

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b11 · lines 709–711 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> Listing D.4  Generating text
> ````

### Evidence r99

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · b12 · lines 715–722 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> ````text
> import torch
> from reasoning_from_scratch.ch02 import (
>     generate_text_basic_stream_cache,
> )
>  
> prompt = "Explain large language models in two sentences."
> ````

### Evidence r100

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 387 · printed page 362 · visual evidence · lines 726–726 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|PDF page 387]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|View original page]]

### Evidence r102

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b02 · lines 738–751 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> input_ids = torch.tensor(
>     tokenizer.encode(prompt),
>     device=device,
> ).unsqueeze(0)
>  
> for token in generate_text_basic_stream_cache(
>     model=model,
>     token_ids=input_ids,
>     max_new_tokens=64,
>     eos_token_id=tokenizer.eos_token_id,
> ):
>     print(tokenizer.decode(token.squeeze(0).tolist()), end="", flush=True)
> ````

### Evidence r103

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b03 · lines 755–758 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> As in chapter 2, we encode the input prompt, add a batch dimension via unsqueeze(0), 
> and then stream the generated tokens one by one.
> ````

### Evidence r104

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b04 · lines 762–764 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> The output is as follows:
> ````

### Evidence r105

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b05 · lines 768–773 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
>  Large language models are artificial intelligence systems that use deep learning 
> techniques to understand and generate human-like text. They are trained on vast 
> amounts of data and can perform a wide range of natural language processing tasks, 
> such as translation, summarization, and question answering.
> ````

### Evidence r106

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b06 · lines 777–781 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> This is a nice property of reusing the same Qwen3Model abstraction across model sizes. 
> Once the checkpoint and tokenizer are set up correctly, the inference code looks 
> essentially the same.
> ````

### Evidence r107

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b07 · lines 785–788 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> D.4	
> Loading a larger reasoning variant
> ````

### Evidence r108

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b08 · lines 792–796 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> The same idea also works for larger reasoning-style Qwen3 models. The architecture 
> for a given model size stays the same. Compared to the previous section, only the 
> checkpoint and tokenizer settings change.
> ````

### Evidence r109

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b09 · lines 800–803 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> For example, to load the 4B reasoning variant instead of the 4B base variant, we 
> would
> ````

### Evidence r110

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b10 · lines 807–809 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> ¡ Switch the repository ID from Qwen/Qwen3-4B-Base to Qwen/Qwen3-4B
> ````

### Evidence r111

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b11 · lines 813–815 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> ¡ Copy or rename the tokenizer.json file to tokenizer-reasoning.json
> ````

### Evidence r112

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b12 · lines 819–821 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> ¡ Initialize the tokenizer using the code in listing D.5
> ````

### Evidence r113

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b13 · lines 825–827 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> Listing D.5  Loading the reasoning tokenizer
> ````

### Evidence r114

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b14 · lines 831–838 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> tokenizer = Qwen3Tokenizer(
>     tokenizer_file_path=tokenizer_path,
>     apply_chat_template=True,
>     add_generation_prompt=True,
>     add_thinking=True,
> )
> ````

### Evidence r115

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · b15 · lines 842–845 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> ````text
> These three tokenizer settings match the chat-style prompt formatting used by the rea­
> soning models, as discussed in chapters 2 and 8. In other words, we still use the same 
> ````

### Evidence r116

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 388 · printed page 363 · visual evidence · lines 849–849 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|PDF page 388]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|View original page]]

### Evidence r118

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 389 · printed page 364 · b02 · lines 860–863 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=389|PDF page 389]]

> ````text
> 4B architecture configuration (QWEN3_CONFIG_4B), but we pair it with the reasoning 
> checkpoint and the reasoning-style tokenizer behavior.
> ````

### Evidence r119

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 389 · printed page 364 · b03 · lines 867–870 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=389|PDF page 389]]

> ````text
> The rest of the model-loading and model-use code stays the same. We still download 
> the snapshot, instantiate Qwen3Model(QWEN3_CONFIG_4B), load the weights via load_hf_
> ````

### Evidence r120

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 389 · printed page 364 · b04 · lines 874–877 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=389|PDF page 389]]

> ````text
> weights_into_qwen, move the model to the target device, and generate text using the 
> same streaming function from chapter 2.
> ````

### Evidence r121

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 389 · printed page 364 · b05 · lines 881–884 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=389|PDF page 389]]

> ````text
> D.5	
> Practical recommendations
> ````

### Evidence r122

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 389 · printed page 364 · b06 · lines 888–894 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=389|PDF page 389]]

> ````text
> The main point of this appendix is that the same from-scratch model code from appen­
> dix C can be reused across larger official Qwen3 checkpoints, provided that you select 
> the matching configuration dictionary and tokenizer setup. This means moving to a 
> larger model is mostly a matter of loading a different checkpoint and configuration 
> rather than learning an entirely new concept.
> ````

### Evidence r123

[[AI Engineer - Raw/Raschka — Reasoning Model — APPD Using larger LLMs|Source note]] · PDF page 389 · printed page 364 · b07 · lines 898–903 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=389|PDF page 389]]

> ````text
> If you want to experiment beyond the 4B example shown here, the 1.7B and 8B 
> variants are natural next steps. The 1.7B model is a modest step up from 0.6B if 4B is 
> too resource intensive for your hardware. The 8B model is substantially larger and may 
> produce stronger outputs if your hardware can handle it. 
> ````

<!-- kg-data
{
  "id": "raschka-reasoningbook-appd",
  "raw": "Raschka — Reasoning Model — APPD Using larger LLMs.md",
  "title": "Raschka · Using larger LLMs (PDF 383–389)",
  "source_kind": "book",
  "published": "2026",
  "pdf": {
    "path": "AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf",
    "sha256": "907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75",
    "first": 383,
    "last": 389
  },
  "entities": {
    "raschka-reasoningbook-appd": [
      "Using larger LLMs",
      "artifact",
      "The using larger llms section in Raschka’s Build a Reasoning Model (From Scratch)."
    ],
    "raschka-reasoningbook-listing-d-1": [
      "Listing D.1 — Downloading model weights",
      "artifact",
      "Code listing D.1 in the supplied textbook: Downloading model weights"
    ],
    "raschka-reasoningbook-listing-d-2": [
      "Listing D.2 — Loading weights into Qwen3Model",
      "artifact",
      "Code listing D.2 in the supplied textbook: Loading weights into Qwen3Model"
    ],
    "raschka-reasoningbook-listing-d-3": [
      "Listing D.3 — Loading the base tokenizer",
      "artifact",
      "Code listing D.3 in the supplied textbook: Loading the base tokenizer"
    ],
    "raschka-reasoningbook-listing-d-4": [
      "Listing D.4 — Generating text",
      "artifact",
      "Code listing D.4 in the supplied textbook: Generating text"
    ],
    "raschka-reasoningbook-listing-d-5": [
      "Listing D.5 — Loading the reasoning tokenizer",
      "artifact",
      "Code listing D.5 in the supplied textbook: Loading the reasoning tokenizer"
    ],
    "qwen3-8b": [
      "Qwen3 8B",
      "model",
      "Dense Qwen3 8-billion parameter checkpoint."
    ],
    "qwen3-14b": [
      "Qwen3 14B",
      "model",
      "Dense Qwen3 14-billion parameter checkpoint."
    ],
    "qwen3-32b": [
      "Qwen3 32B",
      "model",
      "Dense Qwen3 32-billion parameter checkpoint."
    ],
    "raschka-hf-weight-loading": [
      "Hugging Face checkpoint loading for Qwen3",
      "implementation",
      "Download official safetensors, map names to the custom PyTorch Qwen3 model and load weights."
    ],
    "raschka-qwen3-model-scaling": [
      "Qwen3 dense model size comparison",
      "experiment",
      "Architecture and bfloat16 weight-memory estimates for dense checkpoints of multiple sizes."
    ]
  },
  "claims": [
    [
      "build-reasoning-model-book",
      "contains",
      "raschka-reasoningbook-appd",
      "description",
      [
        "r01"
      ],
      {
        "section": "appd"
      }
    ],
    [
      "raschka-reasoningbook-appd",
      "contains",
      "raschka-reasoningbook-listing-d-1",
      "description",
      [
        "r81"
      ],
      {
        "listing": "D.1"
      }
    ],
    [
      "raschka-reasoningbook-appd",
      "contains",
      "raschka-reasoningbook-listing-d-2",
      "description",
      [
        "r85"
      ],
      {
        "listing": "D.2"
      }
    ],
    [
      "raschka-reasoningbook-appd",
      "contains",
      "raschka-reasoningbook-listing-d-3",
      "description",
      [
        "r93"
      ],
      {
        "listing": "D.3"
      }
    ],
    [
      "raschka-reasoningbook-appd",
      "contains",
      "raschka-reasoningbook-listing-d-4",
      "description",
      [
        "r98"
      ],
      {
        "listing": "D.4"
      }
    ],
    [
      "raschka-reasoningbook-appd",
      "contains",
      "raschka-reasoningbook-listing-d-5",
      "description",
      [
        "r113"
      ],
      {
        "listing": "D.5"
      }
    ],
    [
      "raschka-qwen3-model-scaling",
      "compares",
      "qwen3-0-6b-base",
      "description",
      [
        "r53",
        "r55",
        "r62",
        "r63"
      ],
      {
        "size": "0.6B"
      }
    ],
    [
      "raschka-qwen3-model-scaling",
      "compares",
      "qwen3-1-7b",
      "description",
      [
        "r15",
        "r25",
        "r53",
        "r55",
        "r62",
        "r63"
      ],
      {
        "size": "1.7B"
      }
    ],
    [
      "raschka-qwen3-model-scaling",
      "compares",
      "qwen3-4b",
      "description",
      [
        "r16",
        "r26",
        "r53",
        "r55",
        "r62",
        "r63"
      ],
      {
        "size": "4B"
      }
    ],
    [
      "raschka-qwen3-model-scaling",
      "compares",
      "qwen3-8b",
      "description",
      [
        "r17",
        "r27",
        "r53",
        "r55",
        "r62",
        "r63"
      ],
      {
        "size": "8B"
      }
    ],
    [
      "raschka-qwen3-model-scaling",
      "compares",
      "qwen3-14b",
      "description",
      [
        "r18",
        "r28",
        "r53",
        "r55",
        "r63",
        "r64"
      ],
      {
        "size": "14B"
      }
    ],
    [
      "raschka-qwen3-model-scaling",
      "compares",
      "qwen3-32b",
      "description",
      [
        "r19",
        "r29",
        "r53",
        "r55",
        "r63",
        "r64"
      ],
      {
        "size": "32B"
      }
    ],
    [
      "raschka-qwen3-model-scaling",
      "has_value",
      {
        "value": "Dense sizes 0.6/1.7/4/8/14/32B have embedding widths [1024,2048,2560,4096,5120,5120], block counts [28,28,32,28,40,64], query heads [16,16,32,32,40,64], FF hidden widths [3072,6144,9728,12288,17408,25600]. Estimated BF16 weight memory for 1.7/4/8/14/32B [3.4,8,16,28,64] GB; actual runtime consumes additional activations, buffers, KV cache and potentially duplicate tensors when loading. Same dense architecture pattern; MoE variants need a different implementation.",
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
        "r11",
        "r13",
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
        "r44",
        "r45",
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
        "r58",
        "r59",
        "r60",
        "r61",
        "r62",
        "r63",
        "r64",
        "r65",
        "r70"
      ],
      {
        "tables": "D.1–D.2",
        "figure": "D.1"
      }
    ],
    [
      "raschka-hf-weight-loading",
      "has_value",
      {
        "value": "For official Qwen3 4B-Base, download snapshot to dedicated folder using download_from_huggingface_from_snapshots; support single or sharded safetensors. Create Qwen3Model(QWEN3_CONFIG_4B), map official tensor names via load_hf_weights_into_qwen, transfer to device and set eval. Copy tokenizer.json to tokenizer-base.json if needed, use unwrapped base tokenizer and the same cached text generation. Use the reasoning variant checkpoint and tokenizer with chat template, generation prompt and thinking enabled for reasoning. Same process applies to other supported dense sizes.",
        "datatype": "text"
      },
      "description",
      [
        "r66",
        "r67",
        "r68",
        "r69",
        "r72",
        "r73",
        "r74",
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
        "r118",
        "r119",
        "r120",
        "r121",
        "r122",
        "r123"
      ],
      {
        "listings": "D.1–D.5"
      }
    ],
    [
      "raschka-hf-weight-loading",
      "uses",
      "raschka-qwen3",
      "description",
      [
        "r89",
        "r90"
      ],
      {}
    ],
    [
      "raschka-hf-weight-loading",
      "produces",
      "qwen3-4b",
      "description",
      [
        "r80",
        "r82",
        "r89"
      ],
      {}
    ],
    [
      "raschka-reasoningbook-listing-d-2",
      "contains",
      "raschka-hf-weight-loading",
      "description",
      [
        "r85",
        "r89"
      ],
      {
        "scope": "Printed implementation or calculation in the listing."
      }
    ]
  ],
  "dispositions": {
    "r12": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r32": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r71": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r88": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r101": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r117": [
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
  "raw_sha256": "8d93927d7ebf319365fba25772085e770f26c3d0c1612751e67200df03012568",
  "summary_sha256": "26e98ed4e4a052bb1a7eae754ceb1fd9c4eaaa10d616980495bba360d157b9c2"
}
-->
