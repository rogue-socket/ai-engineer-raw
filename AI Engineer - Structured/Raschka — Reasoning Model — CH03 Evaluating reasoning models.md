# Evaluating reasoning models

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=82|Original PDF pages 82–118]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Evaluating reasoning models

### PDF page 82 · printed page 57 · b01

````text
Evaluating 
reasoning models
````

### PDF page 82 · printed page 57 · b02

````text
3
````

### PDF page 82 · printed page 57 · b03

````text
This chapter covers
````

### PDF page 82 · printed page 57 · b04

````text
¡ Extracting final answers reliably from an LLM 
````

### PDF page 82 · printed page 57 · b05

````text
response
````

### PDF page 82 · printed page 57 · b06

````text
¡ Verifying answer correctness by comparing an 
````

### PDF page 82 · printed page 57 · b07

````text
LLM’s output to the reference solution using a 
symbolic math solver
````

### PDF page 82 · printed page 57 · b08

````text
¡ Running a full evaluation pipeline that loads a 
````

### PDF page 82 · printed page 57 · b09

````text
pretrained model, generates outputs, and grades 
them against a dataset
````

### PDF page 82 · printed page 57 · b10

````text
Evaluation is what lets us distinguish between LLMs that merely sound convinc­
ing and those that can solve problems correctly. LLM evaluation techniques span 
a broad range of approaches, from measuring task accuracy to making sure that 
LLMs adhere to specific safety standards. In this chapter, “evaluate” means quanti­
tatively testing a model on many examples and scoring its outputs against reference 
answers.
````

### PDF page 82 · printed page 57 · b11

````text
57
````

### PDF page 82 · printed page 57 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=82|View original page]]

### PDF page 83 · printed page 58 · b01

````text
58
Chapter 3  Evaluating reasoning models
````

### PDF page 83 · printed page 58 · b02

````text
More specifically, we’ll focus on implementing a verification-based method that 
checks whether an LLM can solve math problems accurately by comparing its answers 
against reference solutions using a calculator-like implementation.
````

### PDF page 83 · printed page 58 · b03

````text
This verifier is particularly useful because it not only evaluates performance on math 
tasks but also introduces the principle of verifiable rewards, the foundation of the rein­
forcement learning approach to reasoning models that we’ll implement in chapter 6. 
````

### PDF page 83 · printed page 58 · b04

````text
This chapter focuses on
model evaluation.
These LLM basics were
covered in the previous
chapter.
````

### PDF page 83 · printed page 58 · b05

````text
Stage 4: Reasoning
````

### PDF page 83 · printed page 58 · b06

````text
Stage 2: Measuring
````

### PDF page 83 · printed page 58 · b07

````text
performance
````

### PDF page 83 · printed page 58 · b08

````text
with training
(chapters 6 to 8)
````

### PDF page 83 · printed page 58 · b09

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 83 · printed page 58 · b10

````text
Stage 1: LLM basics
````

### PDF page 83 · printed page 58 · b11

````text
4
````

### PDF page 83 · printed page 58 · b12

````text
2
````

### PDF page 83 · printed page 58 · b13

````text
without training
(chapters 4 and 5)
````

### PDF page 83 · printed page 58 · b14

````text
(chapter 2)
````

### PDF page 83 · printed page 58 · b15

````text
Evaluation
````

### PDF page 83 · printed page 58 · b16

````text
Training
techniques
````

### PDF page 83 · printed page 58 · b17

````text
3
````

### PDF page 83 · printed page 58 · b18

````text
1
````

### PDF page 83 · printed page 58 · b19

````text
Conventional
````

### PDF page 83 · printed page 58 · b20

````text
LLM
````

### PDF page 83 · printed page 58 · b21

````text
Inference
techniques
````

### PDF page 83 · printed page 58 · b22

````text
Reinforcement
````

### PDF page 83 · printed page 58 · b23

````text
Benchmark-based
````

### PDF page 83 · printed page 58 · b24

````text
learning
````

### PDF page 83 · printed page 58 · b25

````text
evaluation
````

### PDF page 83 · printed page 58 · b26

````text
Loading pretrained
````

### PDF page 83 · printed page 58 · b27

````text
weights
````

### PDF page 83 · printed page 58 · b28

````text
Advanced text
generation and voting
````

### PDF page 83 · printed page 58 · b29

````text
Judgment-based
````

### PDF page 83 · printed page 58 · b30

````text
Distillation
````

### PDF page 83 · printed page 58 · b31

````text
evaluation
````

### PDF page 83 · printed page 58 · b32

````text
Self-refinement
````

### PDF page 83 · printed page 58 · b33

````text
Text generation
````

### PDF page 83 · printed page 58 · b34

````text
Leaderboards
LLM judges
````

### PDF page 83 · printed page 58 · b35

````text
★Verifiers
Multiple
````

### PDF page 83 · printed page 58 · b36

````text
choice
````

### PDF page 83 · printed page 58 · b37

````text
This chapter covers a
benchmark-based evaluation
method: verifiers.
````

### PDF page 83 · printed page 58 · b38

````text
Figure 3.1  A model of the topics covered in this book. This chapter covers evaluation methods (stage 2), with a 
special focus on implementing verifiers, which we’ll reuse as the basis for verifiable rewards in chapter 6.
````

### PDF page 83 · printed page 58 · b39

````text
3.1	
Building a math verifier
````

### PDF page 83 · printed page 58 · b40

````text
There are four common ways to evaluate trained LLMs in practice: multiple choice, verifi­
ers, leaderboards, and LLM judges. These methods are widely used across research papers, 
technical reports, marketing materials, and model cards (documents that summarize 
how a model was trained, evaluated, and intended to be used), and results often draw 
from more than one category.
````

### PDF page 83 · printed page 58 · b41

````text
As figure 3.1 illustrates, these evaluation approaches can be grouped into two 
broader types: benchmark-based evaluation and judgment-based evaluation. The former is 
````

### PDF page 83 · printed page 58 · visual evidence

Page inventory records 0 embedded image placements and 56 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=83|View original page]]

### PDF page 84 · printed page 59 · b01

````text
	
59
Building a math verifier
````

### PDF page 84 · printed page 59 · b02

````text
usually more quantitative, whereas the latter relies more on qualitative judgments. All 
four evaluation methods are useful in different contexts, but verifiers are especially rel­
evant for reasoning models.
````

### PDF page 84 · printed page 59 · b03

````text
Math problems provide a natural example: depending on the problem’s complexity, 
they benefit from step-by-step reasoning, yet evaluation is straightforward because the 
final answer can be checked against the correct answer. In this setting, the verifier pro­
vides a simple and reliable way to measure whether a model’s reasoning steps lead to 
the correct outcome.
````

### PDF page 84 · printed page 59 · b04

````text
In this chapter, we’ll focus on verifiers as a benchmark-based approach for measur­
ing answer correctness in math problems. Verifiers compare the extracted answer with 
the reference solution, as shown in figure 3.2, often by relying on external tools such as 
code interpreters or calculator programs.
````

### PDF page 84 · printed page 59 · b05

````text
NOTE  Appendix F covers other evaluation methods, such as multiple-choice 
benchmarks, preference-based leaderboards, and LLM-as-a-judge approaches.
````

### PDF page 84 · printed page 59 · b06

````text
Question-answer pair from
a benchmark dataset
````

### PDF page 84 · printed page 59 · b07

````text
Output
````

### PDF page 84 · printed page 59 · b08

````text
Input
````

### PDF page 84 · printed page 59 · b09

````text
LLM
````

### PDF page 84 · printed page 59 · b10

````text
Reference answer
````

### PDF page 84 · printed page 59 · b11

````text
Verify answer
````

### PDF page 84 · printed page 59 · b12

````text
The extracted answer
The correct answer provided in the dataset
````

### PDF page 84 · printed page 59 · b13

````text
Figure 3.2  Evaluating an LLM with a verification-based method in free-form question answering. The 
model generates a free-form answer (which may include multiple steps) and a final boxed answer, which 
is extracted and compared with the correct answer from the dataset.
````

### PDF page 84 · printed page 59 · b14

````text
While our immediate focus is evaluation, verifiers will reappear later in this book. They 
serve not only as a way to measure performance but also as the feedback signal used 
in reinforcement learning methods to train reasoning models, which we’ll explore in 
chapter 6.
````

### PDF page 84 · printed page 59 · visual evidence

Page inventory records 5 embedded image placements and 28 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=84|View original page]]

### PDF page 85 · printed page 60 · b01

````text
60
Chapter 3  Evaluating reasoning models
````

### PDF page 85 · printed page 60 · b02

````text
The downside is that verifier methods can be applied only to domains that can be eas­
ily (and, ideally, deterministically) verified, such as math and code. Also, this approach 
can introduce additional complexity and dependencies, and it may shift part of the 
evaluation burden from the model itself to the external tool.
````

### PDF page 85 · printed page 60 · b03

````text
Because math problem solving can be generated in unlimited variations pro­
grammatically and because it benefits from step-by-step reasoning, this task has 
become a cornerstone of evaluating and developing reasoning models. In this 
chapter, we’ll build a math verifier step by step, following the eight steps shown in 
figure 3.3.
````

### PDF page 85 · printed page 60 · b04

````text
Output
````

### PDF page 85 · printed page 60 · b05

````text
Load pretrained LLM
````

### PDF page 85 · printed page 60 · b06

````text
1
````

### PDF page 85 · printed page 60 · b07

````text
2
````

### PDF page 85 · printed page 60 · b08

````text
Ask LLM to generate answer
````

### PDF page 85 · printed page 60 · b09

````text
3
````

### PDF page 85 · printed page 60 · b10

````text
Extract final answer box
````

### PDF page 85 · printed page 60 · b11

````text
Answer generated by
the LLM
````

### PDF page 85 · printed page 60 · b12

````text
4
````

### PDF page 85 · printed page 60 · b13

````text
Normalize extracted answer
````

### PDF page 85 · printed page 60 · b14

````text
(14)/(3)
14/3
````

### PDF page 85 · printed page 60 · b15

````text
Ground truth
````

### PDF page 85 · printed page 60 · b16

````text
5
````

### PDF page 85 · printed page 60 · b17

````text
Verify equivalence
````

### PDF page 85 · printed page 60 · b18

````text
Are equal?
````

### PDF page 85 · printed page 60 · b19

````text
6
````

### PDF page 85 · printed page 60 · b20

````text
Grade answers
````

### PDF page 85 · printed page 60 · b21

````text
True
````

### PDF page 85 · printed page 60 · b22

````text
“Ground truth” is the
correct answer provided
in the dataset.
````

### PDF page 85 · printed page 60 · b23

````text
7
````

### PDF page 85 · printed page 60 · b24

````text
Load MATH-500 dataset
````

### PDF page 85 · printed page 60 · b25

````text
Apply steps 2-6 to multiple
examples from a larger
dataset (MATH-500).
````

### PDF page 85 · printed page 60 · b26

````text
8
````

### PDF page 85 · printed page 60 · b27

````text
Evaluate the model
````

### PDF page 85 · printed page 60 · b28

````text
Figure 3.3  A step-by-step workflow for building and applying a math verifier. Starting with a pretrained LLM, 
we’ll generate answers, extract and normalize them, and then compare them with the ground-truth solutions. The 
verified answers are then graded, and the process is repeated across a dataset (MATH-500) to evaluate overall 
model performance.
````

### PDF page 85 · printed page 60 · visual evidence

Page inventory records 2 embedded image placements and 46 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=85|View original page]]

### PDF page 86 · printed page 61 · b01

````text
	
61
Loading a pretrained model to generate text
````

### PDF page 86 · printed page 61 · b02

````text
The next section will go through steps 1 and 2 in figure 3.3: loading a pretrained LLM 
and setting it up to generate answers.
````

### PDF page 86 · printed page 61 · b03

````text
3.2	
Loading a pretrained model to generate text
````

### PDF page 86 · printed page 61 · b04

````text
In this section, we begin implementing the verifier by loading the pretrained LLM 
introduced in the previous chapter and configuring it to generate answers. This will 
lay the foundation for the later steps in figure 3.3, where we’ll extract, normalize, and 
verify those answers. It will also set up a reusable model-loading path for later chapters, 
where we’ll compare different reasoning methods and need a consistent way to mea­
sure whether they actually improve the model.
````

### PDF page 86 · printed page 61 · b05

````text
We will use the same pretrained base model that we used in chapter 2. For conve­
nience and reuse in future chapters, we’ll wrap the model-loading logic in a load_
````

### PDF page 86 · printed page 61 · b06

````text
model_and_tokenizer function call, as shown in the following listing.
````

### PDF page 86 · printed page 61 · b07

````text
Listing 3.1  Loading a pretrained model
````

### PDF page 86 · printed page 61 · b08

````text
from pathlib import Path
import torch
 
from reasoning_from_scratch.ch02 import (
    get_device
)
from reasoning_from_scratch.qwen3 import (
    download_qwen3_small,
    Qwen3Tokenizer,
    Qwen3Model,
    QWEN_CONFIG_06_B
)
 
 
def load_model_and_tokenizer(
    which_model, device, use_compile, local_dir="qwen3"
):
    if which_model == "base":
 
        download_qwen3_small(
            kind="base", tokenizer_only=False, out_dir=local_dir
        )
 
        tokenizer_path = Path(local_dir) / "tokenizer-base.json"
        model_path = Path(local_dir) / "qwen3-0.6B-base.pth"
        tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
 
    elif which_model == "reasoning":
 
        download_qwen3_small(
            kind="reasoning", tokenizer_only=False, out_dir=local_dir
        )
 
        tokenizer_path = Path(local_dir) / "tokenizer-reasoning.json"
        model_path = Path(local_dir) / "qwen3-0.6B-reasoning.pth"
````

### PDF page 86 · printed page 61 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=86|View original page]]

### PDF page 87 · printed page 62 · b01

````text
62
Chapter 3  Evaluating reasoning models
````

### PDF page 87 · printed page 62 · b02

````text
Optionally set to true to 
enable model compilation.
````

### PDF page 87 · printed page 62 · b03

````text
Uses the base model, similar 
to chapter 2, by default
````

### PDF page 87 · printed page 62 · b04

````text
Uncomment this line if you have 
compatibility issues with your device.
````

### PDF page 87 · printed page 62 · b05

````text
        tokenizer = Qwen3Tokenizer(
            tokenizer_file_path=tokenizer_path,
            apply_chat_template=True,
            add_generation_prompt=True,
            add_thinking=True,
        )
 
    else:
        raise ValueError(f"Invalid choice: which_model={which_model}")
 
    model = Qwen3Model(QWEN_CONFIG_06_B)
    model.load_state_dict(torch.load(model_path))
 
    model.to(device)
 
    if use_compile:  
        torch._dynamo.config.allow_unspec_int_on_nn_module = True
        model = torch.compile(model)
 
    return model, tokenizer
 
 
WHICH_MODEL = "base"   
device = get_device()
# device = torch.device("cpu")  
 
model, tokenizer = load_model_and_tokenizer(
    which_model=WHICH_MODEL,
    device=device,
    use_compile=False
)
````

### PDF page 87 · printed page 62 · b06

````text
By default, listing 3.1 loads the base model, just as in chapter 2. 
````

### PDF page 87 · printed page 62 · b07

````text
An optional variant is the official Qwen3 reasoning model, which the Qwen3 team 
trained on top of the base model using reasoning-specific methods. This is not the cus­
tom reasoning model that we’ll build later in the book. Instead, we’ll use it here as a 
reference point. You can load it by setting WHICH_MODEL = "reasoning" in listing 3.1, so 
that you can later compare its evaluation results with those of the base model.
````

### PDF page 87 · printed page 62 · b08

````text
Now that we have loaded the model, we can use the text generation function from 
chapter 2 to generate text, as shown in the following listing.
````

### PDF page 87 · printed page 62 · b09

````text
Listing 3.2  Generating model outputs
````

### PDF page 87 · printed page 62 · b10

````text
Define the math problem 
as a string prompt.
````

### PDF page 87 · printed page 62 · b11

````text
from reasoning_from_scratch.ch02 import (
    generate_text_basic_stream_cache
)
 
prompt = (  
    r"If $a+b=3$ and $ab=\tfrac{13}{6}$, "
    r"what is the value of $a^2+b^2$?"
)
 
````

### PDF page 87 · printed page 62 · visual evidence

Page inventory records 0 embedded image placements and 9 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=87|View original page]]

### PDF page 88 · printed page 63 · b01

````text
	
63
Loading a pretrained model to generate text
````

### PDF page 88 · printed page 63 · b02

````text
Convert the prompt into token 
IDs that the model can process.
````

### PDF page 88 · printed page 63 · b03

````text
Adds batch dimension
````

### PDF page 88 · printed page 63 · b04

````text
Generate output tokens from 
the model, one at a time.
````

### PDF page 88 · printed page 63 · b05

````text
Removes batch dimension
````

### PDF page 88 · printed page 63 · b06

````text
Prints token as it is generated
````

### PDF page 88 · printed page 63 · b07

````text
Decode the full generated 
sequence into text.
````

### PDF page 88 · printed page 63 · b08

````text
input_token_ids_tensor = torch.tensor(  
    tokenizer.encode(prompt),
    device=device
).unsqueeze(0)  
 
all_token_ids = []
 
for token in generate_text_basic_stream_cache(  
    model=model,
    token_ids=input_token_ids_tensor,
    max_new_tokens=2048,
    eos_token_id=tokenizer.eos_token_id
):
    token_id = token.squeeze(0)  
    decoded_id = tokenizer.decode(token_id.tolist())
    print(  
        decoded_id,   
        end="",
        flush=True
    )
    all_token_ids.append(token_id)
 
all_tokens = tokenizer.decode(all_token_ids)  
````

### PDF page 88 · printed page 63 · b09

````text
In this listing, we start by encoding a simple math problem into token IDs that the 
model can process. The model then generates tokens one by one in a streaming fash­
ion. We print them immediately as they appear so we can read the output while it’s 
being generated. At the same time, we collect the generated tokens into a list so that 
we can later decode them into the final answer string. This pattern of both streaming 
and collecting tokens is handy because it lets us monitor the generation live while still 
storing the full answer text (in all_tokens) so we can process it later.
````

### PDF page 88 · printed page 63 · b10

````text
The response generated by the code in listing 3.2 is as follows:
````

### PDF page 88 · printed page 63 · b11

````text
Shortened for brevity
````

### PDF page 88 · printed page 63 · b12

````text
To find the value of \( a^2 + b^2 \) given that \( a + b = 3 \) 
and \( ab = \frac{13}{6} \), we can use the following algebraic identity:
 
\[
a^2 + b^2 = (a + b)^2 - 2ab
\]
 
**Step 1:** Substitute the given values into the equation.
 
\[
a^2 + b^2 = (3)^2 - 2 \left( \frac{13}{6} \right)
\]
 
[...]  
 
**Final Answer:**
 
\[
\boxed{\dfrac{14}{3}}
\]
````

### PDF page 88 · printed page 63 · visual evidence

Page inventory records 0 embedded image placements and 14 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=88|View original page]]

### PDF page 89 · printed page 64 · b01

````text
64
Chapter 3  Evaluating reasoning models
````

### PDF page 89 · printed page 64 · b02

````text
As you can see from this response, even though we’re using a base model, it provides a 
reasoning-­model-like explanation. This is likely because the Qwen3 team included chain-
of-thought data during pretraining, as stated in their technical report. But even though 
the model shows some reasoning-model-like behavior, adding additional reasoning 
methods can further improve these capabilities. (Note that the generated response may 
differ depending on whether you executed the code on a CPU, CUDA, or MPS device.)
````

### PDF page 89 · printed page 64 · b03

````text
If you’re unfamiliar with the LaTeX syntax commonly used for mathematics, the pre­
ceding response may be hard to decipher. In that case, you can use IPython’s Latex class 
to render it:
````

### PDF page 89 · printed page 64 · b04

````text
from IPython.display import Latex, display
display(Latex(all_tokens))
````

### PDF page 89 · printed page 64 · b05

````text
The result of running the preceding code in a code notebook is shown in figure 3.4.
````

### PDF page 89 · printed page 64 · b06

````text
“**” symbols, used for bold font in Markdown syntax, are
not part of the LaTeX syntax and are thus not rendered.
````

### PDF page 89 · printed page 64 · b07

````text
**Step 1:** Substitute the given values into the equation.
````

### PDF page 89 · printed page 64 · b08

````text
2
2 = (3) 2 −2( 13
6 )
````

### PDF page 89 · printed page 64 · b09

````text
**Step2:**Calculate (3)2.
````

### PDF page 89 · printed page 64 · b10

````text
(3)2 = 9
````

### PDF page 89 · printed page 64 · b11

````text
**Step3:**Calculate 2 ×
13
6 .
````

### PDF page 89 · printed page 64 · b12

````text
LaTeX code is
properly rendered.
````

### PDF page 89 · printed page 64 · b13

````text
2 × 13
6 = 26
6 = 13
3
````

### PDF page 89 · printed page 64 · b14

````text
**Step 4:** Subtract the second result from the ﬁrst.
````

### PDF page 89 · printed page 64 · b15

````text
2
2 = 9 −13
3
````

### PDF page 89 · printed page 64 · b16

````text
**Step 5:** Convert 9 to a fraction with a denominator of 3 to perform the subtraction.
````

### PDF page 89 · printed page 64 · b17

````text
9 = 27
3
````

### PDF page 89 · printed page 64 · b18

````text
2
2 = 27
3 −13
3 = 14
3
````

### PDF page 89 · printed page 64 · b19

````text
**FinalAnswer:**
````

### PDF page 89 · printed page 64 · b20

````text
14
3
The final answer is given
in an answer box.
````

### PDF page 89 · printed page 64 · b21

````text
Figure 3.4  Rendered response with step-by-step calculations and the final boxed answer
````

### PDF page 89 · printed page 64 · b22

````text
The final answer shown in figure 3.4 is indeed the correct answer to this problem.
````

### PDF page 89 · printed page 64 · visual evidence

Page inventory records 6 embedded image placements and 25 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=89|View original page]]

### PDF page 90 · printed page 65 · b01

````text
	
65
Implementing a wrapper for easier text generation
````

### PDF page 90 · printed page 65 · b02

````text
3.3	
Implementing a wrapper for easier text generation
````

### PDF page 90 · printed page 65 · b03

````text
We have loaded the pretrained LLM and set up the text generation functionality (as 
illustrated in figure 3.5). Now, for convenience in later sections, we’ll create a wrapper 
(see listing 3.3) for the text generation function so that we only have to pass in the 
model, tokenizer, and prompt, along with some additional settings, instead of repeat­
ing the tokenization and input preparation steps each time.
````

### PDF page 90 · printed page 65 · b04

````text
1
````

### PDF page 90 · printed page 65 · b05

````text
Load pretrained LLM
````

### PDF page 90 · printed page 65 · b06

````text
Input
````

### PDF page 90 · printed page 65 · b07

````text
2
````

### PDF page 90 · printed page 65 · b08

````text
Ask LLM to generate answer
````

### PDF page 90 · printed page 65 · b09

````text
If \(a+b=3\) and \(ab=\tfrac{13}
{6}\), what is the value of
\(a^2+b^2\)?
````

### PDF page 90 · printed page 65 · b10

````text
LLM
````

### PDF page 90 · printed page 65 · b11

````text
The rendered question
````

### PDF page 90 · printed page 65 · b12

````text
3
````

### PDF page 90 · printed page 65 · b13

````text
Extract final answer box
````

### PDF page 90 · printed page 65 · b14

````text
4
````

### PDF page 90 · printed page 65 · b15

````text
Normalize extracted answer
````

### PDF page 90 · printed page 65 · b16

````text
We use the identity
use the identity
\(a^2+b^2=(a+b)^2-2ab\).
a^2+b^2 (a+b)^2 2
a^2+b^2=(a+b)^2-2ab\
…
Final Answer:
nal Answer:
\[
\boxed{\dfrac{14}{3}}
oxed{\dfrac{14}{3
ox
\]
````

### PDF page 90 · printed page 65 · b17

````text
Output
````

### PDF page 90 · printed page 65 · b18

````text
Verify equivalence
````

### PDF page 90 · printed page 65 · b19

````text
5
````

### PDF page 90 · printed page 65 · b20

````text
6
````

### PDF page 90 · printed page 65 · b21

````text
Grade answers
````

### PDF page 90 · printed page 65 · b22

````text
The LLM’s answer in raw
text (using LaTeX syntax)
````

### PDF page 90 · printed page 65 · b23

````text
Load MATH-500 dataset
The rendered answer
````

### PDF page 90 · printed page 65 · b24

````text
7
````

### PDF page 90 · printed page 65 · b25

````text
Evaluate the model
````

### PDF page 90 · printed page 65 · b26

````text
8
````

### PDF page 90 · printed page 65 · b27

````text
Figure 3.5  In this section, we’ll wrap steps 1 and 2 of the verifier workflow into a reusable text-generation helper. 
Instead of repeating tokenization and input preparation each time, the wrapper handles prompting and streamed 
generation and returns the model’s raw LaTeX output.
````

### PDF page 90 · printed page 65 · b28

````text
Listing 3.3  A wrapper for streamed text generation
````

### PDF page 90 · printed page 65 · b29

````text
Encode prompt text into token 
IDs and place on device.
````

### PDF page 90 · printed page 65 · b30

````text
def generate_text_stream_concat(
    model, tokenizer, prompt, device, max_new_tokens,
    verbose=False,
):
    input_ids = torch.tensor(                    
        tokenizer.encode(prompt), device=device  
        ).unsqueeze(0)                           
 
````

### PDF page 90 · printed page 65 · visual evidence

Page inventory records 4 embedded image placements and 62 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=90|View original page]]

### PDF page 91 · printed page 66 · b01

````text
66
Chapter 3  Evaluating reasoning models
````

### PDF page 91 · printed page 66 · b02

````text
Stream tokens one by one 
using cached generation.
````

### PDF page 91 · printed page 66 · b03

````text
Optionally print tokens 
as they are generated.
````

### PDF page 91 · printed page 66 · b04

````text
Decode all generated IDs 
into final text string.
````

### PDF page 91 · printed page 66 · b05

````text
    generated_ids = []
    for token in generate_text_basic_stream_cache(  
        model=model,                                
        token_ids=input_ids,                        
        max_new_tokens=max_new_tokens,              
        eos_token_id=tokenizer.eos_token_id,        
    ):                                              
        next_token_id = token.squeeze(0)
        generated_ids.append(next_token_id.item())
 
        
        if verbose: 
            print(
                tokenizer.decode(next_token_id.tolist()),
                end="",
                flush=True
            )
    
    return tokenizer.decode(generated_ids)  
````

### PDF page 91 · printed page 66 · b06

````text
This wrapper function handles the full cycle of text generation: it tokenizes the input 
prompt, streams new tokens from the model, and then decodes the results into a final 
string. 
````

### PDF page 91 · printed page 66 · b07

````text
As mentioned before, the optional verbose flag allows us to see tokens as they are 
generated in real time. The function can be used as follows:
````

### PDF page 91 · printed page 66 · b08

````text
Using False will suppress the 
live token-by-token printing.
````

### PDF page 91 · printed page 66 · b09

````text
generated_text = generate_text_stream_concat(
    model, tokenizer, prompt, device,
    max_new_tokens=2048,
    verbose=True  
)
````

### PDF page 91 · printed page 66 · b10

````text
This prints the exact same response you saw in section 3.2:
````

### PDF page 91 · printed page 66 · b11

````text
Shortened for brevity
````

### PDF page 91 · printed page 66 · b12

````text
[...]  
 
**Final Answer:**
 
\[
\boxed{\dfrac{14}{3}}
\]
````

### PDF page 91 · printed page 66 · b13

````text
3.4	
Extracting the final answer box
````

### PDF page 91 · printed page 66 · b14

````text
Now that we have the model loaded and ready, we can get to the interesting part: eval­
uating the model.
````

### PDF page 91 · printed page 66 · b15

````text
It is worth recalling that this book takes a from-scratch approach, which naturally 
includes some detailed, sometimes tedious, steps. This is intentional. We want to build 
the evaluation pipeline ourselves so we can better understand how it works, rather than 
just calling predefined wrapper functions and building blocks.
````

### PDF page 91 · printed page 66 · visual evidence

Page inventory records 0 embedded image placements and 10 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=91|View original page]]

### PDF page 92 · printed page 67 · b01

````text
	
67
Extracting the final answer box
````

### PDF page 92 · printed page 67 · b02

````text
In the previous section, you saw that the model returned the final answer in an 
answer box (written as r"\boxed{\dfrac{14}{3}}" in raw text). We did not enforce that 
format; the model likely produced it because boxed answers are a common convention 
in math benchmarks and training data. This behavior is not necessarily proof of over­
fitting to the evaluation tasks we’ll run later, but it reflects that pretrained models often 
encounter many problem formats online and learn to reproduce those stylistic conven­
tions. As a general rule, it’s fair to assume that any information available on the internet 
when a model was trained was part of the training data.
````

### PDF page 92 · printed page 67 · b03

````text
Although it was not necessary here, when we later evaluate the model on the MATH-
500 dataset, we will add a specific prompt instructing the model to return answers in this 
boxed form. (MATH-500 is a curated collection of 500 problems widely used as a bench­
mark dataset for reasoning models.) This step is straightforward, and it will reappear 
whenever we need to turn a model response into something that can be scored automati­
cally at scale. This common convention makes evaluation more consistent across models 
and simplifies data extraction.
````

### PDF page 92 · printed page 67 · b04

````text
We will now write code that performs this extraction of the boxed answer content. 
This section implements step 3 in figure 3.6. (The next section will implement the nor­
malization method for step 4.)
````

### PDF page 92 · printed page 67 · b05

````text
1
````

### PDF page 92 · printed page 67 · b06

````text
Load pretrained LLM
````

### PDF page 92 · printed page 67 · b07

````text
…
````

### PDF page 92 · printed page 67 · b08

````text
2
````

### PDF page 92 · printed page 67 · b09

````text
Ask LLM to generate answer
````

### PDF page 92 · printed page 67 · b10

````text
We use the identity
We use the ident
\(a^2+b^2=(a+b)^2-2ab\).
\(
(
)
\(a^2+b^2=(a+b)^2-2
…
Final Answer:
Final Answe
\[
\[
\[
````

### PDF page 92 · printed page 67 · b11

````text
{\
{
d{\dfrac{14
````

### PDF page 92 · printed page 67 · b12

````text
4}{3}}
}
\boxed
\]
\]
\]
````

### PDF page 92 · printed page 67 · b13

````text
Output
````

### PDF page 92 · printed page 67 · b14

````text
3
````

### PDF page 92 · printed page 67 · b15

````text
Extract final answer box
````

### PDF page 92 · printed page 67 · b16

````text
\dfrac{14}{3}
````

### PDF page 92 · printed page 67 · b17

````text
4
````

### PDF page 92 · printed page 67 · b18

````text
Normalize extracted answer
````

### PDF page 92 · printed page 67 · b19

````text
Extracts final boxed result
from LLM response
````

### PDF page 92 · printed page 67 · b20

````text
Verify equivalence
````

### PDF page 92 · printed page 67 · b21

````text
5
````

### PDF page 92 · printed page 67 · b22

````text
6
````

### PDF page 92 · printed page 67 · b23

````text
Grade answers
````

### PDF page 92 · printed page 67 · b24

````text
Load MATH-500 dataset
````

### PDF page 92 · printed page 67 · b25

````text
7
````

### PDF page 92 · printed page 67 · b26

````text
Evaluate the model
````

### PDF page 92 · printed page 67 · b27

````text
8
````

### PDF page 92 · printed page 67 · b28

````text
Figure 3.6  An illustration of how the boxed result is extracted from the LLM output
````

### PDF page 92 · printed page 67 · visual evidence

Page inventory records 2 embedded image placements and 73 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=92|View original page]]

### PDF page 93 · printed page 68 · b01

````text
68
Chapter 3  Evaluating reasoning models
````

### PDF page 93 · printed page 68 · b02

````text
Because your model may produce slightly different responses than mine, depending 
on your hardware, the following code uses a hardcoded placeholder answer rather 
than generating a response with the model (but we’ll pretend that this answer was 
generated by the model). In later sections, we’ll revisit the model and have it generate 
answers for the tasks in the MATH-500 dataset:
````

### PDF page 93 · printed page 68 · b03

````text
The answer box we 
want to extract
````

### PDF page 93 · printed page 68 · b04

````text
model_answer = (
r"""... some explanation...
**Final Answer:**
 
\[                     
\boxed{\dfrac{14}{3}}  
\]                     
""")
````

### PDF page 93 · printed page 68 · b05

````text
NOTE  We are using a raw string (r"""...""" instead of a regular string 
"""..."""). Raw strings make it easier to handle backslash (\) characters, 
which would otherwise be treated as escape sequences and require each back­
slash to be doubled.
````

### PDF page 93 · printed page 68 · b06

````text
Next, let’s define a function to extract the answer box from model_answer.
````

### PDF page 93 · printed page 68 · b07

````text
Listing 3.4  Extracting answer boxes
````

### PDF page 93 · printed page 68 · b08

````text
Find the last occurrence 
of “\boxed”.
````

### PDF page 93 · printed page 68 · b09

````text
Get the position after “\boxed”.
````

### PDF page 93 · printed page 68 · b10

````text
Skip any whitespace after “\boxed”.
````

### PDF page 93 · printed page 68 · b11

````text
Expect an 
opening 
brace “{“.
````

### PDF page 93 · printed page 68 · b12

````text
Parse the braces 
with nesting.
````

### PDF page 93 · printed page 68 · b13

````text
Account for unbalanced braces.
````

### PDF page 93 · printed page 68 · b14

````text
Extract content inside 
the outermost braces.
````

### PDF page 93 · printed page 68 · b15

````text
def get_last_boxed(text):
    boxed_start_idx = text.rfind(r"\boxed")  
    if boxed_start_idx == -1:
        return None
 
    current_idx = boxed_start_idx + len(r"\boxed")  
    
    while current_idx < len(text) and text[current_idx].isspace():
        current_idx += 1
 
    
    if current_idx >= len(text) or text[current_idx] != "{":
        return None
 
    current_idx += 1
    brace_depth = 1
    content_start_idx = current_idx
    
    while current_idx < len(text) and brace_depth > 0:
        char = text[current_idx]
        if char == "{":
            brace_depth += 1
        elif char == "}":
            brace_depth -= 1
        current_idx += 1
    
    if brace_depth != 0:  
        return None
    
    return text[content_start_idx:current_idx-1]  
````

### PDF page 93 · printed page 68 · visual evidence

Page inventory records 0 embedded image placements and 16 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=93|View original page]]

### PDF page 94 · printed page 69 · b01

````text
	
69
Extracting the final answer box
````

### PDF page 94 · printed page 69 · b02

````text
The get_last_boxed helper utility function in listing 3.4 extracts the content of the last 
````

### PDF page 94 · printed page 69 · b03

````text
\boxed{...} expression from a model’s output. More specifically, it scans for the final 
````

### PDF page 94 · printed page 69 · b04

````text
\boxed, skips over whitespace, checks for braces, and handles any nesting so that it cap­
tures the intended answer string.
````

### PDF page 94 · printed page 69 · b05

````text
While it may look a bit tedious, having this parser in place will pay off when we run 
evaluations on datasets like MATH-500, where extracting the correct final answer is the 
first step toward measuring a model’s reasoning ability. 
````

### PDF page 94 · printed page 69 · b06

````text
Now, let’s test this function on the model answer:
````

### PDF page 94 · printed page 69 · b07

````text
extracted_answer = get_last_boxed(model_answer)
print(extracted_answer)
````

### PDF page 94 · printed page 69 · b08

````text
The output of this function call is "\dfrac{14}{3}", which is the boxed answer we 
wanted to extract.
````

### PDF page 94 · printed page 69 · b09

````text
Rendering math formulas
````

### PDF page 94 · printed page 69 · b10

````text
We can render math formulas via the Latex class introduced earlier. Alternatively, for 
standalone math formulas without accompanying answer text, we can use the sim­
pler Math class:
````

### PDF page 94 · printed page 69 · b11

````text
from IPython.display import Math
display(Math(r"\dfrac{14}{3}"))
````

### PDF page 94 · printed page 69 · b12

````text
This renders the fraction as
````

### PDF page 94 · printed page 69 · b13

````text
The preceding get_last_boxed function correctly extracted the text, but we can 
make answer extraction a bit more robust with the extract_final_candidate function 
(shown in the following listing), which accounts for cases where a final answer box is 
missing or incomplete.
````

### PDF page 94 · printed page 69 · b14

````text
Listing 3.5  Extracting the final answer candidate
````

### PDF page 94 · printed page 69 · b15

````text
Regular expression for extracting 
numeric values from the text 
````

### PDF page 94 · printed page 69 · b16

````text
Default return value if nothing matches
````

### PDF page 94 · printed page 69 · b17

````text
import re
 
RE_NUMBER = re.compile(  
    r"-?(?:\d+/\d+|\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)"
)
 
def extract_final_candidate(text, fallback="number_then_full"):
    
    result = ""  
 
    if text:  
        boxed = get_last_boxed(text.strip())
````

### PDF page 94 · printed page 69 · b18

````text
Prefer the last boxed 
expression if present.
````

### PDF page 94 · printed page 69 · visual evidence

Page inventory records 0 embedded image placements and 15 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=94|View original page]]

### PDF page 95 · printed page 70 · b01

````text
70
Chapter 3  Evaluating reasoning models
````

### PDF page 95 · printed page 70 · b02

````text
If there is 
no boxed 
expression, try 
the fallback.
````

### PDF page 95 · printed page 70 · b03

````text
Use the last number.
````

### PDF page 95 · printed page 70 · b04

````text
Else return the full text if no number is found.
````

### PDF page 95 · printed page 70 · b05

````text
        if boxed:
            result = boxed.strip().strip("$ ")
 
        elif fallback in ("number_then_full", "number_only"):
            m = RE_NUMBER.findall(text)
            if m:
                result = m[-1]  
            elif fallback == "number_then_full":
                
                result = text  
    return result
````

### PDF page 95 · printed page 70 · b06

````text
This extract_final_candidate function provides fallback settings in case no boxed 
answer is found, as follows:
````

### PDF page 95 · printed page 70 · b07

````text
¡ "number_then_full" (the default): Pick the last simple number; otherwise, pick 
````

### PDF page 95 · printed page 70 · b08

````text
the whole text.
````

### PDF page 95 · printed page 70 · b09

````text
¡ "number_only": Pick the last simple number; otherwise, return an empty string "".
````

### PDF page 95 · printed page 70 · b10

````text
¡ "none": Extract only the boxed content; otherwise, return an empty string "".
````

### PDF page 95 · printed page 70 · b11

````text
For the fallback setting, the code in listing 3.5 uses regular expressions (regex for short) 
via Python’s re library. Regexes are a way to search for patterns in text. In our case, 
the regex pattern is designed to recognize numbers, including fractions, decimals, and 
scientific notation. While the regex syntax looks intimidating, you don’t need to worry 
about how it works here. What matters is that this gives us a reliable tool for extracting 
the last numeric candidate from the model’s output when no boxed answer is available.
````

### PDF page 95 · printed page 70 · b12

````text
Let’s try it on our model answer:
````

### PDF page 95 · printed page 70 · b13

````text
print(extract_final_candidate(model_answer))
````

### PDF page 95 · printed page 70 · b14

````text
This correctly returns "\dfrac{14}{3}". 
````

### PDF page 95 · printed page 70 · b15

````text
Now let’s try some additional examples. First, here’s another boxed candidate:
````

### PDF page 95 · printed page 70 · b16

````text
print(extract_final_candidate(r"\boxed{ 14/3. }"))
````

### PDF page 95 · printed page 70 · b17

````text
This correctly returns "14/3.", stripping the extra whitespace but not the punctuation. 
The punctuation character will be handled correctly by the equality check we imple­
ment later.
````

### PDF page 95 · printed page 70 · b18

````text
Next, let’s try a candidate without a box, which should trigger the fallback setting:
````

### PDF page 95 · printed page 70 · b19

````text
print(extract_final_candidate("abc < > 14/3 abc"))
````

### PDF page 95 · printed page 70 · b20

````text
Thanks to the default fallback setting, it will find the last number in the answer and 
correctly return "14/3".
````

### PDF page 95 · printed page 70 · b21

````text
In this section, we defined utility functions to extract the LLM’s answer from its 
response text. This brings us one step closer to our overall goal of verifying whether that 
answer is correct. In the next section, we’ll normalize the response into a more general, 
canonical form before implementing the checking functionality.
````

### PDF page 95 · printed page 70 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=95|View original page]]

### PDF page 96 · printed page 71 · b01

````text
	
71
Normalizing the extracted answer
````

### PDF page 96 · printed page 71 · b02

````text
Why not use an LLM to extract the answer?
We could use an LLM to extract the boxed answer itself, but that would introduce 
unnecessary complexity and potential errors. Extraction is a simple, mechanical task, 
assuming that the LLM outputs the answer in a specific format: we just need to locate 
the last boxed expression or, if that is missing, fall back to a number or the raw text.
````

### PDF page 96 · printed page 71 · b03

````text
Regular expressions may look complicated at first, but we now have a small, reusable 
utility function that is cheap to execute and handles the extraction deterministically 
and reproducibly, without depending on the variability of another model’s output.
````

### PDF page 96 · printed page 71 · b04

````text
3.5	
Normalizing the extracted answer
````

### PDF page 96 · printed page 71 · b05

````text
Previously, we extracted the boxed answer "\dfrac{14}{3}" from the model’s response. 
Models may print the same value in many ways, such as "\frac{14}{3}", "14/3", 
````

### PDF page 96 · printed page 71 · b06

````text
"$14/3$", or "(14)/(3)". To implement and use a robust checking system to determine 
whether the answer is correct, we first need a consistent method of comparing results. 
In this section, we’ll implement a normalization (or canonicalization) pass (step 4 in 
figure 3.7) that strips formatting and standardizes the answer.
````

### PDF page 96 · printed page 71 · b07

````text
1
````

### PDF page 96 · printed page 71 · b08

````text
Load pretrained LLM
````

### PDF page 96 · printed page 71 · b09

````text
2
````

### PDF page 96 · printed page 71 · b10

````text
Ask LLM to generate answer
````

### PDF page 96 · printed page 71 · b11

````text
We use the identity
\(a^2+b^2=(a+b)^2-2ab\).
…
Final Answer:
\[
\boxed{\dfrac{14}{3}}
\]
````

### PDF page 96 · printed page 71 · b12

````text
Output
````

### PDF page 96 · printed page 71 · b13

````text
3
````

### PDF page 96 · printed page 71 · b14

````text
Extract final answer box
````

### PDF page 96 · printed page 71 · b15

````text
\dfrac{14}{3}
\dfrac{14}{3}
````

### PDF page 96 · printed page 71 · b16

````text
4
````

### PDF page 96 · printed page 71 · b17

````text
Normalize extracted answer
````

### PDF page 96 · printed page 71 · b18

````text
(14)/(3)
````

### PDF page 96 · printed page 71 · b19

````text
Verify equivalence
````

### PDF page 96 · printed page 71 · b20

````text
5
````

### PDF page 96 · printed page 71 · b21

````text
Convert the extracted answer 
to a canonical plain form.
````

### PDF page 96 · printed page 71 · b22

````text
6
````

### PDF page 96 · printed page 71 · b23

````text
Grade answers
````

### PDF page 96 · printed page 71 · b24

````text
Load MATH-500 dataset
````

### PDF page 96 · printed page 71 · b25

````text
7
````

### PDF page 96 · printed page 71 · b26

````text
Evaluate the model
````

### PDF page 96 · printed page 71 · b27

````text
8
````

### PDF page 96 · printed page 71 · b28

````text
Figure 3.7  An illustration of how the boxed result from the LLM output is extracted and converted into a canonical 
plain form. This normalized answer will later be verified against the correct answer.
````

### PDF page 96 · printed page 71 · visual evidence

Page inventory records 2 embedded image placements and 49 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=96|View original page]]

### PDF page 97 · printed page 72 · b01

````text
72
Chapter 3  Evaluating reasoning models
````

### PDF page 97 · printed page 72 · b02

````text
The normalization step shown in figure 3.7 is implemented in the following normalize_­
````

### PDF page 97 · printed page 72 · b03

````text
text function.
````

### PDF page 97 · printed page 72 · b04

````text
Listing 3.6  Normalizing extracted answers
````

### PDF page 97 · printed page 72 · b05

````text
LaTeX formatting to be replaced 
(left: original value, right: new value)
````

### PDF page 97 · printed page 72 · b06

````text
Strip chat special tokens like 
<|assistant|>.
````

### PDF page 97 · printed page 72 · b07

````text
Dictionary mapping to 
convert unicode superscripts 
to plaintext superscripts
````

### PDF page 97 · printed page 72 · b08

````text
Strip leading multiple 
choice labels (e.g., 
like “c. 3” → 3).
````

### PDF page 97 · printed page 72 · b09

````text
Remove angle-degree markers.
````

### PDF page 97 · printed page 72 · b10

````text
Unwrap “\text{...}” if the 
whole string is wrapped.
````

### PDF page 97 · printed page 72 · b11

````text
Strip inline/display math 
wrappers:  \( \) \[ \].
````

### PDF page 97 · printed page 72 · b12

````text
LaTeX canonicalization
````

### PDF page 97 · printed page 72 · b13

````text
LATEX_FIXES = [  
    (r"\\left\s*", ""),
    (r"\\right\s*", ""),
    (r"\\,|\\!|\\;|\\:", ""),
    (r"\\cdot", "*"),
    (r"\u00B7|\u00D7", "*"),
    (r"\\\^\\circ", ""),
    (r"\\dfrac", r"\\frac"),
    (r"\\tfrac", r"\\frac"),
    (r"°", ""),
]
 
RE_SPECIAL = re.compile(r"<\|[^>]+?\|>")  
SUPERSCRIPT_MAP = {
    "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4",  
    "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9",    
    "⁺": "+", "⁻": "-", "⁽": "(", "⁾": ")",              
}
 
def normalize_text(text):
    if not text:
        return ""
    text = RE_SPECIAL.sub("", text).strip()
 
    
    match = re.match(r"^[A-Za-z]\s*[.:]\s*(.+)$", text)
    if match:
        text = match.group(1)
 
 
    text = re.sub(r"\^\s*\{\s*\\circ\s*\}", "", text)  
    text = re.sub(r"\^\s*\\circ", "", text)            
    text = text.replace("°", "")                       
 
    match = re.match(r"^\\text\{(?P<x>.+?)\}$", text)  
    if match:
        text = match.group("x")
 
    text = re.sub(r"\\\(|\\\)|\\\[|\\\]", "", text)  
 
    
    for pat, rep in LATEX_FIXES:  
        text = re.sub(pat, rep, text)
 
 
    def convert_superscripts(s, base=None):
        converted = "".join(
            SUPERSCRIPT_MAP[ch] if ch in SUPERSCRIPT_MAP else ch
            for ch in s
````

### PDF page 97 · printed page 72 · visual evidence

Page inventory records 0 embedded image placements and 14 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=97|View original page]]

### PDF page 98 · printed page 73 · b01

````text
	
73
Normalizing the extracted answer
````

### PDF page 98 · printed page 73 · b02

````text
Normalize number 
and root expressions.
````

### PDF page 98 · printed page 73 · b03

````text
Convert LaTeX fractions 
into division form.
````

### PDF page 98 · printed page 73 · b04

````text
Handle exponents 
and mixed numbers.
````

### PDF page 98 · printed page 73 · b05

````text
Remove thousands 
separators in numbers.
````

### PDF page 98 · printed page 73 · b06

````text
        )
        if base is None:
            return converted
        return f"{base}**{converted}"
 
    text = re.sub(
        r"([0-9A-Za-z\)\]\}])([⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+)",
        lambda m: convert_superscripts(m.group(2), base=m.group(1)),
        text,
    )
    text = convert_superscripts(text)
 
    
    text = text.replace("\\%", "%").replace("$", "").replace("%", "")
    text = re.sub(
        r"\\sqrt\s*\{([^}]*)\}",
        lambda match: f"sqrt({match.group(1)})",
        text,
    )
    text = re.sub(
        r"\\sqrt\s+([^\\\s{}]+)",
        lambda match: f"sqrt({match.group(1)})",
        text,
    )
 
    
    text = re.sub(
        r"\\frac\s*\{([^{}]+)\}\s*\{([^{}]+)\}",
        lambda match: f"({match.group(1)})/({match.group(2)})",
        text,
    )
    text = re.sub(
        r"\\frac\s+([^\s{}]+)\s+([^\s{}]+)",
        lambda match: f"({match.group(1)})/({match.group(2)})",
        text,
    )
    
    text = text.replace("^", "**")
    text = re.sub(
        r"(?<=\d)\s+(\d+/\d+)",
        lambda match: "+" + match.group(1),
        text,
    )
    
    text = re.sub(
        r"(?<=\d),(?=\d\d\d(\D|$))",
        "",
        text,
    )
 
    return text.replace("{", "").replace("}", "").strip().lower()
````

### PDF page 98 · printed page 73 · b07

````text
This normalize_text function takes an extracted answer string and rewrites it into a 
standardized format that we can reliably compare against reference solutions. It first 
````

### PDF page 98 · printed page 73 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=98|View original page]]

### PDF page 99 · printed page 74 · b01

````text
74
Chapter 3  Evaluating reasoning models
````

### PDF page 99 · printed page 74 · b02

````text
strips away special tokens and unnecessary LaTeX clutter, such as \left, \right, or 
degree symbols. It then unwraps cases like \text{...}, removes inline math markers, 
and rewrites common structures into a calculator-style form. For example, it turns 
````

### PDF page 99 · printed page 74 · b03

````text
\sqrt{a} into sqrt(a) and \frac{a}{b} into (a)/(b). Finally, it normalizes exponents, 
mixed numbers, and thousands separators and cleans up braces and casing. In short, 
the function transforms differently formatted LaTeX outputs into a clean, standard­
ized string representation.
````

### PDF page 99 · printed page 74 · b04

````text
Let’s try the normalize_text function on our model answer:
````

### PDF page 99 · printed page 74 · b05

````text
print(normalize_text(extract_final_candidate(model_answer)))
````

### PDF page 99 · printed page 74 · b06

````text
Instead of printing the answer with LaTeX formatting (r"\dfrac{14}{3}"), it returns 
the answer in a standardized, LaTeX-free form:
````

### PDF page 99 · printed page 74 · b07

````text
"(14)/(3)"
````

### PDF page 99 · printed page 74 · b08

````text
Next, let’s try a differently formatted answer:
````

### PDF page 99 · printed page 74 · b09

````text
print(normalize_text(r"\text{\[\frac{14}{3}\]}"))
````

### PDF page 99 · printed page 74 · b10

````text
This also returns "(14)/(3)", as intended.
````

### PDF page 99 · printed page 74 · b11

````text
We now have a robust method that extracts answer texts from an LLM’s response. 
In the next section, we’ll implement a function that compares the LLM answer with a 
correct reference answer.
````

### PDF page 99 · printed page 74 · b12

````text
3.6	
Verifying mathematical equivalence
````

### PDF page 99 · printed page 74 · b13

````text
So far, we have implemented steps that ask an LLM to generate an answer, extract the 
relevant portion, and normalize it. The next step, as illustrated in figure 3.8, is to verify 
the extracted answer by comparing it to a correct reference answer, which in technical 
contexts is referred to as the ground truth. We will use such a verifier again in chapter 6 
to create a verifiable reward signal, and in later chapters we’ll use it to check whether 
our training changes improved our model.
````

### PDF page 99 · printed page 74 · b14

````text
Note that to implement the equality check shown in figure 3.8, a direct comparison 
using Python’s == operator is not sufficient, since expressions like "14/3" and "(14)/
````

### PDF page 99 · printed page 74 · b15

````text
(3)" would not match, and equivalent but unnormalized fractions such as "(28)/(6)" 
and "(14)/(3)" would also be treated as unequal.
````

### PDF page 99 · printed page 74 · b16

````text
As part of our equality check, we’ll add an intermediate step: parsing the extracted, 
normalized answer with a symbolic math engine. For this, we’ll use the open source 
SymPy math library (https://sympy.org), which has been developed and tested over two 
decades and has become a staple of scientific computing in Python. The parsing func­
tion is implemented in listing 3.7.
````

### PDF page 99 · printed page 74 · b17

````text
NOTE  If you haven’t installed the dependencies from chapter 2, you can man­
ually install SymPy with uv pip install sympy (or uv add sympy).
````

### PDF page 100 · printed page 75 · b01

````text
	
75
Verifying mathematical equivalence
````

### PDF page 100 · printed page 75 · b02

````text
1
````

### PDF page 100 · printed page 75 · b03

````text
Load pretrained LLM
````

### PDF page 100 · printed page 75 · b04

````text
2
````

### PDF page 100 · printed page 75 · b05

````text
Ask LLM to generate answer
````

### PDF page 100 · printed page 75 · b06

````text
We use the identity
\(a^2+b^2=(a+b)^2-2ab\).
…
Final Answer:
\[
\boxed{\dfrac{14}{3}}
\]
````

### PDF page 100 · printed page 75 · b07

````text
Output
````

### PDF page 100 · printed page 75 · b08

````text
3
````

### PDF page 100 · printed page 75 · b09

````text
Extract final answer box
````

### PDF page 100 · printed page 75 · b10

````text
\dfrac{14}{3}
````

### PDF page 100 · printed page 75 · b11

````text
4
````

### PDF page 100 · printed page 75 · b12

````text
Normalize extracted answer
````

### PDF page 100 · printed page 75 · b13

````text
(14)/(3)
````

### PDF page 100 · printed page 75 · b14

````text
14/3
````

### PDF page 100 · printed page 75 · b15

````text
Verify equivalence
````

### PDF page 100 · printed page 75 · b16

````text
5
````

### PDF page 100 · printed page 75 · b17

````text
Ground truth
````

### PDF page 100 · printed page 75 · b18

````text
Are equal?
````

### PDF page 100 · printed page 75 · b19

````text
6
````

### PDF page 100 · printed page 75 · b20

````text
Grade answers
````

### PDF page 100 · printed page 75 · b21

````text
True
True
````

### PDF page 100 · printed page 75 · b22

````text
Load MATH-500 dataset
````

### PDF page 100 · printed page 75 · b23

````text
7
````

### PDF page 100 · printed page 75 · b24

````text
“Ground truth” is the
correct answer provided
in the dataset.
Compare the LLM-generated 
answer (after extraction and 
normalization) to the true 
(correct) answer.
````

### PDF page 100 · printed page 75 · b25

````text
Evaluate the model
````

### PDF page 100 · printed page 75 · b26

````text
8
````

### PDF page 100 · printed page 75 · b27

````text
Figure 3.8  An illustration of how an LLM-generated answer is checked against the correct reference answer 
(ground truth). The LLM’s final boxed answer is extracted, normalized, and compared to the correct answer 
provided in the dataset. If they match, the response is graded as correct.
````

### PDF page 100 · printed page 75 · b28

````text
Listing 3.7  Using the SymPy parser for a mathematical equality check
````

### PDF page 100 · printed page 75 · b29

````text
To avoid crashing on 
long garbage responses
````

### PDF page 100 · printed page 75 · b30

````text
Standard transformations 
like handling parentheses
````

### PDF page 100 · printed page 75 · b31

````text
Allow omitted 
multiplication symbols 
(e.g., 2y → 2*y).
````

### PDF page 100 · printed page 75 · b32

````text
from sympy.parsing import sympy_parser as spp
from sympy.core.sympify import SympifyError
from sympy.polys.polyerrors import PolynomialError
from tokenize import TokenError
 
def sympy_parser(expr):
    if expr is None or len(expr) > 2000: 
        return None
 
    try:
        return spp.parse_expr(
            expr,
            transformations=(
                *spp.standard_transformations,  
                
                spp.implicit_multiplication_application,
            ),
 
````

### PDF page 100 · printed page 75 · visual evidence

Page inventory records 2 embedded image placements and 66 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=100|View original page]]

### PDF page 101 · printed page 76 · b01

````text
76
Chapter 3  Evaluating reasoning models
````

### PDF page 101 · printed page 76 · b02

````text
            evaluate=True,  
        )
    except (SympifyError, SyntaxError, TypeError, AttributeError,
            IndexError, TokenError, ValueError, PolynomialError):
        return None
````

### PDF page 101 · printed page 76 · b03

````text
Evaluate during parsing so simple 
constants simplify (e.g., 2+3 → 5).
````

### PDF page 101 · printed page 76 · b04

````text
This sympy_parser function takes an input expression, such as the normalized answers 
we extract from the LLM response, and converts it into a SymPy object that can be 
reliably compared for mathematical equivalence. To do so, it applies SymPy’s standard 
parsing rules, supports implicit multiplication (for example, 2y instead of 2 * y), and 
simplifies basic arithmetic (so 2 + 3 becomes 5).
````

### PDF page 101 · printed page 76 · b05

````text
NOTE  The sympy_parser accounts for what may seem like an excessive num­
ber of error cases, but these are all errors I’ve encountered when evaluating 
the model on the 500 MATH-500 problems. The model does not always gener­
ate perfectly formatted outputs.
````

### PDF page 101 · printed page 76 · b06

````text
Let’s see sympy_parser in action and apply it to a normalized answer candidate:
````

### PDF page 101 · printed page 76 · b07

````text
print(sympy_parser(normalize_text(
    extract_final_candidate(model_answer)
)))
````

### PDF page 101 · printed page 76 · b08

````text
This returns the fraction 14/3. Next, let’s try an unnormalized fraction:
````

### PDF page 101 · printed page 76 · b09

````text
print(sympy_parser("28/6"))
````

### PDF page 101 · printed page 76 · b10

````text
Similarly, this returns 14/3.
````

### PDF page 101 · printed page 76 · b11

````text
Using sympy_parser, we can now implement the equality check function.
````

### PDF page 101 · printed page 76 · b12

````text
Listing 3.8  Equality check function using SymPy
````

### PDF page 101 · printed page 76 · b13

````text
First, check if the two expressions 
are exactly the same string.
````

### PDF page 101 · printed page 76 · b14

````text
Parse both expressions into 
````

### PDF page 101 · printed page 76 · b15

````text
SymPy objects (returns 
````

### PDF page 101 · printed page 76 · b16

````text
None if parsing fails).
````

### PDF page 101 · printed page 76 · b17

````text
If both expressions were 
parsed successfully, try 
symbolic comparison.
````

### PDF page 101 · printed page 76 · b18

````text
If the difference is 0, 
they are equivalent.
````

### PDF page 101 · printed page 76 · b19

````text
from sympy import simplify
 
def equality_check(expr_gtruth, expr_pred):
    if expr_gtruth == expr_pred:  
        return True
 
    
    gtruth, pred = sympy_parser(expr_gtruth), sympy_parser(expr_pred)
 
    if gtruth is not None and pred is not None:  
        try:
            return simplify(gtruth - pred) == 0  
        except (SympifyError, TypeError):
            pass
 
    return False
````

### PDF page 101 · printed page 76 · visual evidence

Page inventory records 0 embedded image placements and 12 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=101|View original page]]

### PDF page 102 · printed page 77 · b01

````text
	
77
Grading answers
````

### PDF page 102 · printed page 77 · b02

````text
The equality_check function in the preceding listing determines whether a model’s 
answer matches the ground-truth solution. It first looks for an exact string match, which 
is the simplest case. If the strings differ, it parses both expressions into SymPy objects 
(via the sympy_parser function we implemented in listing 3.7) and checks whether their 
difference simplifies to zero. This lets us recognize answers that may look different on 
the surface (for example, 14/3 and 28/6) but are mathematically the same.
````

### PDF page 102 · printed page 77 · b03

````text
Let’s try the equality checker from listing 3.8 on an example:
````

### PDF page 102 · printed page 77 · b04

````text
print(equality_check(
    normalize_text("13/4."),
    normalize_text(r"(13)/(4)")
))
````

### PDF page 102 · printed page 77 · b05

````text
As intended, this ignores the formatting and returns True. Next, let’s try a more chal­
lenging example and see whether the symbolic math parser recognizes that 0.5 is the 
same as 1/2:
````

### PDF page 102 · printed page 77 · b06

````text
print(equality_check(
    normalize_text("0.5"),
    normalize_text(r"(1)/(2)")
))
````

### PDF page 102 · printed page 77 · b07

````text
This also returns True. Now, let’s try a negative example:
````

### PDF page 102 · printed page 77 · b08

````text
print(equality_check(
    normalize_text("14/3"),
    normalize_text("15/3")
))
````

### PDF page 102 · printed page 77 · b09

````text
This returns False, since the expressions are different.
````

### PDF page 102 · printed page 77 · b10

````text
So far, so good. Based on these encouraging results, we might conclude that we now 
have a robust equality checker that we can use to evaluate the LLM on a math bench­
mark dataset. To make sure it’s ready for prime time, let’s try one more example:
````

### PDF page 102 · printed page 77 · b11

````text
print(equality_check(
    normalize_text("(14/3, 2/3)"),
    normalize_text("(14/3, 4/6)")
))
````

### PDF page 102 · printed page 77 · b12

````text
In this case, we are comparing two tuples. Since 2/3 and 4/6 are mathematically 
equivalent, we would expect the result to be True. Instead, the function returns False 
because it currently handles only simple expressions, not tuples. We will address this 
limitation in the next section.
````

### PDF page 102 · printed page 77 · b13

````text
3.7	
Grading answers
````

### PDF page 102 · printed page 77 · b14

````text
Now we’ll build on the previous section’s mathematical equality-checking function to 
implement a robust grading function that can also handle tuple-like expressions, such 
as correctly comparing "(14/3, 2/3)" and "(14/3, 4/6)".
````

### PDF page 103 · printed page 78 · b01

````text
78
Chapter 3  Evaluating reasoning models
````

### PDF page 103 · printed page 78 · b02

````text
First, we’ll implement a Python helper function that splits such tuple-like expressions 
into individual subparts.
````

### PDF page 103 · printed page 78 · b03

````text
Listing 3.9  A helper function to split tuple-like expressions
````

### PDF page 103 · printed page 78 · b04

````text
Check if text looks like a tuple or 
list, e.g., “(a, b)” or “[a, b]”.
````

### PDF page 103 · printed page 78 · b05

````text
Split on commas inside 
brackets and strip whitespace.
````

### PDF page 103 · printed page 78 · b06

````text
If text is empty, 
return an empty list.
````

### PDF page 103 · printed page 78 · b07

````text
def split_into_parts(text):
    result = [text]
 
    if text:  
        if (
            len(text) >= 2
            and text[0] in "([" and text[-1] in ")]"
            and "," in text[1:-1]
        ):
            items = [p.strip() for p in text[1:-1].split(",")]  
            if all(items):
                result = items
    else:  
        result = []
 
    return result
````

### PDF page 103 · printed page 78 · b08

````text
The preceding split_into_parts function helps us handle answers with multiple com­
ponents. If the input looks like a tuple or list, such as (a, b) or [a, b], it splits the con­
tent on the commas and returns the individual pieces. (If the string is empty, it simply 
returns an empty list.) In essence, this function breaks down multipart answers into 
smaller parts that can be checked one by one.
````

### PDF page 103 · printed page 78 · b09

````text
Before we implement the grading function, let’s take split_into_parts for a test 
drive on the tuple-like expression from earlier:
````

### PDF page 103 · printed page 78 · b10

````text
split_into_parts(normalize_text(r"(14/3, 2/3)"))
````

### PDF page 103 · printed page 78 · b11

````text
This returns ['14/3', '2/3'], as desired.
````

### PDF page 103 · printed page 78 · b12

````text
Now, we can implement the grade_answer function (listing 3.10), which splits tuple-like 
expressions (if present) into subparts and then uses the equality_check function from 
the previous section to compare a generated answer to a reference (ground truth) answer.
````

### PDF page 103 · printed page 78 · b13

````text
Listing 3.10  Function to grade predicted answers against the ground truth
````

### PDF page 103 · printed page 78 · b14

````text
Default outcome if checks fail
````

### PDF page 103 · printed page 78 · b15

````text
Only continue if 
both inputs are 
non-empty strings.
````

### PDF page 103 · printed page 78 · b16

````text
Ensure both sides have the 
same number of valid parts.
````

### PDF page 103 · printed page 78 · b17

````text
def grade_answer(pred_text, gt_text):
    result = False   
    if pred_text is not None and gt_text is not None:  
        gt_parts = split_into_parts(
            normalize_text(gt_text)
        )
        pred_parts = split_into_parts(
            normalize_text(pred_text)
        )
 
        if (gt_parts and pred_parts                
           and len(gt_parts) == len(pred_parts)):  
````

### PDF page 103 · printed page 78 · visual evidence

Page inventory records 0 embedded image placements and 13 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=103|View original page]]

### PDF page 104 · printed page 79 · b01

````text
	
79
Grading answers
````

### PDF page 104 · printed page 79 · b02

````text
Check each part for 
mathematical equivalence.
True only if all checks passed
````

### PDF page 104 · printed page 79 · b03

````text
            result = all(
                equality_check(gt, pred)
                for gt, pred in zip(gt_parts, pred_parts)
            )  
 
    return result  
````

### PDF page 104 · printed page 79 · b04

````text
This implementation of the grade_answer function first assumes the prediction is 
incorrect (False) and continues only if both the prediction and the ground truth are 
non-empty. It then normalizes each side and splits them into subparts (for example, 
breaking "(14/3, 2/3)" into ["14/3", "2/3"]). If the number of subparts matches, it 
compares them one by one using equality_check. The result is returned as correct 
(True) only if all pairs match mathematically.
````

### PDF page 104 · printed page 79 · b05

````text
We can think of the grade_answer function as an advanced version of the equality_
````

### PDF page 104 · printed page 79 · b06

````text
check function from the previous section. It can split tuple-like expressions and 
normalize the answers before applying the equality_check function.
````

### PDF page 104 · printed page 79 · b07

````text
On simple expressions, it works similarly to equality_check, returning True if two 
expressions are mathematically equivalent:
````

### PDF page 104 · printed page 79 · b08

````text
grade_answer("14/3", r"\frac{14}{3}")
````

### PDF page 104 · printed page 79 · b09

````text
In addition, it now also returns True for two mathematically equivalent tuple-like 
expressions:
````

### PDF page 104 · printed page 79 · b10

````text
grade_answer(r"(14/3, 2/3)", "(14/3, 4/6)")
````

### PDF page 104 · printed page 79 · b11

````text
To check the grade_answer function more comprehensively, the following listing con­
tains more diverse test cases.
````

### PDF page 104 · printed page 79 · b12

````text
Listing 3.11  Test cases and demo function to test the grader
````

### PDF page 104 · printed page 79 · b13

````text
Defines the test cases: 
(name, prediction, ground 
````

### PDF page 104 · printed page 79 · b14

````text
truth, expected result)
````

### PDF page 104 · printed page 79 · b15

````text
tests = [  
        ("check_1", "3/4", r"\frac{3}{4}", True),
        ("check_2", "(3)/(4)", r"3/4", True),
        ("check_3", r"\frac{\sqrt{8}}{2}", "sqrt(2)", True),
        ("check_4", r"\( \frac{1}{2} + \frac{1}{6} \)", "2/3", True),
        ("check_5", "(1, 2)", r"(1,2)", True),
        ("check_6", "(2, 1)", "(1, 2)", False),
        ("check_7", "(1, 2, 3)", "(1, 2)", False),
        ("check_8", "0.5", "1/2", True),
        ("check_9", "0.3333333333", "1/3", False),
        ("check_10", "1,234/2", "617", True),
        ("check_11", r"\text{2/3}", "2/3", True),
        ("check_12", "50%", "1/2", False),
        ("check_13", r"2\cdot 3/4", "3/2", True),
        ("check_14", r"90^\circ", "90", True),
        ("check_15", r"\left(\frac{3}{4}\right)", "3/4", True),
        ("check_16", r"2²", "2**2", True),
    ]
 
 
````

### PDF page 104 · printed page 79 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=104|View original page]]

### PDF page 105 · printed page 80 · b01

````text
80
Chapter 3  Evaluating reasoning models
````

### PDF page 105 · printed page 80 · b02

````text
Runs an equality check
````

### PDF page 105 · printed page 80 · b03

````text
Computes the max width for each 
column to align table nicely
````

### PDF page 105 · printed page 80 · b04

````text
Prints the table row by row
````

### PDF page 105 · printed page 80 · b05

````text
Prints the summary 
of passed tests
````

### PDF page 105 · printed page 80 · b06

````text
def run_demos_table(tests):
    header = ("Test", "Expect", "Got", "Status")
    rows = []
    for name, pred, gtruth, expect in tests:
        got = grade_answer(pred, gtruth)  
        status = "PASS" if got == expect else "FAIL"
        rows.append((name, str(expect), str(got), status))
 
    data = [header] + rows
    
    col_widths = [  
        max(len(row[i]) for row in data)
        for i in range(len(header))
    ]
 
    for row in data:  
        line = " | ".join(
            row[i].ljust(col_widths[i])
            for i in range(len(header))
        )
        print(line)
 
    passed = sum(r[3] == "PASS" for r in rows)  
    print(f"\nPassed {passed}/{len(rows)}")     
````

### PDF page 105 · printed page 80 · b07

````text
The code in listing 3.11 is a simple test suite that uses a selection of tests to check 
whether the grade_answer function works as intended. The tests list contains tuples 
covering fractions, LaTeX notation, tuple inputs, decimals, percentages, and other 
tricky formats. The run_demos_table function then runs each test by calling grade_
````

### PDF page 105 · printed page 80 · b08

````text
answer, collects the outcomes, and organizes the results into a formatted table.
````

### PDF page 105 · printed page 80 · b09

````text
Calling the run_demos_table(tests) function in listing 3.11 prints the following table:
````

### PDF page 105 · printed page 80 · b10

````text
Test     | Expect | Got   | Status
check_1  | True   | True  | PASS  
check_2  | True   | True  | PASS  
check_3  | True   | True  | PASS  
check_4  | True   | True  | PASS  
check_5  | True   | True  | PASS  
check_6  | False  | False | PASS  
check_7  | False  | False | PASS  
check_8  | True   | True  | PASS  
check_9  | False  | False | PASS  
check_10 | True   | True  | PASS  
check_11 | True   | True  | PASS  
check_12 | False  | False | PASS  
check_13 | True   | True  | PASS  
check_14 | True   | True  | PASS  
check_15 | True   | True  | PASS
check_16 | True   | True  | PASS  
 
Passed 16/16
````

### PDF page 105 · printed page 80 · b11

````text
As you can see from the PASS results, the grade_answer function is relatively robust and 
can handle a variety of differently formatted expressions.
````

### PDF page 105 · printed page 80 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=105|View original page]]

### PDF page 106 · printed page 81 · b01

````text
	
81
Loading the evaluation dataset
````

### PDF page 106 · printed page 81 · b02

````text
Exercise 3.1: Adding more test cases
````

### PDF page 106 · printed page 81 · b03

````text
Try to think of additional test cases, ideally, challenging ones, and add them to the 
run_demos_table() function. Can you find cases where the check fails incorrectly?
````

### PDF page 106 · printed page 81 · b04

````text
With grade_answer implemented, we now have the building blocks to evaluate the 
LLM. In the next section, we’ll load a math dataset on which to evaluate it.
````

### PDF page 106 · printed page 81 · b05

````text
3.8	
Loading the evaluation dataset
````

### PDF page 106 · printed page 81 · b06

````text
As you have seen so far in this chapter, implementing a robust verification pipeline can 
be tedious. Fortunately, we now have all the pieces in place, from answer extraction 
to grading, and we’re ready to evaluate the LLM on a benchmark dataset. As shown 
in figure 3.9, we’ll use the MATH-500 dataset (https://huggingface.co/datasets/
HuggingFaceH4/MATH-500), a widely used benchmark for reasoning models. It is a 
curated collection of 500 problems sampled from the original MATH dataset.
````

### PDF page 106 · printed page 81 · b07

````text
1
````

### PDF page 106 · printed page 81 · b08

````text
Load pretrained LLM
````

### PDF page 106 · printed page 81 · b09

````text
2
````

### PDF page 106 · printed page 81 · b10

````text
Ask LLM to generate answer
````

### PDF page 106 · printed page 81 · b11

````text
3
````

### PDF page 106 · printed page 81 · b12

````text
Extract final answer box
````

### PDF page 106 · printed page 81 · b13

````text
Dataset consisting of
many math problems
````

### PDF page 106 · printed page 81 · b14

````text
4
````

### PDF page 106 · printed page 81 · b15

````text
Normalize extracted answer
````

### PDF page 106 · printed page 81 · b16

````text
Verify equivalence
````

### PDF page 106 · printed page 81 · b17

````text
5
````

### PDF page 106 · printed page 81 · b18

````text
6
````

### PDF page 106 · printed page 81 · b19

````text
Grade answers
````

### PDF page 106 · printed page 81 · b20

````text
Load MATH-500 dataset
````

### PDF page 106 · printed page 81 · b21

````text
7
````

### PDF page 106 · printed page 81 · b22

````text
Evaluate the model
````

### PDF page 106 · printed page 81 · b23

````text
8
````

### PDF page 106 · printed page 81 · b24

````text
Figure 3.9  Loading the evaluation dataset. We completed steps 2-6 (generate, extract, normalize, verify, and 
grade answers) in the previous sections; the two remaining steps are to load the full dataset (step 7) and apply the 
same procedure across all the problems to evaluate the model (step 8).
````

### PDF page 106 · printed page 81 · visual evidence

Page inventory records 1 embedded image placements and 38 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=106|View original page]]

### PDF page 107 · printed page 82 · b01

````text
82
Chapter 3  Evaluating reasoning models
````

### PDF page 107 · printed page 82 · b02

````text
Using MATH-500 is a practical choice for three reasons. First, MATH-500 is large 
enough to be meaningful but still small enough to keep repeated evaluations through­
out the book manageable, whereas running the full MATH dataset each time would 
be much slower. Second, in later chapters we’ll use a non-overlapping training subset 
derived from the original MATH dataset, so keeping MATH-500 as a held-out evalua­
tion set gives us a clean reference point. Third, MATH-500 is a common benchmark 
dataset in the reasoning-model literature, which makes the results in this book easier to 
compare with prior work. I also prefer MATH-500 over simpler datasets such as GSM8K 
because it is more challenging for modern reasoning models and it better matches the 
kind of multistep symbolic verification pipeline we are building in this chapter.
````

### PDF page 107 · printed page 82 · b03

````text
We’ll load the MATH-500 dataset using the following code.
````

### PDF page 107 · printed page 82 · b04

````text
Listing 3.12  Loading the MATH-500 dataset
````

### PDF page 107 · printed page 82 · b05

````text
import json
import requests
 
def load_math500_test(local_path="math500_test.json", save_copy=True):
    local_path = Path(local_path)
    url = (
        "https://raw.githubusercontent.com/rasbt/reasoning-from-scratch/"
        "main/ch03/01_main-chapter-code/math500_test.json"
    )
 
    if local_path.exists():
        with local_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        r = requests.get(url, timeout=30)
        r.raise_for_status()
        data = r.json()
 
        if save_copy:  # Saves a local copy
            with local_path.open("w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
 
    return data
 
math_data = load_math500_test()
print("Number of entries:", len(math_data))
````

### PDF page 107 · printed page 82 · b06

````text
This prints the following result:
````

### PDF page 107 · printed page 82 · b07

````text
Number of entries: 500
````

### PDF page 107 · printed page 82 · b08

````text
Loading the dataset from Hugging Face Model Hub
````

### PDF page 107 · printed page 82 · b09

````text
The MATH-500 dataset split was originally proposed in the PRM800K repository 
(https://github.com/openai/prm800k/tree/main?tab=readme-ov-file#math-splits), 
````

### PDF page 107 · printed page 82 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=107|View original page]]

### PDF page 108 · printed page 83 · b01

````text
	
83
Loading the evaluation dataset
````

### PDF page 108 · printed page 83 · b02

````text
and it is also available on the Hugging Face Hub (https://huggingface.co/datasets/­
HuggingFaceH4/MATH-500). The code we use in this chapter loads a copy from the 
code repository so you can ensure reproducibility if the external sources change.
````

### PDF page 108 · printed page 83 · b03

````text
If you prefer to download the dataset directly from Hugging Face, you can use the 
following optional code. Note that this requires the datasets library, which can be 
installed via pip install datasets or uv add datasets:
````

### PDF page 108 · printed page 83 · b04

````text
from datasets import load_dataset
dset = load_dataset("HuggingFaceH4/MATH-500", split="test")
````

### PDF page 108 · printed page 83 · b05

````text
Before we implement the model evaluation pipeline in the next section, let’s take a 
closer look at the structure of the dataset by printing its first entry (we’ll use the built-in 
````

### PDF page 108 · printed page 83 · b06

````text
pprint library for nicer formatting):
````

### PDF page 108 · printed page 83 · b07

````text
from pprint import pprint
pprint(math_data[0])
````

### PDF page 108 · printed page 83 · b08

````text
This produces the following output:
````

### PDF page 108 · printed page 83 · b09

````text
{'answer': '\\left( 3, \\frac{\\pi}{2} \\right)',
 'level': 2,
 'problem': 'Convert the point $(0,3)$ in rectangular coordinates to polar '
            'coordinates.  Enter your answer in the form $(r,\\theta),$ where '
            '$r > 0$ and $0 \\le \\theta < 2 \\pi.$',
 'solution': 'We have that $r = \\sqrt{0^2 + 3^2} = 3.$  Also, if we draw the '
             'line connecting the origin and $(0,3),$ this line makes an 
````

### PDF page 108 · printed page 83 · b10

````text
angle '
             'of $\\frac{\\pi}{2}$ with the positive $x$-axis.\n'
             '\n'
             '[asy]\n'
             'unitsize(0.8 cm);\n'
             '\n'
             'draw((-0.5,0)--(3.5,0));\n'
             'draw((0,-0.5)--(0,3.5));\n'
             'draw(arc((0,0),3,0,90),red,Arrow(6));\n'
             '\n'
             'dot((0,3), red);\n'
             'label("$(0,3)$", (0,3), W);\n'
             'dot((3,0), red);\n'
             '[/asy]\n'
             '\n'
             'Therefore, the polar coordinates are $\\boxed{\\left( 3, '
             '\\frac{\\pi}{2} \\right)}.$',
 'subject': 'Precalculus',
 'unique_id': 'test/precalculus/807.json'}
````

### PDF page 108 · printed page 83 · b11

````text
As you can see, the dataset entry is formatted as a Python dictionary with keys and val­
ues, sorted in alphabetical order. These are the relevant keys:
````

### PDF page 108 · printed page 83 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=108|View original page]]

### PDF page 109 · printed page 84 · b01

````text
84
Chapter 3  Evaluating reasoning models
````

### PDF page 109 · printed page 84 · b02

````text
¡ problem: The math question or problem for the LLM to solve
````

### PDF page 109 · printed page 84 · b03

````text
¡ answer: The correct (ground truth) answer we want to compare the LLM answer 
````

### PDF page 109 · printed page 84 · b04

````text
against
````

### PDF page 109 · printed page 84 · b05

````text
¡ solution: A worked-out, step-by-step explanation of the problem (not used in 
````

### PDF page 109 · printed page 84 · b06

````text
this chapter, but useful for training or analysis)
````

### PDF page 109 · printed page 84 · b07

````text
Now that we have a pretrained LLM, evaluation functions, and a benchmark dataset to 
work with, we can evaluate the model.
````

### PDF page 109 · printed page 84 · b08

````text
3.9	
Evaluating the model
````

### PDF page 109 · printed page 84 · b09

````text
In this section, we’ll put the LLM text generation and evaluation tools from steps 2–6 
in figure 3.10 into practice and apply them to the MATH-500 dataset (step 8), which we 
loaded in the previous section. This full pipeline will be important in future chapters 
because it will be the main way we’ll measure progress when we compare prompting 
methods and training-based improvements.
````

### PDF page 109 · printed page 84 · b10

````text
1
````

### PDF page 109 · printed page 84 · b11

````text
Load pretrained LLM
````

### PDF page 109 · printed page 84 · b12

````text
2
````

### PDF page 109 · printed page 84 · b13

````text
Ask LLM to generate answer
````

### PDF page 109 · printed page 84 · b14

````text
Step 8 executes steps 2–6 on problems
from the MATH-500 dataset shown below.
````

### PDF page 109 · printed page 84 · b15

````text
3
````

### PDF page 109 · printed page 84 · b16

````text
Extract final answer box
````

### PDF page 109 · printed page 84 · b17

````text
MATH-500 accuracy
````

### PDF page 109 · printed page 84 · b18

````text
4
````

### PDF page 109 · printed page 84 · b19

````text
Normalize extracted answer
````

### PDF page 109 · printed page 84 · b20

````text
LLM
Dataset consisting of
many math problems
````

### PDF page 109 · printed page 84 · b21

````text
Verify equivalence
````

### PDF page 109 · printed page 84 · b22

````text
5
````

### PDF page 109 · printed page 84 · b23

````text
6
````

### PDF page 109 · printed page 84 · b24

````text
Grade answers
````

### PDF page 109 · printed page 84 · b25

````text
Load MATH-500 dataset
````

### PDF page 109 · printed page 84 · b26

````text
7
````

### PDF page 109 · printed page 84 · b27

````text
Evaluate the model
````

### PDF page 109 · printed page 84 · b28

````text
8
````

### PDF page 109 · printed page 84 · b29

````text
Figure 3.10  The complete evaluation pipeline for the MATH-500 dataset. After loading the dataset (step 7), steps 
2–6 are applied systematically across all problems to obtain the final model evaluation (step 8).
````

### PDF page 109 · printed page 84 · visual evidence

Page inventory records 1 embedded image placements and 50 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=109|View original page]]

### PDF page 110 · printed page 85 · b01

````text
	
85
Evaluating the model
````

### PDF page 110 · printed page 85 · b02

````text
As you may recall from section 3.4, our answer-checking pipeline expects the model to 
return the answer in boxed form, which is a common convention when evaluating rea­
soning models on math problems. To increase the likelihood that the model adheres 
to this format, we can format the prompt as follows.
````

### PDF page 110 · printed page 85 · b03

````text
Listing 3.13  Function to render a prompt template for math evaluation
````

### PDF page 110 · printed page 85 · b04

````text
def render_prompt(prompt):
    template = (
        "You are a helpful math assistant.\n"
        "Answer the question and write the final result on a new line as:\n"
        "\\boxed{ANSWER}\n\n"
        f"Question:\n{prompt}\n\nAnswer:"
    )
    return template
````

### PDF page 110 · printed page 85 · b05

````text
Let’s now apply this prompt template to the example prompt introduced in section 3.2 
and shown again here:
````

### PDF page 110 · printed page 85 · b06

````text
prompt = (
    r"If $a+b=3$ and $ab=\tfrac{13}{6}$, "
    r"what is the value of $a^2+b^2$?"
)
prompt_fmt = render_prompt(prompt)
print(prompt_fmt)
````

### PDF page 110 · printed page 85 · b07

````text
The formatted prompt is now as follows:
````

### PDF page 110 · printed page 85 · b08

````text
You are a helpful math assistant.
Answer the question and write the final result on a new line as:
\boxed{ANSWER}
 
Question:
If $a+b=3$ and $ab=\tfrac{13}{6}$, what is the value of $a^2+b^2$?
 
Answer:
````

### PDF page 110 · printed page 85 · b09

````text
Next, we’ll pass the prompt to the text generation wrapper function we defined in list­
ing 3.3 to recap the text generation process before we construct the model evaluation 
function:
````

### PDF page 110 · printed page 85 · b10

````text
generated_text = generate_text_stream_concat(
    model, tokenizer, prompt_fmt, device,
    max_new_tokens=2048,
    verbose=True
)
````

### PDF page 110 · printed page 85 · b11

````text
Using this prompt example, the model responds with a relatively brief answer: 
````

### PDF page 110 · printed page 85 · b12

````text
"\boxed{10}". (Note that the generated response may differ depending on whether 
you run the code on a CPU, CUDA, or MPS device.)
````

### PDF page 110 · printed page 85 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=110|View original page]]

### PDF page 111 · printed page 86 · b01

````text
86
Chapter 3  Evaluating reasoning models
````

### PDF page 111 · printed page 86 · b02

````text
While brevity can speed up generation by reducing the number of tokens, the 
response is incorrect. In section 3.3, by contrast, without a prompt template, the model 
produced a longer response, which led to the correct answer, 14/3.
````

### PDF page 111 · printed page 86 · b03

````text
Whether the prompt template is well suited to a given model and task needs to be 
determined on a larger set of examples, such as the MATH-500 dataset, before we can 
draw any conclusions.
````

### PDF page 111 · printed page 86 · b04

````text
Prompt template choices
````

### PDF page 111 · printed page 86 · b05

````text
The prompt template in listing 3.13 is used here to show how you can implement a 
model evaluation pipeline with answers that are automatically checked for correct­
ness. The chosen template encourages short outputs, which will let you work through 
this chapter efficiently on a first read. Afterward, I recommend revisiting the chapter’s 
examples with alternative settings to optimize accuracy on the official Qwen3 reason­
ing model variant used here as a reference model.
````

### PDF page 111 · printed page 86 · b06

````text
As it turns out, using no prompt template boosts the base model’s performance by 
50%, but it reduces the reasoning model’s accuracy by 40%.
````

### PDF page 111 · printed page 86 · b07

````text
Additionally, we can experiment with alternative prompt templates. For instance, the 
standard prompt commonly used for the MATH-500 benchmark is a variant of listing 
3.13 that swaps “Question:” for “Problem:”. This seemingly minor change improves 
the base model’s accuracy by approximately 20%, likely because it better matches 
the memorized training data (assuming the MATH-500 test set was included in the 
training corpus). While the base model benefits from this change, the reasoning 
model variant’s accuracy drops by 30%.
````

### PDF page 111 · printed page 86 · b08

````text
Earlier, I mentioned that answer extraction is a simple, mechanical task that can 
be solved with deterministic code rather than by employing another LLM for answer 
extraction. Based on the change in accuracy across different prompting templates, it 
looks like our extraction method may not be reliable. This is not necessarily the case.
````

### PDF page 111 · printed page 86 · b09

````text
Also, it’s not necessarily the case that the LLM generates misformatted answers. It 
may simply be incorrect, and switching to another LLM for extraction would not solve 
that. Smaller base models are often quite sensitive to prompt phrasing. In the next 
chapter, you’ll see that this becomes even more apparent once we introduce addi­
tional prompt variations.
````

### PDF page 111 · printed page 86 · b10

````text
Before we implement the final model evaluation function, let’s test our model evalua­
tion pipeline from end to end on a smaller example using the following demo function.
````

### PDF page 111 · printed page 86 · b11

````text
Listing 3.14  Demo function to run the evaluation pipeline
````

### PDF page 111 · printed page 86 · b12

````text
Test the example with “problem” 
and “answer” fields.
````

### PDF page 111 · printed page 86 · b13

````text
1. Apply prompt template
````

### PDF page 111 · printed page 86 · b14

````text
def mini_eval_demo(model, tokenizer, device):
    ex = {  
        "problem": "Compute 1/2 + 1/6.",
        "answer": "2/3"
    }
    prompt = render_prompt(ex["problem"])     
````

### PDF page 111 · printed page 86 · visual evidence

Page inventory records 0 embedded image placements and 11 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=111|View original page]]

### PDF page 112 · printed page 87 · b01

````text
	
87
Evaluating the model
````

### PDF page 112 · printed page 87 · b02

````text
2. Generate response
````

### PDF page 112 · printed page 87 · b03

````text
3. Extract and 
normalize answer
````

### PDF page 112 · printed page 87 · b04

````text
4. Grade answer
````

### PDF page 112 · printed page 87 · b05

````text
    gen_text = generate_text_stream_concat(   
        model, tokenizer, prompt, device,     
        max_new_tokens=64,                    
    )                                         
    pred_answer = extract_final_candidate(gen_text)  
    is_correct = grade_answer(                       
        pred_answer, ex["answer"]                    
    )                                                
    
    print(f"Device: {device}")
    print(f"Prediction: {pred_answer}")
    print(f"Ground truth: {ex['answer']}")
    print(f"Correct: {is_correct}")
````

### PDF page 112 · printed page 87 · b06

````text
This mini_eval_demo function combines all the aspects we have covered so far in this 
chapter:
````

### PDF page 112 · printed page 87 · b07

````text
1	 Applying a prompt template
````

### PDF page 112 · printed page 87 · b08

````text
2	 Feeding the formatted prompt to the LLM to generate an answer
````

### PDF page 112 · printed page 87 · b09

````text
3	 Extracting and normalizing the answer
````

### PDF page 112 · printed page 87 · b10

````text
4	 Grading the answer
````

### PDF page 112 · printed page 87 · b11

````text
The mini_eval_demo function essentially connects the evaluation components into a 
small function that we can use to test the code before building our final evaluation 
pipeline for the MATH-500 dataset. The code starts with a toy example (ex), renders 
the problem into the prompt template (prompt), and streams a response from the 
model (generate_text_stream_concat). It then parses the model output into a final 
candidate answer (pred_answer) and grades it against the ground truth with grade_
````

### PDF page 112 · printed page 87 · b12

````text
answer. Lastly, it prints the results for us to evaluate.
````

### PDF page 112 · printed page 87 · b13

````text
Calling the mini_eval_demo(model, tokenizer, device) function results in the fol­
lowing output:
````

### PDF page 112 · printed page 87 · b14

````text
Device: mps
Prediction: 1/3
Ground truth: 2/3
Correct: False
````

### PDF page 112 · printed page 87 · b15

````text
You can see that the generated answer ("1/3") was correctly extracted, but it doesn’t 
match the correct answer ("2/3"), so the check returns False. (Note that your results 
may differ depending on whether you run the code on a CPU, CUDA, or MPS device.)
````

### PDF page 112 · printed page 87 · b16

````text
Now that we have tested our workflow on a simple example, let’s implement it on the 
MATH-500 dataset.
````

### PDF page 112 · printed page 87 · b17

````text
Listing 3.15  End-to-end model evaluation pipeline for MATH-500 dataset
````

### PDF page 112 · printed page 87 · b18

````text
Helper function to print progress with 
optional ETA (estimated time to arrival)
````

### PDF page 112 · printed page 87 · b19

````text
import time
 
 
def eta_progress_message(  
````

### PDF page 112 · printed page 87 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=112|View original page]]

### PDF page 113 · printed page 88 · b01

````text
88
Chapter 3  Evaluating reasoning models
````

### PDF page 113 · printed page 88 · b02

````text
Make the filename 
compatible with Windows.
````

### PDF page 113 · printed page 88 · b03

````text
Save the results 
for inspection.
````

### PDF page 113 · printed page 88 · b04

````text
    processed,
    total,
    start_time,
    show_eta=False,
    label="Progress",
):
    progress = f"{label}: {processed}/{total}"
    pad_width = len(f"{label}: {total}/{total} | ETA: 00h 00m 00s")
    if not show_eta or processed <= 0:          
        return progress.ljust(pad_width)
 
    elapsed = time.time() - start_time
    if elapsed <= 0:
        return progress.ljust(pad_width)
 
    remaining = max(total - processed, 0)
 
    if processed:
        avg_time = elapsed / processed
        eta_seconds = avg_time * remaining
    else:
        eta_seconds = 0
 
    eta_seconds = max(int(round(eta_seconds)), 0)
    minutes, rem_seconds = divmod(eta_seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        eta = f"{hours}h {minutes:02d}m {rem_seconds:02d}s"
    elif minutes:
        eta = f"{minutes:02d}m {rem_seconds:02d}s"
    else:
        eta = f"{rem_seconds:02d}s"
 
    message = f"{progress} | ETA: {eta}"
    return message.ljust(pad_width)
 
 
def evaluate_math500_stream(
    model,
    tokenizer,
    device,
    math_data,
    out_path=None,
    max_new_tokens=512,
    verbose=False,
):
 
    if out_path is None:
        dev_name = str(device).replace(":", "-")      
        out_path = Path(f"math500-{dev_name}.jsonl")
 
    num_examples = len(math_data)
    num_correct = 0
    start_time = time.time()
 
    with open(out_path, "w", encoding="utf-8") as f:   
````

### PDF page 113 · printed page 88 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=113|View original page]]

### PDF page 114 · printed page 89 · b01

````text
	
89
Evaluating the model
````

### PDF page 114 · printed page 89 · b02

````text
Apply the prompt template.
````

### PDF page 114 · printed page 89 · b03

````text
Generate a response.
````

### PDF page 114 · printed page 89 · b04

````text
Extract and normalize 
the answer.
````

### PDF page 114 · printed page 89 · b05

````text
Grade the answer.
````

### PDF page 114 · printed page 89 · b06

````text
Record to be saved for inspection
````

### PDF page 114 · printed page 89 · b07

````text
Print the responses during generation.
````

### PDF page 114 · printed page 89 · b08

````text
        for i, row in enumerate(math_data, start=1):
            prompt = render_prompt(row["problem"])     
            gen_text = generate_text_stream_concat(    
                model, tokenizer, prompt, device,
                max_new_tokens=max_new_tokens,
                verbose=verbose,
            )
 
            extracted = extract_final_candidate(       
                gen_text
            )
            is_correct = grade_answer(                 
                extracted, row["answer"]
            )
            num_correct += int(is_correct)
 
            record = {                                 
                "index": i,
                "problem": row["problem"],
                "gtruth_answer": row["answer"],
                "generated_text": gen_text,
                "extracted": extracted,
                "correct": bool(is_correct),
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
 
            progress_msg = eta_progress_message(
                processed=i,
                total=num_examples,
                start_time=start_time,
                show_eta=True,
                label="MATH-500",
            )
            print(progress_msg, end="\r", flush=True)
 
            if verbose:                                
                print(
                    f"\n\n{'='*50}\n{progress_msg}\n"
                    f"{'='*50}\nExtracted: {extracted}\n"
                    f"Expected:  {row['answer']}\n"
                    f"Correct so far: {num_correct}\n{'-'*50}"
                )
 
    seconds_elapsed = time.time() - start_time
    acc = num_correct / num_examples if num_examples else 0.0
    print(f"\nAccuracy: {acc*100:.1f}% ({num_correct}/{num_examples})")
    print(f"Total time: {seconds_elapsed/60:.1f} min")
    print(f"Logs written to: {out_path}")
    return num_correct, num_examples, acc
````

### PDF page 114 · printed page 89 · b09

````text
The evaluate_math500_stream function in listing 3.15 uses the same main steps as the 
smaller demo function from listing 3.14: for each problem, it renders the prompt, 
streams a model response, extracts the answer candidate, and grades it against the ref­
erence answer.
````

### PDF page 114 · printed page 89 · visual evidence

Page inventory records 0 embedded image placements and 12 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=114|View original page]]

### PDF page 115 · printed page 90 · b01

````text
90
Chapter 3  Evaluating reasoning models
````

### PDF page 115 · printed page 90 · b02

````text
In addition to iterating over a dataset with multiple entries, it adds a few extra bells 
and whistles. For instance, it saves the generated responses to a JSON file in a Python 
dictionary-like format for record keeping and closer inspection.
````

### PDF page 115 · printed page 90 · b03

````text
Let’s now run this function on a subset: the first 10 examples of MATH-500. This 
takes about 0.7 minutes on a Mac Mini with an M4 chip. (Evaluating the reasoning 
model variant takes about 7 minutes because it generates longer responses.)
````

### PDF page 115 · printed page 90 · b04

````text
Only evaluate on the first 10 examples.
````

### PDF page 115 · printed page 90 · b05

````text
print("Model:", WHICH_MODEL)
print("Device:", device)
num_correct, num_examples, acc = evaluate_math500_stream(
    model, tokenizer, device, 
    math_data=math_data[:10],  
    max_new_tokens=2048,
    verbose=False              
)
````

### PDF page 115 · printed page 90 · b06

````text
Set to true to read the responses 
as they are being generated.
````

### PDF page 115 · printed page 90 · b07

````text
In the preceding code example, we set max_new_tokens to a generous 2,048 because 
the reasoning model variant, by design, tends to generate much longer responses, and 
we don’t want to cut it off prematurely. This leads to much longer evaluation times, 
and it may appear that generation is stuck. Optionally, you could set verbose=True to 
see the response being generated live, token by token.
````

### PDF page 115 · printed page 90 · b08

````text
The result of running evaluate_math500_stream is as follows:
````

### PDF page 115 · printed page 90 · b09

````text
Model: base
Device: mps
MATH-500: 10/10 | ETA: 00s
Accuracy: 30.0% (3/10)
Total time: 0.4 min
````

### PDF page 115 · printed page 90 · b10

````text
(As usual, the results may differ depending on whether you execute the code on a 
CPU, CUDA, or MPS device.)
````

### PDF page 115 · printed page 90 · b11

````text
As you can see, the model achieves a relatively low accuracy of 30%. We can open 
the math500_base-mps.jsonl file in a text editor to analyze the results together with 
the generated response. For instance, the answers have been successfully extracted in 
all cases, but they are simply wrong, which indicates that the model does not have very 
strong math-problem-solving capabilities (yet). This is expected because it is merely a 
base model.
````

### PDF page 115 · printed page 90 · b12

````text
Loading the .jsonl file programmatically
````

### PDF page 115 · printed page 90 · b13

````text
The .jsonl file suffix is a convention used for JSON files with one data entry per row. 
You can view it in your favorite text editor. Optionally, you can load the .jsonl file cre­
ated during the evaluation in Python using the following code:
````

### PDF page 115 · printed page 90 · b14

````text
dev_name = str(device).replace(":", "-")
local_path = f"math500_{WHICH_MODEL}-{dev_name}.jsonl"
````

### PDF page 115 · printed page 90 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=115|View original page]]

### PDF page 116 · printed page 91 · b01

````text
	
91
Evaluating the model
````

### PDF page 116 · printed page 91 · b02

````text
results = []
with open(local_path, "r") as f:
    for line in f:
        if line.strip():
            results.append(json.loads(line))
````

### PDF page 116 · printed page 91 · b03

````text
The reasoning model variant, which you can enable by setting WHICH_MODEL = 
````

### PDF page 116 · printed page 91 · b04

````text
"reasoning" in listing 3.1, performs much better, achieving 90% accuracy on the same 
10-sample subset and 50.8% on the complete 500-sample dataset, as shown in table 3.1.
````

### PDF page 116 · printed page 91 · b05

````text
Table 3.1  MATH-500 task accuracy on different devices
````

### PDF page 116 · printed page 91 · b06

````text
Mode
Device
Accuracy
MATH-500 size
````

### PDF page 116 · printed page 91 · b07

````text
Base
CPU
30%
10
````

### PDF page 116 · printed page 91 · b08

````text
Base
CUDA
30%
10
````

### PDF page 116 · printed page 91 · b09

````text
Base
MPS
30%
10
````

### PDF page 116 · printed page 91 · b10

````text
Reasoning
CPU
90%
10
````

### PDF page 116 · printed page 91 · b11

````text
Reasoning
CUDA
90%
10
````

### PDF page 116 · printed page 91 · b12

````text
Reasoning
MPS
80%
10
````

### PDF page 116 · printed page 91 · b13

````text
Base
CUDA
15.3%
500
````

### PDF page 116 · printed page 91 · b14

````text
Reasoning
CUDA
50.8%
500
````

### PDF page 116 · printed page 91 · b15

````text
As shown in table 3.1, the reasoning variant, with its longer responses, has drastically 
improved accuracy, but it also increases compute intensity and answer generation time 
substantially (from 0.4 minutes for the base model to 7 minutes for the reasoning 
model on a Mac Mini with an M4 chip on the 10-sample subset, and from 13.3 minutes 
to 185.4 minutes on an NVIDIA H100 GPU on the 500-sample dataset), which high­
lights one of the tradeoffs of using reasoning models. Note that these numbers were 
obtained in PyTorch 2.8 and can differ across PyTorch versions.
````

### PDF page 116 · printed page 91 · b16

````text
TIP  The book’s code repository contains a bonus script that runs the code 
in this chapter in batched mode (https://github.com/rasbt/reasoning
-from-scratch/blob/main/ch03/02_math500-verifier-scripts/evaluate_
math500_batched.py). This means it processes multiple examples per forward 
pass to speed up evaluation, but it requires more RAM. Using a batch size of 
128 to evaluate all 500 samples reduces the running time of the base model 
from 13.3 minutes to 3.3 minutes on an H100 GPU. Similarly, it reduces the 
running time of the reasoning model from 185.4 minutes to 14.6 minutes. 
Note that the H100 is used as an example here; the script is compatible with 
other GPUs as well.
````

### PDF page 116 · printed page 91 · visual evidence

Page inventory records 0 embedded image placements and 48 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=116|View original page]]

### PDF page 117 · printed page 92 · b01

````text
92
Chapter 3  Evaluating reasoning models
````

### PDF page 117 · printed page 92 · b02

````text
Exercise 3.2: Calculating the average response length
````

### PDF page 117 · printed page 92 · b03

````text
Try modifying the code in this chapter to also report the average response length in 
the evaluate_math500_stream function (listing 3.15). Instead of modifying the func­
tion directly, you could also compute the response length from the generated JSON 
report files.
````

### PDF page 117 · printed page 92 · b04

````text
Exercise 3.3: Extending or changing the evaluation dataset
````

### PDF page 117 · printed page 92 · b05

````text
We chose a subset of only 10 examples for computational efficiency. You can also run 
the code on larger or different portions of the dataset to see whether the ­10-sample 
subset is representative. Ideally, you could also experiment with your own data. (For 
reference, evaluating the base model on the complete MATH-500 dataset takes 
about 13.3 minutes for the base model and 185.4 minutes for the reasoning model 
on an H100.)
````

### PDF page 117 · printed page 92 · b06

````text
Exercise 3.4: Experimenting with different prompt templates
````

### PDF page 117 · printed page 92 · b07

````text
Models can be sensitive to different prompt templates. Experiment with different 
prompt templates in listing 3.13 to see how they affect the results. Also, while the 
Qwen3 team recommends using the base model without an additional chat template, 
you can enable the apply_chat_template=True setting in the tokenizer (listing 3.1) 
and observe whether it improves base model performance.
````

### PDF page 117 · printed page 92 · b08

````text
This concludes our implementation of a verification-based approach for math tasks 
(figure 3.11). I chose math because it is both natural to implement and widely used 
in reasoning-specific training, particularly reinforcement learning with verifiable 
rewards, which we’ll cover in chapter 6. The same concept can be extended to other 
domains, such as code; we didn’t explore that here because executing code would 
involve setting up a secure virtual environment.
````

### PDF page 117 · printed page 92 · b09

````text
Before we move on, it’s worth noting that evaluation also comes in many other fla­
vors. In this chapter, we focused on verification-based accuracy for math problems 
because it is a popular method and because we will reuse this verifier as part of the 
reinforcement learning pipeline in chapters 6 and 7. For a broader overview, appendix 
F walks through other common evaluation strategies, such as multiple-­choice bench­
marks, verifiers, leaderboards, and LLM-as-judge setups. It also includes hands-on 
examples if you want a quick tour of how these methods work in practice.
````

### PDF page 117 · printed page 92 · b10

````text
Now that we have an evaluation framework in place, the next chapter will focus on 
improving reasoning capabilities through more advanced inference (text generation) 
techniques.
````

### PDF page 117 · printed page 92 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=117|View original page]]

### PDF page 118 · printed page 93 · b01

````text
	
93
Summary
````

### PDF page 118 · printed page 93 · b02

````text
Stage 4: Reasoning
````

### PDF page 118 · printed page 93 · b03

````text
Stage 2: Measuring
````

### PDF page 118 · printed page 93 · b04

````text
performance
````

### PDF page 118 · printed page 93 · b05

````text
with training
(chapters 6 to 8)
````

### PDF page 118 · printed page 93 · b06

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 118 · printed page 93 · b07

````text
Stage 1: LLM basics
````

### PDF page 118 · printed page 93 · b08

````text
4
````

### PDF page 118 · printed page 93 · b09

````text
2
````

### PDF page 118 · printed page 93 · b10

````text
without training
(chapters 4 and 5)
````

### PDF page 118 · printed page 93 · b11

````text
(chapter 2)
````

### PDF page 118 · printed page 93 · b12

````text
Evaluation
````

### PDF page 118 · printed page 93 · b13

````text
Training
techniques
````

### PDF page 118 · printed page 93 · b14

````text
3
````

### PDF page 118 · printed page 93 · b15

````text
1
````

### PDF page 118 · printed page 93 · b16

````text
Conventional
````

### PDF page 118 · printed page 93 · b17

````text
LLM
````

### PDF page 118 · printed page 93 · b18

````text
Inference
techniques
````

### PDF page 118 · printed page 93 · b19

````text
Reinforcement
````

### PDF page 118 · printed page 93 · b20

````text
Benchmark-based
````

### PDF page 118 · printed page 93 · b21

````text
learning
````

### PDF page 118 · printed page 93 · b22

````text
evaluation
````

### PDF page 118 · printed page 93 · b23

````text
Loading pretrained
````

### PDF page 118 · printed page 93 · b24

````text
Advanced text
generation and voting
````

### PDF page 118 · printed page 93 · b25

````text
weights
````

### PDF page 118 · printed page 93 · b26

````text
Judgment-based
````

### PDF page 118 · printed page 93 · b27

````text
Distillation
````

### PDF page 118 · printed page 93 · b28

````text
evaluation
````

### PDF page 118 · printed page 93 · b29

````text
Self-refinement
````

### PDF page 118 · printed page 93 · b30

````text
Text generation
````

### PDF page 118 · printed page 93 · b31

````text
Leaderboards
LLM judges
````

### PDF page 118 · printed page 93 · b32

````text
★Verifiers
Multiple
````

### PDF page 118 · printed page 93 · b33

````text
choice
````

### PDF page 118 · printed page 93 · b34

````text
In this chapter, we implemented a
verification-based evaluation technique.
````

### PDF page 118 · printed page 93 · b35

````text
Figure 3.11  A model of the topics covered in this book. This chapter implements a verification-based evaluation 
pipeline. In the next chapter, we improve the reasoning capabilities of the LLM through more advanced inference 
techniques.
````

### PDF page 118 · printed page 93 · b36

````text
Summary
````

### PDF page 118 · printed page 93 · b37

````text
¡ There are four main evaluation methods for LLMs: multiple choice, verifiers, 
````

### PDF page 118 · printed page 93 · b38

````text
leaderboards, and LLM judges.
````

### PDF page 118 · printed page 93 · b39

````text
¡ Verification-based evaluation methods allow free-form answers and use external 
````

### PDF page 118 · printed page 93 · b40

````text
tools to check correctness.
````

### PDF page 118 · printed page 93 · b41

````text
¡ This chapter focuses on verification-based evaluation by building a math verifier 
````

### PDF page 118 · printed page 93 · b42

````text
that extracts, normalizes, and checks answers with SymPy.
–	 The verification pipeline involves several core steps, from loading the LLM to 
````

### PDF page 118 · printed page 93 · b43

````text
running the evaluation on a dataset.
–	 As part of the verification pipeline, answer extraction uses string parsing to 
````

### PDF page 118 · printed page 93 · b44

````text
locate boxed content (with fallback mechanisms for missing boxes).
–	 Another step implements normalization, which standardizes diverse answer 
````

### PDF page 118 · printed page 93 · b45

````text
formats by stripping LaTeX and converting mathematical notation.
````

### PDF page 118 · printed page 93 · b46

````text
¡ Finally, the pipeline uses mathematical equivalence checking (via SymPy) to 
````

### PDF page 118 · printed page 93 · b47

````text
compare expressions symbolically.
````

### PDF page 118 · printed page 93 · b48

````text
¡ The MATH-500 dataset provides 500 curated math problems for evaluation.
````

### PDF page 118 · printed page 93 · b49

````text
¡ Prompt templates significantly impact model performance.
````

### PDF page 118 · printed page 93 · b50

````text
¡ The reasoning model achieves higher accuracy than the base model, but it 
````

### PDF page 118 · printed page 93 · b51

````text
requires a much longer running time.
````

### PDF page 118 · printed page 93 · visual evidence

Page inventory records 0 embedded image placements and 52 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=118|View original page]]
