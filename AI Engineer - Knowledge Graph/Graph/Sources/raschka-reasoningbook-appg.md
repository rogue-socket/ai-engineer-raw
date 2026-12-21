---
type: kg-source
kg_id: raschka-reasoningbook-appg
document_key: "pdf:907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75"
raw_sha256: d2221262d9faf3f38cf8c05d13266d6debdbaf54312772da59197ce8ee40c741
summary_sha256: 2b2e23b31b0f1235a1882c86da9cbcb12a98665f3ef922c091c7d5e49161671b
source_kind: book
tags: ["kg/source", "source/book", "topic/reasoning-models", "topic/model-serving"]
source_url: null
published: "2026"
---
# Raschka · Building a chat interface (PDF 422–433)

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Raw note]] · [[AI Engineer - Structured/Raschka — Reasoning Model — APPG Building a chat interface|Structured note]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF pages 422–433]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/build-reasoning-model-book|Build a Reasoning Model (From Scratch)]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appg|Building a chat interface]] · description · section = appg · [[#Evidence r01|r01]] ^a-9f3e4a81958e
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appg|Building a chat interface]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-1|Listing G.1 — Downloading Chainlit scripts]] · description · listing = G.1 · [[#Evidence r42|r42]] ^a-bc3223ddc3a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appg|Building a chat interface]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-2|Listing G.2 — Chainlit script for single-turn queries]] · description · listing = G.2 · [[#Evidence r50|r50]] ^a-da8a70082a23
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appg|Building a chat interface]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-3|Listing G.3 — Building a prompt from conversation history]] · description · listing = G.3 · [[#Evidence r113|r113]] ^a-e6f3dc7358ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appg|Building a chat interface]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-4|Listing G.4 — Trimming the prompt to fit the context window]] · description · listing = G.4 · [[#Evidence r119|r119]] ^a-7bc4aaaed64c
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-single-turn-chat|Qwen3 single-turn Chainlit app]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/chainlit|Chainlit]] · description · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r52|r52]] [[#Evidence r67|r67]] ^a-7d21fdddc2c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-multi-turn-chat|Qwen3 multi-turn Chainlit app]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/chainlit|Chainlit]] · description · [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r126|r126]] ^a-cd72725aac91
- [[AI Engineer - Knowledge Graph/Graph/Entities/chainlit|Chainlit]] **has value** Install via pip/uv or the optional project dependency, use standalone Python file with decorated on_chat_start/on_message handlers, and launch via chainlit run. The companion repo has single-turn and multi-turn scripts downloaded through download_from_github. · description · listing = G.1 · figure = G.1 · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] ^a-b6c39b7c8dff
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-single-turn-chat|Qwen3 single-turn Chainlit app]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-chainlit-checkpoint-loader|load_app_model_and_tokenizer]] · description · [[#Evidence r55|r55]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] ^a-53ee983a2b2a
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-chainlit-checkpoint-loader|load_app_model_and_tokenizer]] **has value** Choose WHICH_MODEL and device; if CHECKPOINT_PATH is absent delegate to pretrained loader, else load matching tokenizer, initialize Qwen3Model with 0.6B config, load custom PyTorch state_dict and move device. Optional compilation; use base tokenizer for chapter 6 RL checkpoints and reasoning tokenizer for chapter 8 tagged distillation checkpoints. · description · listing = G.2 · [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r97|r97]] [[#Evidence r99|r99]] ^a-97db2b0bb24c
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-single-turn-chat|Qwen3 single-turn Chainlit app]] **has value** Initialize session history in on_chat_start, then on_message use only message.content as model input. Tokenize, stream decoded generated tokens into Chainlit message, submit; browser transcript can show previous turns but generation sees only current prompt. Default reasoning model, maximum 38912 new tokens and optional local checkpoint. Launch local server typically localhost:8000. · description · listing = G.2 · figure = G.2 · [[#Evidence r48|r48]] [[#Evidence r55|r55]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r95|r95]] ^a-dcafacd5cfdf
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-multi-turn-chat|Qwen3 multi-turn Chainlit app]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-conversation-history|Conversation history]] · description · [[#Evidence r101|r101]] [[#Evidence r107|r107]] [[#Evidence r126|r126]] [[#Evidence r129|r129]] ^a-53e8128afef4
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-multi-turn-chat|Qwen3 multi-turn Chainlit app]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-build-prompt-from-history|build_prompt_from_history]] · description · [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r128|r128]] ^a-20137ccd4dde
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-multi-turn-chat|Qwen3 multi-turn Chainlit app]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-trim-input-tensor|trim_input_tensor]] · description · [[#Evidence r119|r119]] [[#Evidence r121|r121]] [[#Evidence r128|r128]] ^a-1fffce5fabe6
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-build-prompt-from-history|build_prompt_from_history]] **has value** Serialize each message as im_start, role, newline, content, im_end, newline; append optional assistant header. Example system instruction, math question and response, follow-up question now become one prompt. · description · listing = G.3 · [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] ^a-bb8b7d0b0ef3
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-trim-input-tensor|trim_input_tensor]] **has value** keep_len=max(1,context_len−max_new_tokens); if input length>keep_len, keep the last keep_len tokens. · description · listing = G.4 · condition = max_new_tokens<context_len; simple truncation can cut old message boundaries. · [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] ^a-4dd05311411e
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-multi-turn-chat|Qwen3 multi-turn Chainlit app]] **has value** Fetch session history, add user message, build formatted prompt, tokenize/truncate, stream generated reply, append reply and save history. Earlier conversation remains part of future conditioning. Intended for official reasoning variant; single-turn trained distillation and RL checkpoints may perform less reliably on multi-turn prompts. · description · figure = G.3 · [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] ^a-3b1df22775cc
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-2|Listing G.2 — Chainlit script for single-turn queries]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-single-turn-chat|Qwen3 single-turn Chainlit app]] · description · scope = Printed implementation or calculation in the listing. · [[#Evidence r50|r50]] [[#Evidence r55|r55]] [[#Evidence r67|r67]] ^a-e6b1e5bdc527
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-3|Listing G.3 — Building a prompt from conversation history]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-build-prompt-from-history|build_prompt_from_history]] · description · scope = Printed implementation or calculation in the listing. · [[#Evidence r113|r113]] [[#Evidence r114|r114]] ^a-8c14f8da6e98
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-g-4|Listing G.4 — Trimming the prompt to fit the context window]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-trim-input-tensor|trim_input_tensor]] · description · scope = Printed implementation or calculation in the listing. · [[#Evidence r119|r119]] [[#Evidence r121|r121]] ^a-16c75404418e

## Coverage

- r01 · Raw 5–8 · PDF page 422 · printed page 397 · b01 · [[#Evidence r01|evidence]] for [[#^a-9f3e4a81958e|a-9f3e4a81958e]]
- r02 · Raw 12–19 · PDF page 422 · printed page 397 · b02 · [[#Evidence r02|evidence]] for [[#^a-7d21fdddc2c3|a-7d21fdddc2c3]] [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r03 · Raw 23–31 · PDF page 422 · printed page 397 · b03 · [[#Evidence r03|evidence]] for [[#^a-7d21fdddc2c3|a-7d21fdddc2c3]] [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r04 · Raw 35–37 · PDF page 422 · printed page 397 · b04 · [[#Evidence r04|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r05 · Raw 41–44 · PDF page 422 · printed page 397 · b05 · [[#Evidence r05|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r06 · Raw 48–50 · PDF page 422 · printed page 397 · b06 · [[#Evidence r06|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r07 · Raw 54–56 · PDF page 422 · printed page 397 · b07 · [[#Evidence r07|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r08 · Raw 60–62 · PDF page 422 · printed page 397 · b08 · [[#Evidence r08|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r09 · Raw 66–68 · PDF page 422 · printed page 397 · b09 · [[#Evidence r09|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r10 · Raw 72–72 · PDF page 422 · printed page 397 · visual evidence · [[#Evidence r10|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r11 · Raw 76–79 · PDF page 423 · printed page 398 · b01 · navigation · Running header or printed page number at the page margin.
- r12 · Raw 83–86 · PDF page 423 · printed page 398 · b02 · [[#Evidence r12|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r13 · Raw 90–92 · PDF page 423 · printed page 398 · b03 · [[#Evidence r13|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r14 · Raw 96–100 · PDF page 423 · printed page 398 · b04 · [[#Evidence r14|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r15 · Raw 104–107 · PDF page 423 · printed page 398 · b05 · [[#Evidence r15|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r16 · Raw 111–114 · PDF page 423 · printed page 398 · b06 · [[#Evidence r16|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r17 · Raw 118–120 · PDF page 423 · printed page 398 · b07 · [[#Evidence r17|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r18 · Raw 124–126 · PDF page 423 · printed page 398 · b08 · [[#Evidence r18|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r19 · Raw 130–132 · PDF page 423 · printed page 398 · b09 · [[#Evidence r19|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r20 · Raw 136–140 · PDF page 423 · printed page 398 · b10 · [[#Evidence r20|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r21 · Raw 144–146 · PDF page 423 · printed page 398 · b11 · [[#Evidence r21|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r22 · Raw 150–150 · PDF page 423 · printed page 398 · visual evidence · [[#Evidence r22|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r23 · Raw 154–158 · PDF page 424 · printed page 399 · b01 · navigation · Running header or printed page number at the page margin.
- r24 · Raw 162–164 · PDF page 424 · printed page 399 · b02 · [[#Evidence r24|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r25 · Raw 168–170 · PDF page 424 · printed page 399 · b03 · [[#Evidence r25|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r26 · Raw 174–177 · PDF page 424 · printed page 399 · b04 · [[#Evidence r26|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r27 · Raw 181–184 · PDF page 424 · printed page 399 · b05 · [[#Evidence r27|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r28 · Raw 188–190 · PDF page 424 · printed page 399 · b06 · [[#Evidence r28|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r29 · Raw 194–197 · PDF page 424 · printed page 399 · b07 · [[#Evidence r29|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r30 · Raw 201–203 · PDF page 424 · printed page 399 · b08 · [[#Evidence r30|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r31 · Raw 207–209 · PDF page 424 · printed page 399 · b09 · [[#Evidence r31|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r32 · Raw 213–215 · PDF page 424 · printed page 399 · b10 · [[#Evidence r32|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r33 · Raw 219–221 · PDF page 424 · printed page 399 · b11 · [[#Evidence r33|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r34 · Raw 225–227 · PDF page 424 · printed page 399 · b12 · [[#Evidence r34|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r35 · Raw 231–233 · PDF page 424 · printed page 399 · b13 · [[#Evidence r35|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r36 · Raw 237–239 · PDF page 424 · printed page 399 · b14 · [[#Evidence r36|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r37 · Raw 243–246 · PDF page 424 · printed page 399 · b15 · [[#Evidence r37|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r38 · Raw 250–253 · PDF page 424 · printed page 399 · b16 · [[#Evidence r38|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r39 · Raw 257–259 · PDF page 424 · printed page 399 · b17 · [[#Evidence r39|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r40 · Raw 263–265 · PDF page 424 · printed page 399 · b18 · [[#Evidence r40|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r41 · Raw 269–271 · PDF page 424 · printed page 399 · b19 · [[#Evidence r41|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r42 · Raw 275–277 · PDF page 424 · printed page 399 · b20 · [[#Evidence r42|evidence]] for [[#^a-bc3223ddc3a6|a-bc3223ddc3a6]] [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r43 · Raw 281–290 · PDF page 424 · printed page 399 · b21 · [[#Evidence r43|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r44 · Raw 294–297 · PDF page 424 · printed page 399 · b22 · [[#Evidence r44|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r45 · Raw 301–304 · PDF page 424 · printed page 399 · b23 · [[#Evidence r45|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r46 · Raw 308–308 · PDF page 424 · printed page 399 · visual evidence · [[#Evidence r46|evidence]] for [[#^a-b6c39b7c8dff|a-b6c39b7c8dff]]
- r47 · Raw 312–315 · PDF page 425 · printed page 400 · b01 · navigation · Running header or printed page number at the page margin.
- r48 · Raw 319–323 · PDF page 425 · printed page 400 · b02 · [[#Evidence r48|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r49 · Raw 327–329 · PDF page 425 · printed page 400 · b03 · restatement · Recaps or transitions between the extracted concepts, methods and workflows.
- r50 · Raw 333–335 · PDF page 425 · printed page 400 · b04 · [[#Evidence r50|evidence]] for [[#^a-da8a70082a23|a-da8a70082a23]] [[#^a-97db2b0bb24c|a-97db2b0bb24c]] [[#^a-e6b1e5bdc527|a-e6b1e5bdc527]]
- r51 · Raw 339–341 · PDF page 425 · printed page 400 · b05 · [[#Evidence r51|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r52 · Raw 345–363 · PDF page 425 · printed page 400 · b06 · [[#Evidence r52|evidence]] for [[#^a-7d21fdddc2c3|a-7d21fdddc2c3]] [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r53 · Raw 367–369 · PDF page 425 · printed page 400 · b07 · [[#Evidence r53|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r54 · Raw 373–376 · PDF page 425 · printed page 400 · b08 · [[#Evidence r54|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r55 · Raw 380–408 · PDF page 425 · printed page 400 · b09 · [[#Evidence r55|evidence]] for [[#^a-53ee983a2b2a|a-53ee983a2b2a]] [[#^a-97db2b0bb24c|a-97db2b0bb24c]] [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]] [[#^a-e6b1e5bdc527|a-e6b1e5bdc527]]
- r56 · Raw 412–412 · PDF page 425 · printed page 400 · visual evidence · [[#Evidence r56|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r57 · Raw 416–420 · PDF page 426 · printed page 401 · b01 · navigation · Running header or printed page number at the page margin.
- r58 · Raw 424–426 · PDF page 426 · printed page 401 · b02 · [[#Evidence r58|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r59 · Raw 430–432 · PDF page 426 · printed page 401 · b03 · [[#Evidence r59|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r60 · Raw 436–458 · PDF page 426 · printed page 401 · b04 · [[#Evidence r60|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r61 · Raw 462–470 · PDF page 426 · printed page 401 · b05 · [[#Evidence r61|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r62 · Raw 474–477 · PDF page 426 · printed page 401 · b06 · [[#Evidence r62|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r63 · Raw 481–483 · PDF page 426 · printed page 401 · b07 · [[#Evidence r63|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r64 · Raw 487–490 · PDF page 426 · printed page 401 · b08 · [[#Evidence r64|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r65 · Raw 494–496 · PDF page 426 · printed page 401 · b09 · [[#Evidence r65|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r66 · Raw 500–502 · PDF page 426 · printed page 401 · b10 · [[#Evidence r66|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r67 · Raw 506–531 · PDF page 426 · printed page 401 · b11 · [[#Evidence r67|evidence]] for [[#^a-7d21fdddc2c3|a-7d21fdddc2c3]] [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]] [[#^a-e6b1e5bdc527|a-e6b1e5bdc527]]
- r68 · Raw 535–535 · PDF page 426 · printed page 401 · visual evidence · [[#Evidence r68|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r69 · Raw 539–542 · PDF page 427 · printed page 402 · b01 · navigation · Running header or printed page number at the page margin.
- r70 · Raw 546–549 · PDF page 427 · printed page 402 · b02 · [[#Evidence r70|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r71 · Raw 553–557 · PDF page 427 · printed page 402 · b03 · [[#Evidence r71|evidence]] for [[#^a-53ee983a2b2a|a-53ee983a2b2a]] [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r72 · Raw 561–564 · PDF page 427 · printed page 402 · b04 · [[#Evidence r72|evidence]] for [[#^a-53ee983a2b2a|a-53ee983a2b2a]] [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r73 · Raw 568–573 · PDF page 427 · printed page 402 · b05 · [[#Evidence r73|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r74 · Raw 577–580 · PDF page 427 · printed page 402 · b06 · [[#Evidence r74|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r75 · Raw 584–586 · PDF page 427 · printed page 402 · b07 · [[#Evidence r75|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r76 · Raw 590–593 · PDF page 427 · printed page 402 · b08 · [[#Evidence r76|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r77 · Raw 597–599 · PDF page 427 · printed page 402 · b09 · [[#Evidence r77|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r78 · Raw 603–605 · PDF page 427 · printed page 402 · b10 · [[#Evidence r78|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r79 · Raw 609–614 · PDF page 427 · printed page 402 · b11 · [[#Evidence r79|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r80 · Raw 618–620 · PDF page 427 · printed page 402 · b12 · [[#Evidence r80|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r81 · Raw 624–627 · PDF page 427 · printed page 402 · b13 · [[#Evidence r81|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r82 · Raw 631–634 · PDF page 427 · printed page 402 · b14 · [[#Evidence r82|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r83 · Raw 638–640 · PDF page 427 · printed page 402 · b15 · [[#Evidence r83|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r84 · Raw 644–647 · PDF page 427 · printed page 402 · b16 · [[#Evidence r84|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r85 · Raw 651–653 · PDF page 427 · printed page 402 · b17 · [[#Evidence r85|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r86 · Raw 657–661 · PDF page 427 · printed page 402 · b18 · [[#Evidence r86|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r87 · Raw 665–667 · PDF page 427 · printed page 402 · b19 · [[#Evidence r87|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r88 · Raw 671–675 · PDF page 428 · printed page 403 · b01 · navigation · Running header or printed page number at the page margin.
- r89 · Raw 679–682 · PDF page 428 · printed page 403 · b02 · [[#Evidence r89|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r90 · Raw 686–688 · PDF page 428 · printed page 403 · b03 · [[#Evidence r90|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r91 · Raw 692–697 · PDF page 428 · printed page 403 · b04 · [[#Evidence r91|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r92 · Raw 701–704 · PDF page 428 · printed page 403 · b05 · [[#Evidence r92|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r93 · Raw 708–713 · PDF page 428 · printed page 403 · b06 · [[#Evidence r93|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r94 · Raw 717–723 · PDF page 428 · printed page 403 · b07 · [[#Evidence r94|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r95 · Raw 727–727 · PDF page 428 · printed page 403 · visual evidence · [[#Evidence r95|evidence]] for [[#^a-dcafacd5cfdf|a-dcafacd5cfdf]]
- r96 · Raw 731–734 · PDF page 429 · printed page 404 · b01 · navigation · Running header or printed page number at the page margin.
- r97 · Raw 738–742 · PDF page 429 · printed page 404 · b02 · [[#Evidence r97|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r98 · Raw 746–748 · PDF page 429 · printed page 404 · b03 · navigation · Chapter scope list, heading, folio or reading navigation.
- r99 · Raw 752–759 · PDF page 429 · printed page 404 · b04 · [[#Evidence r99|evidence]] for [[#^a-97db2b0bb24c|a-97db2b0bb24c]]
- r100 · Raw 763–766 · PDF page 429 · printed page 404 · b05 · [[#Evidence r100|evidence]] for [[#^a-cd72725aac91|a-cd72725aac91]]
- r101 · Raw 770–775 · PDF page 429 · printed page 404 · b06 · [[#Evidence r101|evidence]] for [[#^a-cd72725aac91|a-cd72725aac91]] [[#^a-53e8128afef4|a-53e8128afef4]]
- r102 · Raw 779–782 · PDF page 429 · printed page 404 · b07 · [[#Evidence r102|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r103 · Raw 786–789 · PDF page 429 · printed page 404 · b08 · [[#Evidence r103|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r104 · Raw 793–797 · PDF page 429 · printed page 404 · b09 · [[#Evidence r104|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r105 · Raw 801–803 · PDF page 429 · printed page 404 · b10 · [[#Evidence r105|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r106 · Raw 807–811 · PDF page 429 · printed page 404 · b11 · [[#Evidence r106|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r107 · Raw 815–820 · PDF page 429 · printed page 404 · b12 · [[#Evidence r107|evidence]] for [[#^a-53e8128afef4|a-53e8128afef4]] [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r108 · Raw 824–827 · PDF page 429 · printed page 404 · b13 · [[#Evidence r108|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r109 · Raw 831–834 · PDF page 429 · printed page 404 · b14 · [[#Evidence r109|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r110 · Raw 838–841 · PDF page 429 · printed page 404 · b15 · [[#Evidence r110|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r111 · Raw 845–845 · PDF page 429 · printed page 404 · visual evidence · metadata · Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved.
- r112 · Raw 849–853 · PDF page 430 · printed page 405 · b01 · navigation · Running header or printed page number at the page margin.
- r113 · Raw 857–859 · PDF page 430 · printed page 405 · b02 · [[#Evidence r113|evidence]] for [[#^a-e6f3dc7358ec|a-e6f3dc7358ec]] [[#^a-20137ccd4dde|a-20137ccd4dde]] [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]] [[#^a-8c14f8da6e98|a-8c14f8da6e98]]
- r114 · Raw 863–874 · PDF page 430 · printed page 405 · b03 · [[#Evidence r114|evidence]] for [[#^a-20137ccd4dde|a-20137ccd4dde]] [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]] [[#^a-8c14f8da6e98|a-8c14f8da6e98]]
- r115 · Raw 878–882 · PDF page 430 · printed page 405 · b04 · [[#Evidence r115|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r116 · Raw 886–896 · PDF page 430 · printed page 405 · b05 · [[#Evidence r116|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r117 · Raw 900–902 · PDF page 430 · printed page 405 · b06 · [[#Evidence r117|evidence]] for [[#^a-bb8b7d0b0ef3|a-bb8b7d0b0ef3]]
- r118 · Raw 906–909 · PDF page 430 · printed page 405 · b07 · [[#Evidence r118|evidence]] for [[#^a-4dd05311411e|a-4dd05311411e]]
- r119 · Raw 913–915 · PDF page 430 · printed page 405 · b08 · [[#Evidence r119|evidence]] for [[#^a-7bc4aaaed64c|a-7bc4aaaed64c]] [[#^a-1fffce5fabe6|a-1fffce5fabe6]] [[#^a-4dd05311411e|a-4dd05311411e]] [[#^a-16c75404418e|a-16c75404418e]]
- r120 · Raw 919–924 · PDF page 430 · printed page 405 · b09 · [[#Evidence r120|evidence]] for [[#^a-4dd05311411e|a-4dd05311411e]]
- r121 · Raw 928–937 · PDF page 430 · printed page 405 · b10 · [[#Evidence r121|evidence]] for [[#^a-1fffce5fabe6|a-1fffce5fabe6]] [[#^a-4dd05311411e|a-4dd05311411e]] [[#^a-16c75404418e|a-16c75404418e]]
- r122 · Raw 941–947 · PDF page 430 · printed page 405 · b11 · [[#Evidence r122|evidence]] for [[#^a-4dd05311411e|a-4dd05311411e]]
- r123 · Raw 951–951 · PDF page 430 · printed page 405 · visual evidence · [[#Evidence r123|evidence]] for [[#^a-4dd05311411e|a-4dd05311411e]]
- r124 · Raw 955–958 · PDF page 431 · printed page 406 · b01 · navigation · Running header or printed page number at the page margin.
- r125 · Raw 962–965 · PDF page 431 · printed page 406 · b02 · [[#Evidence r125|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r126 · Raw 969–973 · PDF page 431 · printed page 406 · b03 · [[#Evidence r126|evidence]] for [[#^a-cd72725aac91|a-cd72725aac91]] [[#^a-53e8128afef4|a-53e8128afef4]] [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r127 · Raw 977–980 · PDF page 431 · printed page 406 · b04 · [[#Evidence r127|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r128 · Raw 984–988 · PDF page 431 · printed page 406 · b05 · [[#Evidence r128|evidence]] for [[#^a-20137ccd4dde|a-20137ccd4dde]] [[#^a-1fffce5fabe6|a-1fffce5fabe6]] [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r129 · Raw 992–995 · PDF page 431 · printed page 406 · b06 · [[#Evidence r129|evidence]] for [[#^a-53e8128afef4|a-53e8128afef4]] [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r130 · Raw 999–1003 · PDF page 431 · printed page 406 · b07 · [[#Evidence r130|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r131 · Raw 1007–1009 · PDF page 431 · printed page 406 · b08 · [[#Evidence r131|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r132 · Raw 1013–1015 · PDF page 431 · printed page 406 · b09 · [[#Evidence r132|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r133 · Raw 1019–1022 · PDF page 431 · printed page 406 · b10 · [[#Evidence r133|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r134 · Raw 1026–1029 · PDF page 431 · printed page 406 · b11 · [[#Evidence r134|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r135 · Raw 1033–1036 · PDF page 431 · printed page 406 · b12 · [[#Evidence r135|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r136 · Raw 1040–1047 · PDF page 431 · printed page 406 · b13 · [[#Evidence r136|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r137 · Raw 1051–1054 · PDF page 431 · printed page 406 · b14 · [[#Evidence r137|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r138 · Raw 1058–1060 · PDF page 431 · printed page 406 · b15 · [[#Evidence r138|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r139 · Raw 1064–1066 · PDF page 431 · printed page 406 · b16 · [[#Evidence r139|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r140 · Raw 1070–1072 · PDF page 431 · printed page 406 · b17 · [[#Evidence r140|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r141 · Raw 1076–1078 · PDF page 431 · printed page 406 · b18 · [[#Evidence r141|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r142 · Raw 1082–1086 · PDF page 432 · printed page 407 · b01 · navigation · Running header or printed page number at the page margin.
- r143 · Raw 1090–1093 · PDF page 432 · printed page 407 · b02 · [[#Evidence r143|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r144 · Raw 1097–1099 · PDF page 432 · printed page 407 · b03 · [[#Evidence r144|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r145 · Raw 1103–1103 · PDF page 432 · printed page 407 · visual evidence · [[#Evidence r145|evidence]] for [[#^a-3b1df22775cc|a-3b1df22775cc]]
- r146 · Raw 1107–1107 · PDF page 433 · printed page unmarked · visual evidence · metadata · Page inventory has no text, placed images, or vector paths.
- s01 · Structured 3–3 · Building a chat interface · navigation · Book index and original PDF link.
- s02 · Structured 5–5 · Building a chat interface · navigation · Book index and original PDF link.

### Evidence r01

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b01 · lines 5–8 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> appendix G
> Building a chat interface
> ````

### Evidence r02

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b02 · lines 12–19 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> The supplementary code repository for this book includes a small browser-based 
> chat interface, built with the open source Chainlit Python package (https://github
> .com/Chainlit/chainlit). This ChatGPT-like interface allows us to interact with the 
> various LLMs and reasoning models in this book, as shown in the screenshot in fig­
> ure G.1. This interface can be useful when we want a more convenient way to inter­
> act with the models than typing prompts into a notebook cell or terminal.
> ````

### Evidence r03

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b03 · lines 23–31 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> Building upon the Chainlit library, the implementation of this interface is rela­
> tively straightforward. Instead of printing tokens to the terminal, we wrap the same 
> model-loading and generation functions from the earlier chapters inside a small web 
> application, which stays local on the computer and runs in a browser. In practice, 
> this means that we can reuse the from-scratch Qwen3Model implementation and the 
> chapter 2 streaming helper while letting Chainlit handle the browser UI and mes­
> sage events.
> ````

### Evidence r04

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b04 · lines 35–37 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> The book’s supplementary materials contain two variants of the interface in 
> ````

### Evidence r05

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b05 · lines 41–44 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> chG/01_main-chapter-code (https://github.com/rasbt/reasoning-from-scratch/tree/
> main/chG/01_main-chapter-code):
> ````

### Evidence r06

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b06 · lines 48–50 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> ¡ qwen3_chat_interface.py is a single-turn interface.
> ````

### Evidence r07

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b07 · lines 54–56 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> ¡ qwen3_chat_interface_multiturn.py stores conversation history and supports 
> ````

### Evidence r08

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b08 · lines 60–62 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> multi-turn interactions.
> ````

### Evidence r09

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · b09 · lines 66–68 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> ````text
> 397
> ````

### Evidence r10

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 422 · printed page 397 · visual evidence · lines 72–72 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|PDF page 422]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|View original page]]

### Evidence r12

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b02 · lines 83–86 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> A ChatGPT-like interface that runs
> locally in the web browser
> ````

### Evidence r13

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b03 · lines 90–92 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> Figure G.1  Chainlit interface for the Qwen3 model, which mimics the ChatGPT interface
> ````

### Evidence r14

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b04 · lines 96–100 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> In this appendix, we’ll walk through both versions. We’ll also discuss how to install 
> Chainlit and how to download the scripts via the download_from_github helper from 
> chapter 7.
> ````

### Evidence r15

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b05 · lines 104–107 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> G.1	
> Installing Chainlit
> ````

### Evidence r16

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b06 · lines 111–114 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> Before running the chat interface, we first need to install Chainlit. This is the simplest 
> option:
> ````

### Evidence r17

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b07 · lines 118–120 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> pip install chainlit
> ````

### Evidence r18

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b08 · lines 124–126 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> If you are using uv, this is the equivalent command:
> ````

### Evidence r19

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b09 · lines 130–132 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> uv add chainlit
> ````

### Evidence r20

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b10 · lines 136–140 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> If you are working directly inside the reasoning-from-scratch repository, Chainlit is 
> also listed as an optional dependency in the project’s pyproject.toml. In that case, this 
> is a convenient alternative:
> ````

### Evidence r21

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · b11 · lines 144–146 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> ````text
> uv sync --extra extra
> ````

### Evidence r22

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 423 · printed page 398 · visual evidence · lines 150–150 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|PDF page 423]]

> Page inventory records 7 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|View original page]]

### Evidence r24

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b02 · lines 162–164 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> or
> ````

### Evidence r25

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b03 · lines 168–170 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> pip install -e ".[extra]"
> ````

### Evidence r26

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b04 · lines 174–177 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> G.2	
> Running the code as a script
> ````

### Evidence r27

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b05 · lines 181–184 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> Chainlit runs ordinary Python scripts. This is important, because Chainlit imports the 
> script as a module and looks for special functions decorated with @chainlit.on_chat_
> ````

### Evidence r28

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b06 · lines 188–190 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> start and @chainlit.on_message, as you’ll see later.
> ````

### Evidence r29

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b07 · lines 194–197 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> This means that if you want to reuse the code shown in this appendix, you should 
> place it into a .py file such as
> ````

### Evidence r30

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b08 · lines 201–203 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> qwen3_chat_interface.py
> ````

### Evidence r31

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b09 · lines 207–209 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> or
> ````

### Evidence r32

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b10 · lines 213–215 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> app.py
> ````

### Evidence r33

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b11 · lines 219–221 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> Then launch it from the terminal as follows:
> ````

### Evidence r34

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b12 · lines 225–227 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> chainlit run app.py
> ````

### Evidence r35

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b13 · lines 231–233 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> Or, if you are using uv, the command is
> ````

### Evidence r36

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b14 · lines 237–239 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> uv run chainlit run app.py
> ````

### Evidence r37

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b15 · lines 243–246 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> In other words, while you can inspect the code in a notebook, the actual Chainlit appli­
> cation is expected to live in a standalone Python script.
> ````

### Evidence r38

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b16 · lines 250–253 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> G.3	
> Downloading the scripts
> ````

### Evidence r39

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b17 · lines 257–259 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> If you cloned the repository, the files are already present in chG/01_main-chapter
> ````

### Evidence r40

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b18 · lines 263–265 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> -code, and you can skip this section. Otherwise, as discussed in chapter 7, you can use 
> ````

### Evidence r41

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b19 · lines 269–271 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> download_from_github(...) to fetch the two scripts.
> ````

### Evidence r42

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b20 · lines 275–277 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> Listing G.1  Downloading Chainlit scripts
> ````

### Evidence r43

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b21 · lines 281–290 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> from reasoning_from_scratch.ch07 import download_from_github
>  
> download_from_github(
>     "chG/01_main-chapter-code/qwen3_chat_interface.py"
> )
> download_from_github(
>     "chG/01_main-chapter-code/qwen3_chat_interface_multiturn.py"
> )
> ````

### Evidence r44

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b22 · lines 294–297 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> G.4	
> The regular single-turn script
> ````

### Evidence r45

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · b23 · lines 301–304 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> ````text
> The regular single-turn version of the interface, in qwen3_chat_interface.py, is inten­
> tionally compact. It reuses the LLM and inference code from chapter 2 almost directly 
> ````

### Evidence r46

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 424 · printed page 399 · visual evidence · lines 308–308 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|PDF page 424]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|View original page]]

### Evidence r48

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · b02 · lines 319–323 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> ````text
> and wraps it in the minimum amount of Chainlit-specific logic. Here, “single-turn” 
> means that we can submit multiple queries, but each query is independent of the oth­
> ers and doesn’t know about the previous query.
> ````

### Evidence r50

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · b04 · lines 333–335 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> ````text
> Listing G.2  Chainlit script for single-turn queries
> ````

### Evidence r51

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · b05 · lines 339–341 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> ````text
> Configuration sections
> ````

### Evidence r52

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · b06 · lines 345–363 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> ````text
> import os
> from pathlib import Path
>  
> import torch
> import chainlit
>  
> from reasoning_from_scratch.ch02 import (
>     get_device,
> )
> from reasoning_from_scratch.ch02 import generate_text_basic_stream_cache
> from reasoning_from_scratch.ch03 import (
>     load_model_and_tokenizer,
>     load_tokenizer_only
> )
> from reasoning_from_scratch.qwen3 import Qwen3Model, QWEN_CONFIG_06_B
>  
>  
> ````

### Evidence r53

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · b07 · lines 367–369 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> ````text
> Change to “base” for the base model.
> ````

### Evidence r54

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · b08 · lines 373–376 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> ````text
> Optionally load the trained 
> checkpoint from chapter 7 or 8.
> ````

### Evidence r55

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · b09 · lines 380–408 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> ````text
> WHICH_MODEL = "reasoning"  
> MAX_NEW_TOKENS = 38912
> LOCAL_DIR = "qwen3"
> CHECKPOINT_PATH = os.getenv("CHECKPOINT_PATH")
> COMPILE = False
>  
>  
> DEVICE = get_device()
>  
>  
> def load_app_model_and_tokenizer():
>     if CHECKPOINT_PATH is None:
>         return load_model_and_tokenizer(
>             which_model=WHICH_MODEL,
>             device=DEVICE,
>             use_compile=COMPILE,
>             local_dir=LOCAL_DIR,
>         )
>  
>     checkpoint_path = Path(CHECKPOINT_PATH)  
>     if not checkpoint_path.exists():
>         raise FileNotFoundError(
>             f"Checkpoint file not found: {checkpoint_path}"
>         )
>  
>     tokenizer = load_tokenizer_only(
>         which_model=WHICH_MODEL, local_dir=LOCAL_DIR
> ````

### Evidence r56

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 425 · printed page 400 · visual evidence · lines 412–412 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|PDF page 425]]

> Page inventory records 0 embedded image placements and 7 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|View original page]]

### Evidence r58

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b02 · lines 424–426 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> Initialize per-session state and seed 
> ````

### Evidence r59

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b03 · lines 430–432 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> it with a default system prompt.
> ````

### Evidence r60

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b04 · lines 436–458 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
>     )
>     model = Qwen3Model(QWEN_CONFIG_06_B)
>     model.load_state_dict(
>         torch.load(checkpoint_path, map_location="cpu")
>     )
>     model.to(DEVICE)
>  
>     if COMPILE:
>         torch._dynamo.config.allow_unspec_int_on_nn_module = True
>         model = torch.compile(model)
>  
>     return model, tokenizer
>  
>  
> MODEL, TOKENIZER = load_app_model_and_tokenizer()
>  
> EOS_TOKEN_IDS = (
>     TOKENIZER.encode("<|im_end|>")[0],
>     TOKENIZER.encode("<|endoftext|>")[0]
> )
>  
> ````

### Evidence r61

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b05 · lines 462–470 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> @chainlit.on_chat_start
> async def on_start():
>     chainlit.user_session.set("history", [])
>     chainlit.user_session.get("history").append(
>         {"role": "system", "content": "You are a helpful assistant."}
>     )
>  
> ````

### Evidence r62

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b06 · lines 474–477 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> Handle one user message and stream 
> the model response into the Chainlit UI.
> ````

### Evidence r63

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b07 · lines 481–483 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> Encode input.
> ````

### Evidence r64

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b08 · lines 487–490 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> Start an outgoing message 
> we can stream into.
> ````

### Evidence r65

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b09 · lines 494–496 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> Stream generation.
> ````

### Evidence r66

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b10 · lines 500–502 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> Finalize the streamed message.
> ````

### Evidence r67

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · b11 · lines 506–531 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> ````text
> @chainlit.on_message
> async def main(message: chainlit.Message):
>     
>     input_ids = TOKENIZER.encode(message.content)
>     input_ids_tensor = torch.tensor(input_ids, device=DEVICE).unsqueeze(0)
>  
>     
>     out_msg = chainlit.Message(content="")
>     await out_msg.send()
>  
>     
>     for tok in generate_text_basic_stream_cache(
>         model=MODEL,
>         token_ids=input_ids_tensor,
>         max_new_tokens=MAX_NEW_TOKENS,
>     ):
>         token_id = tok.squeeze(0).item()
>         if token_id in EOS_TOKEN_IDS:
>             break
>         piece = TOKENIZER.decode([token_id])
>         await out_msg.stream_token(piece)
>  
>     
>     await out_msg.update()
> ````

### Evidence r68

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 426 · printed page 401 · visual evidence · lines 535–535 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|PDF page 426]]

> Page inventory records 0 embedded image placements and 10 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|View original page]]

### Evidence r70

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b02 · lines 546–549 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> The CHECKPOINT_PATH environment variable in listing G.2 is optional. If it is set, the 
> script loads that custom .pth checkpoint instead of the default official weights. The 
> ````

### Evidence r71

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b03 · lines 553–557 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> load_app_model_and_tokenizer() helper handles these two cases. If no custom check­
> point is provided, it delegates to load_model_and_tokenizer(...) from chapter 3. If a 
> custom checkpoint path is provided, it loads only the tokenizer via load_tokenizer_
> ````

### Evidence r72

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b04 · lines 561–564 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> only(...), constructs a fresh Qwen3Model(QWEN_CONFIG_06_B), and then loads the 
> weights from the custom state dictionary.
> ````

### Evidence r73

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b05 · lines 568–573 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> This is useful because it means the single-turn Chainlit interface can also be used to 
> inspect chapter 6, 7, and 8 checkpoints interactively, provided that the tokenizer setting 
> remains aligned with the checkpoint. The next section explains exactly how the custom 
> checkpoint can be provided as input from the command line.
> ````

### Evidence r74

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b06 · lines 577–580 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> The @chainlit.on_chat_start function initializes a history object and inserts a 
> default system message, which is a common convention:
> ````

### Evidence r75

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b07 · lines 584–586 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> {"role": "system", "content": "You are a helpful assistant."}
> ````

### Evidence r76

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b08 · lines 590–593 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> But the single-turn script does not actually use that stored history when generating 
> the response. Inside main(...), the prompt is built only from the current message
> ````

### Evidence r77

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b09 · lines 597–599 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> .content:
> ````

### Evidence r78

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b10 · lines 603–605 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> input_ids = TOKENIZER.encode(message.content)
> ````

### Evidence r79

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b11 · lines 609–614 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> So even though the browser UI looks like a chat application, the single-turn version 
> behaves more like a prompt box that shows earlier messages visually, without the model 
> actually remembering earlier conversations. In other words, the model itself sees only 
> the current user message and treats each turn independently.
> ````

### Evidence r80

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b12 · lines 618–620 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> The rest of the generation logic is very similar to what you saw in chapter 2.
> ````

### Evidence r81

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b13 · lines 624–627 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> G.5	
> Running the single-turn script
> ````

### Evidence r82

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b14 · lines 631–634 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> If you are inside the supplementary code repository, the most convenient command to 
> launch the user interface is usually the following:
> ````

### Evidence r83

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b15 · lines 638–640 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> uv run chainlit run chG/01_main-chapter-code/qwen3_chat_interface.py
> ````

### Evidence r84

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b16 · lines 644–647 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> If you saved the code under another filename, such as app.py, you can simply replace 
> the path accordingly:
> ````

### Evidence r85

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b17 · lines 651–653 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> uv run chainlit run app.py
> ````

### Evidence r86

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b18 · lines 657–661 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> After launching the server, Chainlit usually opens a browser tab automatically. If it 
> doesn’t, you can copy the local address shown in the terminal to the browser manually. 
> Typically this is http: //localhost: 8000.
> ````

### Evidence r87

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 427 · printed page 402 · b19 · lines 665–667 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=427|PDF page 427]]

> ````text
> Figure G.2 shows some example output in the Chainlit interface.
> ````

### Evidence r89

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 428 · printed page 403 · b02 · lines 679–682 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|PDF page 428]]

> ````text
> Truncated response to a simple prompt like “What is
> 1+1?” to demo the user interface
> ````

### Evidence r90

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 428 · printed page 403 · b03 · lines 686–688 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|PDF page 428]]

> ````text
> Figure G.2  Example response in the Chainlit interface
> ````

### Evidence r91

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 428 · printed page 403 · b04 · lines 692–697 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|PDF page 428]]

> ````text
> By default, the script initializes the Qwen3 reasoning variant I briefly introduced in 
> chapter 3, which produced the response shown in figure G.2. To run the same script 
> with a custom checkpoint, you can pass the path via the CHECKPOINT_PATH environment 
> variable. Here’s an example:
> ````

### Evidence r92

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 428 · printed page 403 · b05 · lines 701–704 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|PDF page 428]]

> ````text
> CHECKPOINT_PATH=path/to/qwen3-0.6B-distill-step06682-epoch1.pth \
> uv run chainlit run chG/01_main-chapter-code/qwen3_chat_interface.py
> ````

### Evidence r93

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 428 · printed page 403 · b06 · lines 708–713 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|PDF page 428]]

> ````text
> When doing so, WHICH_MODEL must remain aligned with the tokenizer expected by the 
> checkpoint. The chapter 8 distillation checkpoints use the reasoning tokenizer, so in 
> that case you should keep WHICH_MODEL = "reasoning". For the chapter 6 checkpoints, 
> for example, you would change it to WHICH_MODEL = "base".
> ````

### Evidence r94

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 428 · printed page 403 · b07 · lines 717–723 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|PDF page 428]]

> ````text
> Editing the configuration directly in the script may seem a bit cumbersome. The 
> reason for doing this, rather than using command-line arguments, is that Chainlit itself 
> launches and manages the application entry point via chainlit run .... As a result, the 
> script does not behave like a normal standalone Python program where we can freely 
> define and parse custom command-line arguments with the Python argparse library, 
> ````

### Evidence r95

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 428 · printed page 403 · visual evidence · lines 727–727 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|PDF page 428]]

> Page inventory records 7 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|View original page]]

### Evidence r97

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b02 · lines 738–742 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> for example. For simple options such as model choice, generation length, or check­
> point paths, it is more convenient to keep the settings in the script or pass them via 
> environment variables.
> ````

### Evidence r99

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b04 · lines 752–759 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> If you want to explore some of the model checkpoints from chapters 6, 7, or 8 
> but don’t have the compute capacity to train them yourself, you can find informa­
> tion on how to download them in the supplementary materials at https://github
> .com/rasbt/reasoning-from-scratch/tree/main/ch07/04_download_trainining_
> checkpoints and https://github.com/rasbt/reasoning-from-scratch/tree/main/
> ch08/05_download_training_checkpoints.
> ````

### Evidence r100

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b05 · lines 763–766 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> G.6	
> The multi-turn interface
> ````

### Evidence r101

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b06 · lines 770–775 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> The second script, qwen3_chat_interface_multiturn.py, extends the basic Chainlit 
> interface so that the model can condition on earlier turns in the same conversation. 
> The following subsections explain what multi-turn means in practice, how the script 
> implements it, and when it is appropriate to use.
> ````

### Evidence r102

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b07 · lines 779–782 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> G.6.1	
> What multi-turn means
> ````

### Evidence r103

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b08 · lines 786–789 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> In a single-turn setup, the model only sees the current input. For illustration purposes, 
> suppose the interaction looks like this:
> ````

### Evidence r104

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b09 · lines 793–797 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> User: What is 1 + 1?
> Assistant: 2
> User: What did I just ask?
> ````

### Evidence r105

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b10 · lines 801–803 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> In the regular single-turn script, when the model receives the second message, "What 
> ````

### Evidence r106

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b11 · lines 807–811 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> did I just ask?", it might respond with "I don't know what you are asking". The earlier 
> question and answer are visible in the browser, but they are not included in the model 
> input, so the model does not truly have conversational memory.
> ````

### Evidence r107

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b12 · lines 815–820 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> In a multi-turn setup (qwen3_chat_interface_multiturn.py), we explicitly include, 
> or more specifically prepend, the earlier messages in the prompt, similar to what 
> ChatGPT and other chat assistants do. In this case, the model might answer the ques­
> tion "What did I just ask?" with "You asked me what 1+1 is".
> ````

### Evidence r108

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b13 · lines 824–827 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> G.6.2	
> The multi-turn variant
> ````

### Evidence r109

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b14 · lines 831–834 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> The multi-turn script begins in the same way as the regular version, but it adds two 
> helper functions and uses the stored session history during generation.
> ````

### Evidence r110

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 429 · printed page 404 · b15 · lines 838–841 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|PDF page 429]]

> ````text
> The first helper, in the following listing, turns the stored message history into the 
> Qwen chat format we require.
> ````

### Evidence r113

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b02 · lines 857–859 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> Listing G.3  Building a prompt from conversation history
> ````

### Evidence r114

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b03 · lines 863–874 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> def build_prompt_from_history(history, add_assistant_header=True):
>     parts = []
>     for m in history:
>         role = m["role"]
>         content = m["content"]
>         parts.append(f"<|im_start|>{role}\n{content}<|im_end|>\n")
>  
>     if add_assistant_header:
>         parts.append("<|im_start|>assistant\n")
>     return "".join(parts)
> ````

### Evidence r115

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b04 · lines 878–882 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> The build_prompt_from_history function in the preceding listing serializes the mes­
> sage list into the chat-template style that the Qwen reasoning model expects. Concep­
> tually, the resulting prompt looks like this:
> ````

### Evidence r116

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b05 · lines 886–896 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> <|im_start|>system
> You are a helpful assistant.<|im_end|>
> <|im_start|>user
> What is 1 + 1?<|im_end|>
> <|im_start|>assistant
> 2<|im_end|>
> <|im_start|>user
> What did I just ask?<|im_end|>
> <|im_start|>assistant
> ````

### Evidence r117

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b06 · lines 900–902 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> The model then continues generating from that final assistant header.
> ````

### Evidence r118

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b07 · lines 906–909 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> The second helper, shown next, trims the messages if they exceed the context length, 
> since multi-turn conversations can grow very long.
> ````

### Evidence r119

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b08 · lines 913–915 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> Listing G.4  Trimming the prompt to fit the context window
> ````

### Evidence r120

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b09 · lines 919–924 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> If the prompt 
> is too long, left-
> truncate to 
> keep_len.
> ````

### Evidence r121

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b10 · lines 928–937 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> def trim_input_tensor(input_ids_tensor, context_len, max_new_tokens):
>     assert max_new_tokens < context_len
>     keep_len = max(1, context_len - max_new_tokens)
>  
>     if input_ids_tensor.shape[1] > keep_len: 
>         input_ids_tensor = input_ids_tensor[:, -keep_len:]
>  
>     return input_ids_tensor
> ````

### Evidence r122

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · b11 · lines 941–947 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> ````text
> This trim_input_tensor helper function ensures that enough room remains in the 
> context window for the new tokens. If the conversation becomes too long, the oldest 
> tokens are discarded first via left truncation. (Other, more sophisticated options also 
> exist, such as summarizing the previous context, but that isn’t implemented here for 
> the sake of simplicity.)
> ````

### Evidence r123

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 430 · printed page 405 · visual evidence · lines 951–951 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|PDF page 430]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|View original page]]

### Evidence r125

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b02 · lines 962–965 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> G.6.3	
> How the multi-turn script uses history
> ````

### Evidence r126

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b03 · lines 969–973 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> The multi-turn behavior appears inside the message handler. At the beginning of 
> each turn, the script retrieves the current session history and appends the new user 
> message:
> ````

### Evidence r127

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b04 · lines 977–980 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> history = chainlit.user_session.get("history")
> history.append({"role": "user", "content": message.content})
> ````

### Evidence r128

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b05 · lines 984–988 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> It then builds the full prompt from that history, tokenizes it, optionally trims it, and 
> streams the answer in the same way as before. At the end of generation, it stores the 
> model reply back into the same history list:
> ````

### Evidence r129

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b06 · lines 992–995 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> history.append({"role": "assistant", "content": out_msg.content})
> chainlit.user_session.set("history", history)
> ````

### Evidence r130

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b07 · lines 999–1003 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> This is the multi-turn script’s core difference from the single-turn script. The multi-
> turn version does not merely display a chat transcript in the browser; it feeds the earlier 
> turns back into the model so future responses can condition on them.
> ````

### Evidence r131

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b08 · lines 1007–1009 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> The launch command is analogous to the single-turn case:
> ````

### Evidence r132

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b09 · lines 1013–1015 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> uv run chainlit run chG/01_main-chapter-code/qwen3_chat_interface_multiturn.py
> ````

### Evidence r133

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b10 · lines 1019–1022 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> Operationally, the script behaves just like the regular Chainlit interface, as shown in 
> figure G.3. The only difference is in how the prompt is constructed internally.
> ````

### Evidence r134

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b11 · lines 1026–1029 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> The second response in figure G.3 indicates that the model remembers the first 
> question through the provided context.
> ````

### Evidence r135

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b12 · lines 1033–1036 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> G.6.4	
> Recommendations
> ````

### Evidence r136

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b13 · lines 1040–1047 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> The multi-turn Chainlit script is intended for the official Qwen3 reasoning variant. 
> It is not a good fit for the chapter 8 distillation checkpoints, for example, because 
> the distillation checkpoints were trained on prompt-response style supervision 
> rather than on persistent multi-turn chat histories. They were not trained to con­
> tinue a conversation over several turns in the same way as the official reasoning 
> checkpoint.
> ````

### Evidence r137

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b14 · lines 1051–1054 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> As a consequence, the multi-turn script should not be expected to work reliably with 
> the distillation checkpoints. I recommend you use them as follows:
> ````

### Evidence r138

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b15 · lines 1058–1060 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> ¡ Use the single-turn Chainlit script for quick interactive tests, including custom 
> ````

### Evidence r139

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b16 · lines 1064–1066 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> checkpoints for chapters 6, 7, and 8.
> ````

### Evidence r140

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b17 · lines 1070–1072 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> ¡ Use the multi-turn Chainlit script with the official reasoning checkpoint when 
> ````

### Evidence r141

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 431 · printed page 406 · b18 · lines 1076–1078 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=431|PDF page 431]]

> ````text
> you want conversation memory.
> ````

### Evidence r143

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 432 · printed page 407 · b02 · lines 1090–1093 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=432|PDF page 432]]

> ````text
> The second LLM response shows that the
> LLM is remembering the first question.
> ````

### Evidence r144

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 432 · printed page 407 · b03 · lines 1097–1099 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=432|PDF page 432]]

> ````text
> Figure G.3  Example response in the Chainlit interface with multiple prompts and responses
> ````

### Evidence r145

[[AI Engineer - Raw/Raschka — Reasoning Model — APPG Building a chat interface|Source note]] · PDF page 432 · printed page 407 · visual evidence · lines 1103–1103 · [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=432|PDF page 432]]

> Page inventory records 9 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=432|View original page]]

<!-- kg-data
{
  "id": "raschka-reasoningbook-appg",
  "raw": "Raschka — Reasoning Model — APPG Building a chat interface.md",
  "title": "Raschka · Building a chat interface (PDF 422–433)",
  "source_kind": "book",
  "published": "2026",
  "pdf": {
    "path": "AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf",
    "sha256": "907d2936b661289134e5cd9b253594bb6198e7f6e726862925b1d3ae04daae75",
    "first": 422,
    "last": 433
  },
  "entities": {
    "raschka-reasoningbook-appg": [
      "Building a chat interface",
      "artifact",
      "The building a chat interface section in Raschka’s Build a Reasoning Model (From Scratch)."
    ],
    "raschka-reasoningbook-listing-g-1": [
      "Listing G.1 — Downloading Chainlit scripts",
      "artifact",
      "Code listing G.1 in the supplied textbook: Downloading Chainlit scripts"
    ],
    "raschka-reasoningbook-listing-g-2": [
      "Listing G.2 — Chainlit script for single-turn queries",
      "artifact",
      "Code listing G.2 in the supplied textbook: Chainlit script for single-turn queries"
    ],
    "raschka-reasoningbook-listing-g-3": [
      "Listing G.3 — Building a prompt from conversation history",
      "artifact",
      "Code listing G.3 in the supplied textbook: Building a prompt from conversation history"
    ],
    "raschka-reasoningbook-listing-g-4": [
      "Listing G.4 — Trimming the prompt to fit the context window",
      "artifact",
      "Code listing G.4 in the supplied textbook: Trimming the prompt to fit the context window"
    ],
    "chainlit": [
      "Chainlit",
      "technology",
      "Python framework for browser-based chat interfaces with asynchronous message handlers."
    ],
    "raschka-qwen3-single-turn-chat": [
      "Qwen3 single-turn Chainlit app",
      "implementation",
      "Serve Qwen3 streaming inference independently for each user message."
    ],
    "raschka-qwen3-multi-turn-chat": [
      "Qwen3 multi-turn Chainlit app",
      "implementation",
      "Serialize prior dialogue into Qwen3 input and maintain history in the session."
    ],
    "raschka-chainlit-checkpoint-loader": [
      "load_app_model_and_tokenizer",
      "implementation",
      "Load official Qwen3 or user-specified checkpoint with matching tokenizer."
    ],
    "raschka-build-prompt-from-history": [
      "build_prompt_from_history",
      "implementation",
      "Serialize role/content history into chat markers and append the assistant generation header."
    ],
    "raschka-trim-input-tensor": [
      "trim_input_tensor",
      "implementation",
      "Reserve output token capacity by discarding oldest input tokens when necessary."
    ],
    "llm-conversation-history": [
      "Conversation history",
      "artifact",
      "Ordered system, user and assistant messages used as conditioning context."
    ]
  },
  "claims": [
    [
      "build-reasoning-model-book",
      "contains",
      "raschka-reasoningbook-appg",
      "description",
      [
        "r01"
      ],
      {
        "section": "appg"
      }
    ],
    [
      "raschka-reasoningbook-appg",
      "contains",
      "raschka-reasoningbook-listing-g-1",
      "description",
      [
        "r42"
      ],
      {
        "listing": "G.1"
      }
    ],
    [
      "raschka-reasoningbook-appg",
      "contains",
      "raschka-reasoningbook-listing-g-2",
      "description",
      [
        "r50"
      ],
      {
        "listing": "G.2"
      }
    ],
    [
      "raschka-reasoningbook-appg",
      "contains",
      "raschka-reasoningbook-listing-g-3",
      "description",
      [
        "r113"
      ],
      {
        "listing": "G.3"
      }
    ],
    [
      "raschka-reasoningbook-appg",
      "contains",
      "raschka-reasoningbook-listing-g-4",
      "description",
      [
        "r119"
      ],
      {
        "listing": "G.4"
      }
    ],
    [
      "raschka-qwen3-single-turn-chat",
      "uses",
      "chainlit",
      "description",
      [
        "r02",
        "r03",
        "r52",
        "r67"
      ],
      {}
    ],
    [
      "raschka-qwen3-multi-turn-chat",
      "uses",
      "chainlit",
      "description",
      [
        "r100",
        "r101",
        "r126"
      ],
      {}
    ],
    [
      "chainlit",
      "has_value",
      {
        "value": "Install via pip/uv or the optional project dependency, use standalone Python file with decorated on_chat_start/on_message handlers, and launch via chainlit run. The companion repo has single-turn and multi-turn scripts downloaded through download_from_github.",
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
        "r16",
        "r17",
        "r18",
        "r19",
        "r20",
        "r21",
        "r22",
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
        "r39",
        "r40",
        "r41",
        "r42",
        "r43",
        "r44",
        "r45",
        "r46"
      ],
      {
        "listing": "G.1",
        "figure": "G.1"
      }
    ],
    [
      "raschka-qwen3-single-turn-chat",
      "uses",
      "raschka-chainlit-checkpoint-loader",
      "description",
      [
        "r55",
        "r71",
        "r72"
      ],
      {}
    ],
    [
      "raschka-chainlit-checkpoint-loader",
      "has_value",
      {
        "value": "Choose WHICH_MODEL and device; if CHECKPOINT_PATH is absent delegate to pretrained loader, else load matching tokenizer, initialize Qwen3Model with 0.6B config, load custom PyTorch state_dict and move device. Optional compilation; use base tokenizer for chapter 6 RL checkpoints and reasoning tokenizer for chapter 8 tagged distillation checkpoints.",
        "datatype": "text"
      },
      "description",
      [
        "r50",
        "r51",
        "r52",
        "r53",
        "r54",
        "r55",
        "r56",
        "r58",
        "r59",
        "r60",
        "r70",
        "r71",
        "r72",
        "r73",
        "r91",
        "r92",
        "r93",
        "r94",
        "r97",
        "r99"
      ],
      {
        "listing": "G.2"
      }
    ],
    [
      "raschka-qwen3-single-turn-chat",
      "has_value",
      {
        "value": "Initialize session history in on_chat_start, then on_message use only message.content as model input. Tokenize, stream decoded generated tokens into Chainlit message, submit; browser transcript can show previous turns but generation sees only current prompt. Default reasoning model, maximum 38912 new tokens and optional local checkpoint. Launch local server typically localhost:8000.",
        "datatype": "text"
      },
      "description",
      [
        "r48",
        "r55",
        "r61",
        "r62",
        "r63",
        "r64",
        "r65",
        "r66",
        "r67",
        "r68",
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
        "r95"
      ],
      {
        "listing": "G.2",
        "figure": "G.2"
      }
    ],
    [
      "raschka-qwen3-multi-turn-chat",
      "uses",
      "llm-conversation-history",
      "description",
      [
        "r101",
        "r107",
        "r126",
        "r129"
      ],
      {}
    ],
    [
      "raschka-qwen3-multi-turn-chat",
      "uses",
      "raschka-build-prompt-from-history",
      "description",
      [
        "r113",
        "r114",
        "r128"
      ],
      {}
    ],
    [
      "raschka-qwen3-multi-turn-chat",
      "uses",
      "raschka-trim-input-tensor",
      "description",
      [
        "r119",
        "r121",
        "r128"
      ],
      {}
    ],
    [
      "raschka-build-prompt-from-history",
      "has_value",
      {
        "value": "Serialize each message as im_start, role, newline, content, im_end, newline; append optional assistant header. Example system instruction, math question and response, follow-up question now become one prompt.",
        "datatype": "text"
      },
      "description",
      [
        "r102",
        "r103",
        "r104",
        "r105",
        "r106",
        "r107",
        "r108",
        "r109",
        "r110",
        "r113",
        "r114",
        "r115",
        "r116",
        "r117"
      ],
      {
        "listing": "G.3"
      }
    ],
    [
      "raschka-trim-input-tensor",
      "has_value",
      {
        "value": "keep_len=max(1,context_len−max_new_tokens); if input length>keep_len, keep the last keep_len tokens.",
        "datatype": "math"
      },
      "description",
      [
        "r118",
        "r119",
        "r120",
        "r121",
        "r122",
        "r123"
      ],
      {
        "listing": "G.4",
        "condition": "max_new_tokens<context_len; simple truncation can cut old message boundaries."
      }
    ],
    [
      "raschka-qwen3-multi-turn-chat",
      "has_value",
      {
        "value": "Fetch session history, add user message, build formatted prompt, tokenize/truncate, stream generated reply, append reply and save history. Earlier conversation remains part of future conditioning. Intended for official reasoning variant; single-turn trained distillation and RL checkpoints may perform less reliably on multi-turn prompts.",
        "datatype": "text"
      },
      "description",
      [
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
        "r143",
        "r144",
        "r145"
      ],
      {
        "figure": "G.3"
      }
    ],
    [
      "raschka-reasoningbook-listing-g-2",
      "contains",
      "raschka-qwen3-single-turn-chat",
      "description",
      [
        "r50",
        "r55",
        "r67"
      ],
      {
        "scope": "Printed implementation or calculation in the listing."
      }
    ],
    [
      "raschka-reasoningbook-listing-g-3",
      "contains",
      "raschka-build-prompt-from-history",
      "description",
      [
        "r113",
        "r114"
      ],
      {
        "scope": "Printed implementation or calculation in the listing."
      }
    ],
    [
      "raschka-reasoningbook-listing-g-4",
      "contains",
      "raschka-trim-input-tensor",
      "description",
      [
        "r119",
        "r121"
      ],
      {
        "scope": "Printed implementation or calculation in the listing."
      }
    ]
  ],
  "dispositions": {
    "r11": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r23": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r47": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r49": [
      "restatement",
      "Recaps or transitions between the extracted concepts, methods and workflows."
    ],
    "r57": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r69": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r88": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r96": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r98": [
      "navigation",
      "Chapter scope list, heading, folio or reading navigation."
    ],
    "r111": [
      "metadata",
      "Visually reviewed title rule, code listing decoration, or box layout. Original page and text are preserved."
    ],
    "r112": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r124": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r142": [
      "navigation",
      "Running header or printed page number at the page margin."
    ],
    "r146": [
      "metadata",
      "Page inventory has no text, placed images, or vector paths."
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
  "raw_sha256": "d2221262d9faf3f38cf8c05d13266d6debdbaf54312772da59197ce8ee40c741",
  "summary_sha256": "2b2e23b31b0f1235a1882c86da9cbcb12a98665f3ef922c091c7d5e49161671b"
}
-->
