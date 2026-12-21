# Batching and throughput-oriented execution

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|Original PDF pages 390–401]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Batching and throughput-oriented execution

### PDF page 390 · printed page 365 · b01

````text
appendix E
Batching and throughput-
````

### PDF page 390 · printed page 365 · b02

````text
oriented execution
````

### PDF page 390 · printed page 365 · b03

````text
In the code implemented through the book’s chapters, we usually processed one 
prompt or example at a time. This kept the code compact and easier to understand, 
and it also helped keep the resource requirements more manageable. The code in 
this book is already expensive to run, so adding batching support everywhere would 
often increase complexity without providing much real benefit, depending on your 
available hardware.
````

### PDF page 390 · printed page 365 · b04

````text
That being said, if you have access to relatively modern GPUs with enough mem­
ory, batched execution, illustrated in figure E.1, can be very useful. For example, if 
we want to evaluate many problems, sample several responses per prompt, or train 
on multiple examples at once, batching can help increase throughput and reduce 
the overall time required.
````

### PDF page 390 · printed page 365 · b05

````text
This appendix explains the broad idea behind batching and shows how you can use 
the batched implementations in the supplementary materials across various chapters.
````

### PDF page 390 · printed page 365 · b06

````text
E.1	
Why batching helps
````

### PDF page 390 · printed page 365 · b07

````text
When we talk about computational performance, it helps to separate the following 
overall goals:
````

### PDF page 390 · printed page 365 · b08

````text
¡ Latency: how quickly we get the answer for one prompt
````

### PDF page 390 · printed page 365 · b09

````text
¡ Throughput: how many prompts we can process in a fixed amount of time
````

### PDF page 390 · printed page 365 · b10

````text
Single-example generation is often best used for understanding the conceptual imple­
mentation of a concept, minimizing latency, and debugging. Batching can be seen
````

### PDF page 390 · printed page 365 · b11

````text
365
````

### PDF page 390 · printed page 365 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=390|View original page]]

### PDF page 391 · printed page 366 · b01

````text
366
Appendix E  Batching and throughput-oriented execution
````

### PDF page 391 · printed page 366 · b02

````text
Single-example generation
````

### PDF page 391 · printed page 366 · b03

````text
x = 4
````

### PDF page 391 · printed page 366 · b04

````text
24
````

### PDF page 391 · printed page 366 · b05

````text
8.
````

### PDF page 391 · printed page 366 · b06

````text
1
2
3
````

### PDF page 391 · printed page 366 · b07

````text
LLM
````

### PDF page 391 · printed page 366 · b08

````text
LLM
````

### PDF page 391 · printed page 366 · b09

````text
LLM
````

### PDF page 391 · printed page 366 · b10

````text
Solve 2x + 3 = 11
````

### PDF page 391 · printed page 366 · b11

````text
Compute 7^2 - 5^2
````

### PDF page 391 · printed page 366 · b12

````text
Simplify 12/3 + 4
implify 12/3 + 
````

### PDF page 391 · printed page 366 · b13

````text
Batched generation
````

### PDF page 391 · printed page 366 · b14

````text
x = 4
````

### PDF page 391 · printed page 366 · b15

````text
In the regular, sequential model,
one prompt is processed at a time.
````

### PDF page 391 · printed page 366 · b16

````text
24
8.
````

### PDF page 391 · printed page 366 · b17

````text
LLM
````

### PDF page 391 · printed page 366 · b18

````text
In the batched mode,
multiple prompts are
processed simultaneously.
````

### PDF page 391 · printed page 366 · b19

````text
Solve 2x + 3 = 11
Compute 7^2 - 5^2
Simplify 12/3 + 4
````

### PDF page 391 · printed page 366 · b20

````text
Figure E.1  An overview of single-example versus batched generation. In batched generation, several 
prompts are packed into one batch, processed in parallel, and then decoded together to improve 
throughput.
````

### PDF page 391 · printed page 366 · b21

````text
as an extension of single-example generation that primarily targets throughput. For 
example, if we want to evaluate hundreds of problems on MATH-500, generate several 
self-consistency samples, or train on a larger distillation dataset, batching can reduce 
total runtime substantially on suitable hardware.
````

### PDF page 391 · printed page 366 · b22

````text
But batching is not automatically faster on every device. Small models on CPUs or 
less optimized GPUs may benefit only a little, or not at all, because they introduce addi­
tional code complexity, including padding and other overheads, that can offset the 
gains from batching parallelism.
````

### PDF page 391 · printed page 366 · b23

````text
Batching is best understood as a throughput optimization, not as a universal speedup.
````

### PDF page 391 · printed page 366 · b24

````text
E.2	
Running batched generation
````

### PDF page 391 · printed page 366 · b25

````text
The main technical obstacle in batching is that prompts usually have different lengths. 
One math problem may tokenize to 40 tokens while another may tokenize to 120 
tokens, but PyTorch tensors still have to be rectangular. So if we want to run several 
````

### PDF page 391 · printed page 366 · visual evidence

Page inventory records 0 embedded image placements and 47 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=391|View original page]]

### PDF page 392 · printed page 367 · b01

````text
	
367
Running batched generation
````

### PDF page 392 · printed page 367 · b02

````text
prompts together, we need a way to pad shorter rows and keep track of which positions 
are real tokens and which are just padding tokens.
````

### PDF page 392 · printed page 367 · b03

````text
Padding tokens are placeholder tokens that are added to a prompt to make it a 
certain length. For example, to extend a three-token prompt "3 + 3" to a five-token 
prompt, we may add two additional padding tokens to the right or the left: "<pad><pad> 
````

### PDF page 392 · printed page 367 · b04

````text
3 + 3". (In practice, it doesn’t matter which token we use as a padding token; it’s com­
mon to use an end-of-sequence token like <eos> or <|endoftext|>.)
````

### PDF page 392 · printed page 367 · b05

````text
Conceptually, padding and keeping track of padded positions make batched gener­
ation more complicated than single-prompt generation. In the book, we used the Qwen­
````

### PDF page 392 · printed page 367 · b06

````text
3Model class from reasoning_from_scratch.qwen3, which is the plain single-­example 
implementation explained in appendix C.
````

### PDF page 392 · printed page 367 · b07

````text
For batched generation, the book’s supplementary materials therefore include a 
separate Qwen3Model class in reasoning_from_scratch.qwen3_batched. It can be used as 
a drop-in replacement, and it adds the bookkeeping needed for padding-aware execu­
tion in batching.
````

### PDF page 392 · printed page 367 · b08

````text
Let’s look at a single-sequence example that looks very similar to the code we used 
earlier in book. In the following listing, we apply it to two very small prompts, but we still 
run them one after the other.
````

### PDF page 392 · printed page 367 · b09

````text
Listing E.1  Single-example generation
````

### PDF page 392 · printed page 367 · b10

````text
The two prompts we 
sequentially process
````

### PDF page 392 · printed page 367 · b11

````text
import torch
 
from reasoning_from_scratch.ch02 import (
    get_device,
    generate_text_basic_stream_cache,
)
from reasoning_from_scratch.ch03 import (
    load_model_and_tokenizer,
    render_prompt,
)
 
device = get_device()
model, tokenizer = load_model_and_tokenizer(
    which_model="base",
    device=device,
    use_compile=False,
)
 
for problem in ["2+2?", "3+3=6?"]:  
    prompt = render_prompt(problem)
    input_ids = torch.tensor(
        tokenizer.encode(prompt),
        dtype=torch.long,
        device=device,
    ).unsqueeze(0)
 
    for token in generate_text_basic_stream_cache(
        model=model,
````

### PDF page 392 · printed page 367 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=392|View original page]]

### PDF page 393 · printed page 368 · b01

````text
368
Appendix E  Batching and throughput-oriented execution
````

### PDF page 393 · printed page 368 · b02

````text
Force a new line after each answer.
````

### PDF page 393 · printed page 368 · b03

````text
        token_ids=input_ids,
        max_new_tokens=32,
        eos_token_id=tokenizer.eos_token_id,
    ):
        next_token_id = token.squeeze(0)
        print(tokenizer.decode(next_token_id.tolist()), end="", flush=True)
 
    print()  
````

### PDF page 393 · printed page 368 · b04

````text
This is the resulting output:
````

### PDF page 393 · printed page 368 · b05

````text
 \boxed{4}
 \boxed{6}
````

### PDF page 393 · printed page 368 · b06

````text
The code in listing E.1 is still ordinary single-example generation. We render the 
prompt, tokenize it, add a batch dimension of size 1, and then stream the generated 
tokens as they arrive. This is conceptually simple, which is why we used this style in the 
book.
````

### PDF page 393 · printed page 368 · b07

````text
Listing E.2 shows the corresponding batched version. The overall workflow is similar, 
but now we switch to reasoning_from_scratch.qwen3_batched, tokenize both prompts 
up front, left-pad them to the same length, and generate them together.
````

### PDF page 393 · printed page 368 · b08

````text
Listing E.2  Batched generation
````

### PDF page 393 · printed page 368 · b09

````text
Left-pad shorter sequences so all prompts 
in the batch have the same length.
````

### PDF page 393 · printed page 368 · b10

````text
from reasoning_from_scratch.qwen3_batched import (
    generate_text_basic_batched_cache,
    load_model_and_tokenizer,
)
 
model, tokenizer = load_model_and_tokenizer(
    which_model="base",
    device=device,
    use_compile=False,
)
 
problems = ["2+2?", "3+3=6?"]
prompts = [render_prompt(problem) for problem in problems]
tokenized = [tokenizer.encode(p) for p in prompts]
pad_id = tokenizer.pad_token_id
max_len = max(len(t) for t in tokenized)
 
left_padded = [  
    [pad_id] * (max_len - len(t)) + t
    for t in tokenized
]
input_ids = torch.tensor(left_padded, dtype=torch.long, device=device)
 
generated = generate_text_basic_batched_cache(
    model=model,
    token_ids=input_ids,
    max_new_tokens=32,
````

### PDF page 393 · printed page 368 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=393|View original page]]

### PDF page 394 · printed page 369 · b01

````text
	
369
Padding and attention masks
````

### PDF page 394 · printed page 369 · b02

````text
Needed so generation can 
distinguish real tokens from padding
````

### PDF page 394 · printed page 369 · b03

````text
    eos_token_id=tokenizer.eos_token_id,
    pad_id=pad_id,  
)
 
for row in generated:
    eos_pos = (row == tokenizer.eos_token_id).nonzero(as_tuple=True)[0]
    if len(eos_pos) > 0:
        row = row[:eos_pos[0]]
    print(tokenizer.decode(row.tolist()))
````

### PDF page 394 · printed page 369 · b04

````text
The results are the same as before, but this time they are produced in parallel:
````

### PDF page 394 · printed page 369 · b05

````text
 \boxed{4}
 \boxed{6}
````

### PDF page 394 · printed page 369 · b06

````text
In this example, we used the nonstreaming batched helper, so we need to wait until 
the whole batch is finished before decoding and printing the results. That keeps the 
example simple and makes it easier to see the role of the padding before we dig into 
the internal masking logic.
````

### PDF page 394 · printed page 369 · b07

````text
There is also a more optimized variant of the text generation function, generate_
````

### PDF page 394 · printed page 369 · b08

````text
text_basic_batched_cache_stop, which removes finished rows from the active compute 
batch instead of carrying them along until the longest row finishes. In contrast, the 
````

### PDF page 394 · printed page 369 · b09

````text
generate_text_basic_batched_cache we used in listing E.2 keeps every row in the active 
batch for every decode step.
````

### PDF page 394 · printed page 369 · b10

````text
In generate_text_basic_batched_cache, once a row has emitted EOS, the imple­
mentation forces that row to keep producing EOS so that the batch shape stays aligned, 
even though the row is already finished from the perspective of the final decoded out­
put. The difference between these two functions is illustrated in figure E.2. Note that 
Qwen3 uses <|endoftext|> as the EOS token for the base model, but figure E.2 labels it 
simply as <eos> for visual compactness.
````

### PDF page 394 · printed page 369 · b11

````text
The next section goes into a bit more detail about how the padding is handled 
internally.
````

### PDF page 394 · printed page 369 · b12

````text
E.3	
Padding and attention masks
````

### PDF page 394 · printed page 369 · b13

````text
In single-example mode, if we tokenize a short prompt such as "2+2?", we can pass it to 
the model as a simple tensor of shape (1, 4):
````

### PDF page 394 · printed page 369 · b14

````text
input_ids = torch.tensor([[17, 10, 17, 30]])
````

### PDF page 394 · printed page 369 · b15

````text
Internally, the model builds a standard causal attention mask so that each position 
can attend only to itself and earlier tokens. If you are unfamiliar with causal atten­
tion masks and self-attention, my article titled “Understanding and Coding Self-­
Attention, Multi-Head Attention, Causal-Attention, and Cross-Attention in LLMs,” 
provides more background information: https://magazine.sebastianraschka.com/p/
understanding-and-coding-self-attention.
````

### PDF page 394 · printed page 369 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=394|View original page]]

### PDF page 395 · printed page 370 · b01

````text
370
Appendix E  Batching and throughput-oriented execution
````

### PDF page 395 · printed page 370 · b02

````text
In single-sequence generation via generate_text_basic_stream_cache,
we keep on generating until we encounter an end-of-sequence token (<eos>).
````

### PDF page 395 · printed page 370 · b03

````text
Step 1
Step 2
Step 3
Step 4
````

### PDF page 395 · printed page 370 · b04

````text
1
````

### PDF page 395 · printed page 370 · b05

````text
"Solve 2x + 3 = 11" 
x
=
 4
<eos> 
````

### PDF page 395 · printed page 370 · b06

````text
In batched generation via generate_text_basic_batched_cache, we keep
on generating until all sequences omit an <eos> token. Then we remove all
extra tokens generated in postprocessing.
````

### PDF page 395 · printed page 370 · b07

````text
Step 1
Step 2
Step 3
Step 4
````

### PDF page 395 · printed page 370 · b08

````text
4
````

### PDF page 395 · printed page 370 · b09

````text
<eos>
````

### PDF page 395 · printed page 370 · b10

````text
x
````

### PDF page 395 · printed page 370 · b11

````text
=
````

### PDF page 395 · printed page 370 · b12

````text
"Solve 2x + 3 = 11"
````

### PDF page 395 · printed page 370 · b13

````text
<eos>
````

### PDF page 395 · printed page 370 · b14

````text
<eos>
````

### PDF page 395 · printed page 370 · b15

````text
24
````

### PDF page 395 · printed page 370 · b16

````text
<eos>
````

### PDF page 395 · printed page 370 · b17

````text
2
````

### PDF page 395 · printed page 370 · b18

````text
 
````

### PDF page 395 · printed page 370 · b19

````text
 
````

### PDF page 395 · printed page 370 · b20

````text
"Compute 7^2 - 5^2"
````

### PDF page 395 · printed page 370 · b21

````text
<eos>
````

### PDF page 395 · printed page 370 · b22

````text
<eos>
````

### PDF page 395 · printed page 370 · b23

````text
8
````

### PDF page 395 · printed page 370 · b24

````text
.
````

### PDF page 395 · printed page 370 · b25

````text
"Simplify 12/3 + 4"
````

### PDF page 395 · printed page 370 · b26

````text
In batched generation via generate_text_basic_batched_cache_stop, we
remove sequences from further generation steps once they have generated an <eos>
token.
````

### PDF page 395 · printed page 370 · b27

````text
Step 1
Step 2
Step 3
Step 4
````

### PDF page 395 · printed page 370 · b28

````text
<eos>
````

### PDF page 395 · printed page 370 · b29

````text
4 
````

### PDF page 395 · printed page 370 · b30

````text
"Solve 2x + 3 = 11"
````

### PDF page 395 · printed page 370 · b31

````text
x
````

### PDF page 395 · printed page 370 · b32

````text
= 
````

### PDF page 395 · printed page 370 · b33

````text
3
````

### PDF page 395 · printed page 370 · b34

````text
"Compute 7^2 - 5^2"
````

### PDF page 395 · printed page 370 · b35

````text
24
````

### PDF page 395 · printed page 370 · b36

````text
<eos> 
````

### PDF page 395 · printed page 370 · b37

````text
"Simplify 12/3 + 4"
````

### PDF page 395 · printed page 370 · b38

````text
8
````

### PDF page 395 · printed page 370 · b39

````text
.
````

### PDF page 395 · printed page 370 · b40

````text
<eos>
````

### PDF page 395 · printed page 370 · b41

````text
Figure E.2  Sequential generation (1) versus regular batched generation (2) and early-stop batched generation 
(3). The regular batched helper (2) keeps finished rows in the batch as placeholder EOS rows, whereas the _stop 
variant (3) removes finished rows from the active compute batch as soon as they emit EOS.
````

### PDF page 395 · printed page 370 · b42

````text
The causal attention mask for the "2+2?" prompt is illustrated in figure E.3. In the 
causal mask, the value 1 means “masked out” and 0 means “allowed.” In this figure, 
the first token cannot look ahead to later positions, the second token can look only 
at the first two positions, and so on. This is the standard autoregressive masking 
pattern.
````

### PDF page 395 · printed page 370 · b43

````text
Batching changes the situation because different prompts usually have differ­
ent lengths. Suppose we process "2+2?" together with the slightly longer prompt, 
````

### PDF page 395 · printed page 370 · b44

````text
"3+3=6?".
````

### PDF page 395 · printed page 370 · visual evidence

Page inventory records 0 embedded image placements and 28 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=395|View original page]]

### PDF page 396 · printed page 371 · b01

````text
	
371
Chapter 3: Batched MATH-500 evaluation
````

### PDF page 396 · printed page 371 · b02

````text
Token IDs corresponding to the input prompt,
obtained via tokenizer.encode(prompt)
````

### PDF page 396 · printed page 371 · b03

````text
1
````

### PDF page 396 · printed page 371 · b04

````text
prompt = "2+2?"
````

### PDF page 396 · printed page 371 · b05

````text
Tokenized prompt
converted into an input
tensor as LLM input
````

### PDF page 396 · printed page 371 · b06

````text
2
````

### PDF page 396 · printed page 371 · b07

````text
tokenized = [17, 10, 17, 30]
````

### PDF page 396 · printed page 371 · b08

````text
3
````

### PDF page 396 · printed page 371 · b09

````text
input_ids = torch.tensor([[17, 10, 17, 30]])
````

### PDF page 396 · printed page 371 · b10

````text
The token “2” (token ID 17)
can only attend itself, not
future tokens in the
sequence.
````

### PDF page 396 · printed page 371 · b11

````text
17   10   17   30
````

### PDF page 396 · printed page 371 · b12

````text
17 
````

### PDF page 396 · printed page 371 · b13

````text
0
1
1
1
````

### PDF page 396 · printed page 371 · b14

````text
4
````

### PDF page 396 · printed page 371 · b15

````text
10 
````

### PDF page 396 · printed page 371 · b16

````text
0
0
1
1
````

### PDF page 396 · printed page 371 · b17

````text
0
0
0
1
````

### PDF page 396 · printed page 371 · b18

````text
17 
````

### PDF page 396 · printed page 371 · b19

````text
0
0
0
0
````

### PDF page 396 · printed page 371 · b20

````text
30
````

### PDF page 396 · printed page 371 · b21

````text
causal_mask = [
    [0, 1, 1, 1],
    [0, 0, 1, 1],
    [0, 0, 0, 1],
    [0, 0, 0, 0],
]
````

### PDF page 396 · printed page 371 · b22

````text
Causal mask for a
4-token prompt
````

### PDF page 396 · printed page 371 · b23

````text
Positions with a “1” are
masked, meaning they are
hidden.
````

### PDF page 396 · printed page 371 · b24

````text
Figure E.3  The causal mask used in single-example generation. Tokens can attend only to themselves 
and earlier positions, which is the standard autoregressive setup.
````

### PDF page 396 · printed page 371 · b25

````text
Since PyTorch tensors must be rectangular, the shorter row has to be padded to match 
the longer one, as illustrated in figure E.4 with left padding.
````

### PDF page 396 · printed page 371 · b26

````text
Figure E.4 shows that we keep an additional attn_mask internally. This mask is used 
to keep track of the padded positions, where True means padded and False means 
not padded. We use this additional attn_mask to identify the tokens in the causal 
mask that correspond to pad token IDs. Masking padded keys and zeroing padded 
queries are important steps to make batching behave similarly to the single-example 
execution.
````

### PDF page 396 · printed page 371 · b27

````text
In the remainder of this appendix, you will see how to use scripts from the book’s sup­
plementary materials that implement the optional batched variants for different chapters.
````

### PDF page 396 · printed page 371 · b28

````text
E.4	
Chapter 3: Batched MATH-500 evaluation
````

### PDF page 396 · printed page 371 · b29

````text
The book’s supplementary materials include a script for the single-example evaluation 
method from chapter 3 that you can download and run directly using the download 
function we introduced in chapter 7.
````

### PDF page 396 · printed page 371 · visual evidence

Page inventory records 0 embedded image placements and 74 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=396|View original page]]

### PDF page 397 · printed page 372 · b01

````text
372
Appendix E  Batching and throughput-oriented execution
````

### PDF page 397 · printed page 372 · b02

````text
1
````

### PDF page 397 · printed page 372 · b03

````text
prompts = ["2+2?", "3+3=6?"]
````

### PDF page 397 · printed page 372 · b04

````text
We now have two prompts
being tokenized via
tokenizer.encode(prompt).
````

### PDF page 397 · printed page 372 · b05

````text
Internally, the attn_mask is then used to identify
which positions in the causal mask should be masked
(because we want to ignore padding tokens in the
computation).
````

### PDF page 397 · printed page 372 · b06

````text
2
````

### PDF page 397 · printed page 372 · b07

````text
4
````

### PDF page 397 · printed page 372 · b08

````text
tokenized = [
    [17, 10, 17, 30],
    [18, 10, 18, 28, 21, 30],
]
````

### PDF page 397 · printed page 372 · b09

````text
 0, 1, 1, 1],
````

### PDF page 397 · printed page 372 · b10

````text
We add padding tokens to
the first prompt so that all
prompts have equal lengths.
````

### PDF page 397 · printed page 372 · b11

````text
The padding tokens are
masked out via the 1’s;
inside the larger causal
mask, we have a causal
mask that looks like the
4-token causal mask
from before.
````

### PDF page 397 · printed page 372 · b12

````text
 
 
 
````

### PDF page 397 · printed page 372 · b13

````text
0, 0, 1, 1],
0, 0, 0, 1],
0, 0, 0, 0],
````

### PDF page 397 · printed page 372 · b14

````text
mask_prompt_1 = [
    [1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1],
    [1, 1,
    [1, 1,
    [1, 1,
    [1, 1,
]
````

### PDF page 397 · printed page 372 · b15

````text
padded = [
    [151643, 151643, 17, 10, 17, 30],
    [    18,     10, 18, 28, 21, 30],
]
````

### PDF page 397 · printed page 372 · b16

````text
5
````

### PDF page 397 · printed page 372 · b17

````text
The attn_mask stores information about
which prompt token IDs are padding
tokens (0) and which are “real” token IDs (1).
````

### PDF page 397 · printed page 372 · b18

````text
3
````

### PDF page 397 · printed page 372 · b19

````text
attn_mask = torch.tensor([
    [True, True,   False, False, False, False],
    [False, False, False, False, False, False],
])
````

### PDF page 397 · printed page 372 · b20

````text
mask_prompt_2 = [
    [0, 1, 1, 1, 1, 1],
    [0, 0, 1, 1, 1, 1],
    [0, 0, 0, 1, 1, 1],
    [0, 0, 0, 0, 1, 1],
    [0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 1],
]
````

### PDF page 397 · printed page 372 · b21

````text
There are no padding tokens
in the second prompt, so this
looks like a regular causal mask.
````

### PDF page 397 · printed page 372 · b22

````text
Figure E.4  Left padding in batched generation. The shorter row is padded up to the maximum sequence length in 
the batch, and the padding-aware mask ensures that these padded positions do not affect attention.
````

### PDF page 397 · printed page 372 · b23

````text
Listing E.3  Downloading the single-example evaluation script
````

### PDF page 397 · printed page 372 · b24

````text
from reasoning_from_scratch.ch07 import download_from_github
 
download_from_github(
    "ch03/02_math500-verifier-scripts/evaluate_math500.py"
)
download_from_github(
    "ch03/01_main-chapter-code/math500_test.json",
    out="math500_test.json",
)
````

### PDF page 397 · printed page 372 · b25

````text
After downloading the script and dataset via listing E.3, we can run the single-example 
evaluation from the terminal as follows (if you are not using uv, simply replace uv run 
with python):
````

### PDF page 397 · printed page 372 · b26

````text
uv run evaluate_math500.py \
  --dataset_size 500 \
  --which_model "reasoning"
````

### PDF page 397 · printed page 372 · visual evidence

Page inventory records 0 embedded image placements and 38 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=397|View original page]]

### PDF page 398 · printed page 373 · b01

````text
	
373
Chapter 4: Batched self-consistency sampling
````

### PDF page 398 · printed page 373 · b02

````text
The supplementary material also includes a batched version that applies the batch­
ing method we discussed previously. The download is almost identical, except that we 
replace evaluate_math500.py with evaluate_math500_batched.py.
````

### PDF page 398 · printed page 373 · b03

````text
Listing E.4  Downloading the evaluation script with batch support
````

### PDF page 398 · printed page 373 · b04

````text
download_from_github(
    "ch03/02_math500-verifier-scripts/evaluate_math500_batched.py"
)
````

### PDF page 398 · printed page 373 · b05

````text
The use of the batched script is very similar to the nonbatched version, except that we 
now provide an additional --batch_size argument to specify how many prompts and 
answers the model should process in parallel:
````

### PDF page 398 · printed page 373 · b06

````text
uv run evaluate_math500_batched.py \
  --dataset_size 500 \
  --which_model "reasoning" \
  --batch_size 64
````

### PDF page 398 · printed page 373 · b07

````text
The ideal batch size depends entirely on what your hardware can handle, so it’s best to 
start with a smaller value and scale upward until you hit the throughput and memory 
limit that makes sense for your setup.
````

### PDF page 398 · printed page 373 · b08

````text
We will return to a comparison of single-example and batched generation perfor­
mance at the end of this appendix.
````

### PDF page 398 · printed page 373 · b09

````text
E.5	
Chapter 4: Batched self-consistency sampling
````

### PDF page 398 · printed page 373 · b10

````text
The optional self_consistency_math500_batched.py script for chapter 4 does not mix 
different prompts into one padded tensor. Instead, it repeats the same prompt num_
````

### PDF page 398 · printed page 373 · b11

````text
samples times and samples several continuations in parallel for self-consistency voting, 
because parallelizing over the different numbers of samples for each prompt is a natu­
ral angle we can take advantage of.
````

### PDF page 398 · printed page 373 · b12

````text
Because every row starts from the same prompt length, this script can use the regu­
lar Qwen3Model from reasoning_from_scratch.qwen3 instead of reasoning_from_scratch
````

### PDF page 398 · printed page 373 · b13

````text
.qwen3_batched. In other words, the batch dimension here is used for multiple sampled 
rollouts of the same prompt, not for padding together unrelated prompts of different 
lengths.
````

### PDF page 398 · printed page 373 · b14

````text
You can download the script as shown next.
````

### PDF page 398 · printed page 373 · b15

````text
Listing E.5  Downloading self-consistency sampling with batch support
````

### PDF page 398 · printed page 373 · b16

````text
download_from_github(
    "ch04/02_math500-inference-scaling-scripts/"
    "self_consistency_math500_batched.py"
)
````

### PDF page 398 · printed page 373 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=398|View original page]]

### PDF page 399 · printed page 374 · b01

````text
374
Appendix E  Batching and throughput-oriented execution
````

### PDF page 399 · printed page 374 · b02

````text
To download the nonbatched version instead, simply remove the "_batched" part from 
the filename in listing E.5.
````

### PDF page 399 · printed page 374 · b03

````text
We can run the batched script as follows, and the syntax for the nonbatched script is 
otherwise the same:
````

### PDF page 399 · printed page 374 · b04

````text
uv run self_consistency_math500_batched.py \
  --which_model base \
  --temperature 0.9 \
  --top_p 0.9 \
  --num_samples 3 \
  --dataset_size 500 \
  --prompt_suffix "\n\nExplain step by step."
````

### PDF page 399 · printed page 374 · b05

````text
E.6	
Chapter 6: Batched GRPO rollouts
````

### PDF page 399 · printed page 374 · b06

````text
Self-refinement in chapter 5 is fundamentally sequential and therefore does not ben­
efit much from simple batching. In principle, you could run self-refinement loops for 
multiple inputs in parallel, but that is nontrivial to implement and is therefore not part 
of the book’s supplementary material. Instead, the next batched example appears in 
the chapter 6 RLVR code.
````

### PDF page 399 · printed page 374 · b07

````text
In chapter 6, we again use the same prompt for multiple rollouts, so no padding is 
required. As in section E.5, the code can therefore stay with the regular Qwen3Model 
class from reasoning_from_scratch.qwen3. The relevant scripts can be fetched as 
follows.
````

### PDF page 399 · printed page 374 · b08

````text
Listing E.6  Downloading the RLVR script with batch support
````

### PDF page 399 · printed page 374 · b09

````text
download_from_github(
    "ch06/02_rlvr_grpo_scripts_intro/"
    "rlvr_grpo_original_no_kl_batched.py"
)
````

### PDF page 399 · printed page 374 · b10

````text
As before, to download the single-generation script, simply drop "_batched" from the 
filename in listing E.6.
````

### PDF page 399 · printed page 374 · b11

````text
A typical batched run looks like this:
````

### PDF page 399 · printed page 374 · b12

````text
uv run rlvr_grpo_original_no_kl_batched.py \
  --num_rollouts 8 \
  --batch_size 4 \
  --max_new_tokens 512
````

### PDF page 399 · printed page 374 · b13

````text
Here, --batch_size controls how many rollouts are generated in parallel within one 
training step. This improves throughput, but it also increases memory pressure, so you 
may need to reduce --num_rollouts or --max_new_tokens.
````

### PDF page 399 · printed page 374 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=399|View original page]]

### PDF page 400 · printed page 375 · b01

````text
	
375
Single-sequence vs. batch generation
````

### PDF page 400 · printed page 375 · b02

````text
E.7	
Chapter 8: Batched distillation
````

### PDF page 400 · printed page 375 · b03

````text
Chapter 8 returns to the padding-aware style from chapter 3 because the distillation 
examples have different prompt and answer lengths. In other words, we are again 
batching unrelated examples of different lengths into a single rectangular tensor, 
which means that masking and padding matter again. You can download the batched 
training script and fetch a sample training dataset as follows.
````

### PDF page 400 · printed page 375 · b04

````text
Listing E.7  Downloading the distillation script with batch support
````

### PDF page 400 · printed page 375 · b05

````text
from reasoning_from_scratch.ch08 import load_distill_data
 
download_from_github(
    "ch08/04_train_with_distillation/distill_batched.py"
)
_ = load_distill_data(
    partition="deepseek-r1-math-train",
    local_path="deepseek-r1-math-train.json",
)
````

### PDF page 400 · printed page 375 · b06

````text
For the nonbatched version, remove the "_batched" part from the filename in listing 
E.7. A representative run of the batched version looks like this:
````

### PDF page 400 · printed page 375 · b07

````text
uv run distill_batched.py \
  --data_path deepseek-r1-math-train.json \
  --dataset_size 500 \
  --validation_size 10 \
  --epochs 2 \
  --use_think_tokens \
  --batch_size 32
````

### PDF page 400 · printed page 375 · b08

````text
Here, --batch_size lets us process multiple distillation examples per optimization 
step. But because training also has to store activations, the resource demands can be 
much higher than in the chapter 3 evaluator, so chapter 8 introduces the training ana­
logue of the padding-aware batching strategy discussed earlier in this appendix.
````

### PDF page 400 · printed page 375 · b09

````text
E.8	
Single-sequence vs. batch generation
````

### PDF page 400 · printed page 375 · b10

````text
The supplementary scripts in chapters 3 and 8 batch together different-length exam­
ples, so they need padding-aware attention masks and more careful bookkeeping. 
Chapters 4 and 6 batch repeated copies of the same prompt or rollout setup, so they 
can stay with the regular model implementation and avoid the more complicated pad­
ding logic.
````

### PDF page 400 · printed page 375 · b11

````text
Either way, batched generation can result in higher throughput and shorter run­
times, at the cost of increased RAM use. Table 8.1 compares single to batched genera­
tion using the settings shown in the previous sections.
````

### PDF page 400 · printed page 375 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=400|View original page]]

### PDF page 401 · printed page 376 · b01

````text
376
Appendix E  Batching and throughput-oriented execution
````

### PDF page 401 · printed page 376 · b02

````text
Table E.1  RAM use and runtime comparison
````

### PDF page 401 · printed page 376 · b03

````text
DGX Spark 
````

### PDF page 401 · printed page 376 · b04

````text
Script
Batch 
````

### PDF page 401 · printed page 376 · b05

````text
size
RAM
H100 total 
````

### PDF page 401 · printed page 376 · b06

````text
time
````

### PDF page 401 · printed page 376 · b07

````text
total time
````

### PDF page 401 · printed page 376 · b08

````text
1
evaluate_math500.py
-
1.8 GB
90 min
174 min
````

### PDF page 401 · printed page 376 · b09

````text
2
evaluate_math500_batched.py
64
23.39 GB
16 min
108 min
````

### PDF page 401 · printed page 376 · b10

````text
3
self_consistency_math500.py
-
1.79 GB
252 min
340 min
````

### PDF page 401 · printed page 376 · b11

````text
3
2.45 GB
129 min
243 min
````

### PDF page 401 · printed page 376 · b12

````text
4
self_consistency_math500_
batched.py
````

### PDF page 401 · printed page 376 · b13

````text
5
rlvr_grpo_original_no_kl.py
-
43.35 GB
68 min
63 min
````

### PDF page 401 · printed page 376 · b14

````text
4
44.91 GB
19 min
23 min
````

### PDF page 401 · printed page 376 · b15

````text
6
rlvr_grpo_original_no_kl_
batched.py
````

### PDF page 401 · printed page 376 · b16

````text
7
distill.py
-
8.29 GB
10 min
32 min
````

### PDF page 401 · printed page 376 · b17

````text
8
distill_batched.py
4
8.34 GB
9 min
28 min
````

### PDF page 401 · printed page 376 · b18

````text
As shown in table E.1, the batched variants are always faster than the single-sequence 
variants. In most cases, the difference is very noticeable. One exception is distilla­
tion (rows 7 and 8), where batching only yields a modest advantage. This could be 
because the GPU is already well utilized in single-batch mode, and the extra overhead 
of batched generation from the additional mask generation is not worth it, given the 
small size of the Qwen3 6-billion-parameter model.
````

### PDF page 401 · printed page 376 · visual evidence

Page inventory records 0 embedded image placements and 79 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=401|View original page]]
