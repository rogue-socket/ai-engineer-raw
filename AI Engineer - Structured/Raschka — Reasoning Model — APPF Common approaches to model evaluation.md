# Common approaches to model evaluation

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=402|Original PDF pages 402–421]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Common approaches to model evaluation

### PDF page 402 · printed page 377 · b01

````text
appendix F
Common approaches to 
````

### PDF page 402 · printed page 377 · b02

````text
model evaluation
````

### PDF page 402 · printed page 377 · b03

````text
F.1	
Understanding the main evaluation methods for LLMs
````

### PDF page 402 · printed page 377 · b04

````text
There are four common ways of evaluating trained LLMs in practice: multiple choice, 
verifiers, leaderboards, and LLM judges, as shown in figure F.1. Research papers, mar­
keting materials, technical reports, and model cards (a term for LLM-specific tech­
nical reports) often include results from two or more of these categories.
````

### PDF page 402 · printed page 377 · b05

````text
As you can see in figure F.1, the four evaluation categories introduced here fall 
into two groups: benchmark-based evaluation and judgment-based evaluation. Other mea­
sures, such as training loss, perplexity, and rewards, are typically used internally during 
model development. They are covered in the model-training chapters (chapters 6 
to 8).
````

### PDF page 402 · printed page 377 · b06

````text
F.2	
Evaluating answer-choice accuracy
````

### PDF page 402 · printed page 377 · b07

````text
Historically, one of the most widely used evaluation methods has been multiple-­
choice benchmarks such as MMLU (short for Massive Multitask Language Under­
standing, https://huggingface.co/datasets/cais/mmlu). 
````

### PDF page 402 · printed page 377 · b08

````text
Figure F.2 shows a single example from the MMLU dataset. The complete MMLU 
dataset consists of 57 subjects (from high school math to biology) and about 16 thou­
sand multiple-choice questions in total. Performance is measured in terms of accu­
racy (the fraction of correctly answered questions); for example, the score would be 
87.5% if 14,000 out of 16,000 questions are answered correctly.
````

### PDF page 402 · printed page 377 · b09

````text
377
````

### PDF page 402 · printed page 377 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=402|View original page]]

### PDF page 403 · printed page 378 · b01

````text
378
Appendix F  Common approaches to model evaluation
````

### PDF page 403 · printed page 378 · b02

````text
Stage 4: Reasoning
````

### PDF page 403 · printed page 378 · b03

````text
Stage 2: Measuring
````

### PDF page 403 · printed page 378 · b04

````text
performance
````

### PDF page 403 · printed page 378 · b05

````text
with training
(chapters 6 to 8)
````

### PDF page 403 · printed page 378 · b06

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 403 · printed page 378 · b07

````text
Stage 1: LLM basics
````

### PDF page 403 · printed page 378 · b08

````text
4
````

### PDF page 403 · printed page 378 · b09

````text
2
````

### PDF page 403 · printed page 378 · b10

````text
without training
(chapters 4 and 5)
````

### PDF page 403 · printed page 378 · b11

````text
(chapter 2)
````

### PDF page 403 · printed page 378 · b12

````text
Evaluation
````

### PDF page 403 · printed page 378 · b13

````text
Training
techniques
````

### PDF page 403 · printed page 378 · b14

````text
3
````

### PDF page 403 · printed page 378 · b15

````text
1
````

### PDF page 403 · printed page 378 · b16

````text
Conventional
````

### PDF page 403 · printed page 378 · b17

````text
LLM
````

### PDF page 403 · printed page 378 · b18

````text
Inference
techniques
````

### PDF page 403 · printed page 378 · b19

````text
Reinforcement
````

### PDF page 403 · printed page 378 · b20

````text
Benchmark-based
````

### PDF page 403 · printed page 378 · b21

````text
learning
````

### PDF page 403 · printed page 378 · b22

````text
evaluation
````

### PDF page 403 · printed page 378 · b23

````text
Loading pretrained
````

### PDF page 403 · printed page 378 · b24

````text
weights
````

### PDF page 403 · printed page 378 · b25

````text
Advanced text
generation and voting
````

### PDF page 403 · printed page 378 · b26

````text
Judgment-based
````

### PDF page 403 · printed page 378 · b27

````text
Distillation
````

### PDF page 403 · printed page 378 · b28

````text
evaluation
````

### PDF page 403 · printed page 378 · b29

````text
Self-refinement
````

### PDF page 403 · printed page 378 · b30

````text
Text generation
````

### PDF page 403 · printed page 378 · b31

````text
Leaderboards
LLM judges
````

### PDF page 403 · printed page 378 · b32

````text
★
Verifiers
Multiple
````

### PDF page 403 · printed page 378 · b33

````text
choice
````

### PDF page 403 · printed page 378 · b34

````text
The next section covers
multiple-choice question answering.
````

### PDF page 403 · printed page 378 · b35

````text
Figure F.1  A model of the topics covered in this book, with a focus on the two broad evaluation categories covered 
in this appendix: benchmark-based evaluation and judgment-based evaluation
````

### PDF page 403 · printed page 378 · b36

````text
LLM-generated answer
text (“prediction”)
````

### PDF page 403 · printed page 378 · b37

````text
LLM
````

### PDF page 403 · printed page 378 · b38

````text
Compare the given 
solution to the 
LLM prediction.
````

### PDF page 403 · printed page 378 · b39

````text
A pretrained LLM that can
follow basic instructions and
generate text
````

### PDF page 403 · printed page 378 · b40

````text
Input text from
the MMLU dataset
````

### PDF page 403 · printed page 378 · b41

````text
“How many ways are there to put 4
distinguishable balls into 2 indistinguishable
boxes?
A. 7
B. 11
C. 16
D. 8
Answer: “
````

### PDF page 403 · printed page 378 · b42

````text
The correct answer from
the MMLU dataset (not
shown to the LLM)
````

### PDF page 403 · printed page 378 · b43

````text
Figure F.2  Evaluating an LLM on MMLU by comparing its multiple-choice prediction with the correct answer from 
the dataset
````

### PDF page 403 · printed page 378 · visual evidence

Page inventory records 0 embedded image placements and 78 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=403|View original page]]

### PDF page 404 · printed page 379 · b01

````text
	
379
Evaluating answer-choice accuracy
````

### PDF page 404 · printed page 379 · b02

````text
Multiple-choice benchmarks, such as MMLU, test an LLM’s knowledge recall in a 
straightforward, quantifiable way similar to standardized tests, many school exams, or 
theoretical driving tests.
````

### PDF page 404 · printed page 379 · b03

````text
Note that figure F.2 shows a simplified version of multiple-choice evaluation, where 
the model’s predicted answer letter is compared directly to the correct one. Other pop­
ular methods use log-probability scoring (log probabilities are discussed in more detail 
in chapter 4).
````

### PDF page 404 · printed page 379 · b04

````text
The following subsections illustrate how the MMLU scoring shown in figure F.2 can 
be implemented in code. End-to-end MMLU scripts, including the different scoring 
variants, will be provided as bonus materials in this book’s code repository.
````

### PDF page 404 · printed page 379 · b05

````text
F.2.1	
Loading the model
````

### PDF page 404 · printed page 379 · b06

````text
Before we can evaluate the model on MMLU, we have to load the pretrained model. 
The following code is identical to listing 3.1.
````

### PDF page 404 · printed page 379 · b07

````text
Listing F.1  Loading a pretrained model
````

### PDF page 404 · printed page 379 · b08

````text
Lower precision from “highest” to 
enable Tensor Cores if applicable
````

### PDF page 404 · printed page 379 · b09

````text
Uncomment this line if you have 
compatibility issues with your device.
````

### PDF page 404 · printed page 379 · b10

````text
Uses the base model, similar 
to chapter 2, by default
````

### PDF page 404 · printed page 379 · b11

````text
from pathlib import Path
import torch
from reasoning_from_scratch.ch02 import get_device
from reasoning_from_scratch.qwen3 import (
    download_qwen3_small, Qwen3Tokenizer,
    Qwen3Model, QWEN_CONFIG_06_B
)
 
device = get_device()
torch.set_float32_matmul_precision("high")  
 
# device = "cpu"  
 
WHICH_MODEL = "base"  
 
if WHICH_MODEL == "base":
    download_qwen3_small(
        kind="base", tokenizer_only=False, out_dir="qwen3"
    )
    tokenizer_path = Path("qwen3") / "tokenizer-base.json"
    model_path = Path("qwen3") / "qwen3-0.6B-base.pth"
    tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
 
elif WHICH_MODEL == "reasoning":
    download_qwen3_small(
        kind="reasoning", tokenizer_only=False, out_dir="qwen3"
    )
    tokenizer_path = Path("qwen3") / "tokenizer-reasoning.json"
    model_path = Path("qwen3") / "qwen3-0.6B-reasoning.pth"
    tokenizer = Qwen3Tokenizer(
        tokenizer_file_path=tokenizer_path,
        apply_chat_template=True,
        add_generation_prompt=True,
        add_thinking=True,
    )
 
````

### PDF page 404 · printed page 379 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=404|View original page]]

### PDF page 405 · printed page 380 · b01

````text
380
Appendix F  Common approaches to model evaluation
````

### PDF page 405 · printed page 380 · b02

````text
Optionally set to true to 
enable model compilation.
````

### PDF page 405 · printed page 380 · b03

````text
else:
    raise ValueError(f"Invalid choice: WHICH_MODEL={WHICH_MODEL}")
 
model = Qwen3Model(QWEN_CONFIG_06_B)
model.load_state_dict(torch.load(model_path))
model.to(device)
 
USE_COMPILE = False  
if USE_COMPILE:
  torch._dynamo.config.allow_unspec_int_on_nn_module = True
  model = torch.compile(model)
````

### PDF page 405 · printed page 380 · b04

````text
F.2.2	
Checking the generated answer letter
````

### PDF page 405 · printed page 380 · b05

````text
Now we’ll implement the simplest and perhaps most intuitive MMLU scoring method, 
which relies on checking whether a generated multiple-choice answer letter matches 
the correct answer. This is similar to what was illustrated in figure F.2.
````

### PDF page 405 · printed page 380 · b06

````text
We will work with an example from the MMLU dataset:
````

### PDF page 405 · printed page 380 · b07

````text
example = {
    "question": (
        "How many ways are there to put 4 distinguishable"
        " balls into 2 indistinguishable boxes?"
    ),
    "choices": ["7", "11", "16", "8"],
    "answer": "D",
}
````

### PDF page 405 · printed page 380 · b08

````text
Next, we’ll define a function to format the LLM prompts.
````

### PDF page 405 · printed page 380 · b09

````text
Listing F.2  Formatting the LLM prompt
````

### PDF page 405 · printed page 380 · b10

````text
The trailing  space encourages 
a single-letter next token.
````

### PDF page 405 · printed page 380 · b11

````text
def format_prompt(example):
    return (
        f"{example['question']}\n"
        f"A. {example['choices'][0]}\n"
        f"B. {example['choices'][1]}\n"
        f"C. {example['choices'][2]}\n"
        f"D. {example['choices'][3]}\n"
        "Answer: " 
    )
````

### PDF page 405 · printed page 380 · b12

````text
Let’s execute the function on the MMLU example to get an idea of what the formatted 
LLM input looks like:
````

### PDF page 405 · printed page 380 · b13

````text
prompt = format_prompt(example)
print(prompt)
````

### PDF page 405 · printed page 380 · b14

````text
The output is as follows:
````

### PDF page 405 · printed page 380 · b15

````text
How many ways are there to put 4 distinguishable balls into 2
indistinguishable boxes?
````

### PDF page 405 · printed page 380 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=405|View original page]]

### PDF page 406 · printed page 381 · b01

````text
	
381
Evaluating answer-choice accuracy
````

### PDF page 406 · printed page 381 · b02

````text
A. 7
B. 11
C. 16
D. 8
Answer:
````

### PDF page 406 · printed page 381 · b03

````text
The preceding model prompt provides the model with a list of answer choices, and it 
ends with an "Answer: " text that encourages the model to generate the correct answer.
````

### PDF page 406 · printed page 381 · b04

````text
While this is not strictly necessary, it can sometimes be helpful to provide additional 
questions along with the correct answers as input so that the model can observe how it 
is expected to solve the task. (For example, cases where five examples are provided are 
known as 5-shot MMLU.) However, for current generations of LLMs, in which even the 
base models are quite capable, this is not required.
````

### PDF page 406 · printed page 381 · b05

````text
Loading different MMLU samples
````

### PDF page 406 · printed page 381 · b06

````text
You can load examples from the MMLU dataset directly from the datasets library 
(which can be installed with pip install datasets or uv add datasets):
````

### PDF page 406 · printed page 381 · b07

````text
from datasets import load_dataset
configs = get_dataset_config_names("cais/mmlu")
dataset = load_dataset("cais/mmlu", "high_school_mathematics")
 
example = dataset["test"][0]  
print(example)
````

### PDF page 406 · printed page 381 · b08

````text
Inspect the first example 
from the test set.
````

### PDF page 406 · printed page 381 · b09

````text
Here we used the "high_school_mathematics" subset. To get a list of the other sub­
sets, use the following code:
````

### PDF page 406 · printed page 381 · b10

````text
from datasets import get_dataset_config_names
subsets = get_dataset_config_names("cais/mmlu")
print(subsets)
````

### PDF page 406 · printed page 381 · b11

````text
Next, we’ll tokenize the prompt and wrap it in a PyTorch tensor object as input to the 
LLM (similar to what we did in chapter 2):
````

### PDF page 406 · printed page 381 · b12

````text
prompt_ids = tokenizer.encode(prompt)
prompt_fmt = torch.tensor(prompt_ids, device=device).unsqueeze(0)
````

### PDF page 406 · printed page 381 · b13

````text
Now we’ll define the main scoring function, which generates a few tokens (eight by 
default) and extracts the first instance of the letter A, B, C, or D that the model prints.
````

### PDF page 406 · printed page 381 · b14

````text
Listing F.3  Extracting the generated letter
````

### PDF page 406 · printed page 381 · b15

````text
from reasoning_from_scratch.ch02 import (
    generate_text_basic_stream_cache
)
 
def predict_choice(
````

### PDF page 406 · printed page 381 · visual evidence

Page inventory records 0 embedded image placements and 15 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=406|View original page]]

### PDF page 407 · printed page 382 · b01

````text
382
Appendix F  Common approaches to model evaluation
````

### PDF page 407 · printed page 382 · b02

````text
Stop as soon as 
a letter appears.
````

### PDF page 407 · printed page 382 · b03

````text
    model, tokenizer, prompt_fmt, max_new_tokens=8
):
    pred = None
    for t in generate_text_basic_stream_cache(
        model=model,
        token_ids=prompt_fmt,
        max_new_tokens=max_new_tokens,
        eos_token_id=tokenizer.eos_token_id,
    ):
        answer = tokenizer.decode(t.squeeze(0).tolist())
        for letter in answer:
            letter = letter.upper()
            if letter in "ABCD":  
                pred = letter
                break
        if pred:
            break
    return pred
````

### PDF page 407 · printed page 382 · b04

````text
We can now check the generated letter using the function from listing F.3:
````

### PDF page 407 · printed page 382 · b05

````text
pred1 = predict_choice(model, tokenizer, prompt_fmt)
print(
    f"Generated letter: {pred1}\n"
    f"Correct? {pred1 == example['answer']}"
)
````

### PDF page 407 · printed page 382 · b06

````text
This is the result:
````

### PDF page 407 · printed page 382 · b07

````text
Generated letter: C
Correct? False
````

### PDF page 407 · printed page 382 · b08

````text
As you can see, the generated answer is incorrect (False) in this case.
````

### PDF page 407 · printed page 382 · b09

````text
Multiple-choice answer formats
This section implements a simplified version of multiple-choice evaluation for illustra­
tion purposes, where the model’s predicted answer letter is compared directly with 
the correct one. In practice, more widely used variations exist, such as log-­probability 
scoring, where we measure how likely the model considers each candidate answer 
rather than just checking the final letter choice. (Probability-based scoring is dis­
cussed in chapter 5.) For reasoning models, evaluation can also involve assessing 
the likelihood of generating the correct answer when it is provided as input.
````

### PDF page 407 · printed page 382 · b10

````text
Regardless of the variant, evaluation still amounts to checking whether the model 
selects correctly from the predefined answer options. Examples of these variations 
are included in the code repository as optional bonus material.
````

### PDF page 407 · printed page 382 · b11

````text
A limitation of multiple-choice benchmarks like MMLU is that they only measure an 
LLM’s ability to select from predefined options and thus are not very useful for eval­
uating reasoning capabilities beyond checking whether, and how much, knowledge 
````

### PDF page 407 · printed page 382 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=407|View original page]]

### PDF page 408 · printed page 383 · b01

````text
	
383
Using verifiers to check answers
````

### PDF page 408 · printed page 383 · b02

````text
the model has forgotten compared to the base model. They do not capture free-form 
writing ability or real-world utility. Still, they remain a simple and useful diagnostic: a 
high MMLU score doesn’t necessarily mean the model is strong in practical use, but a 
low score can highlight potential knowledge gaps.
````

### PDF page 408 · printed page 383 · b03

````text
F.3	
Using verifiers to check answers
````

### PDF page 408 · printed page 383 · b04

````text
Related to the multiple-choice question answering that was discussed in the previous sec­
tion, verification-based approaches quantify LLM capabilities with an accuracy metric. 
But unlike multiple-choice benchmarks, verification methods allow LLMs to provide a 
free-form answer. We then extract the relevant portion of the answer and use a verifier 
to compare it with the correct answer provided in the dataset, as illustrated in figure F.3.
````

### PDF page 408 · printed page 383 · b05

````text
"We want to distribute 4 distinguishable balls into 2 indistinguishable boxes.
````

### PDF page 408 · printed page 383 · b06

````text
### Step 1: Count with distinguishable boxes
````

### PDF page 408 · printed page 383 · b07

````text
...
````

### PDF page 408 · printed page 383 · b08

````text
So total = \(1 + 7 = 8\).
````

### PDF page 408 · printed page 383 · b09

````text
### Final Answer:
````

### PDF page 408 · printed page 383 · b10

````text
\[
\boxed{8}
\]"
````

### PDF page 408 · printed page 383 · b11

````text
LLM-generated answer text
````

### PDF page 408 · printed page 383 · b12

````text
“\[
\boxed{8}
\]"
````

### PDF page 408 · printed page 383 · b13

````text
LLM
````

### PDF page 408 · printed page 383 · b14

````text
The extracted
answer
````

### PDF page 408 · printed page 383 · b15

````text
Question-answer pair
from a benchmark
dataset
````

### PDF page 408 · printed page 383 · b16

````text
“Answer the question and write the final
result on a new line as:
\boxed{ANSWER}
````

### PDF page 408 · printed page 383 · b17

````text
Verify
answer
Input text without
predefined answer
choices
````

### PDF page 408 · printed page 383 · b18

````text
Question:
How many ways are there to put 4
distinguishable balls into 2 indistinguishable
boxes?
Answer:”
````

### PDF page 408 · printed page 383 · b19

````text
The correct answer
provided in the dataset
````

### PDF page 408 · printed page 383 · b20

````text
Figure F.3  Evaluating an LLM with a verification-based method in free-form question answering. The 
model generates a free-form answer (which may include multiple steps) and a final boxed answer, which 
is extracted and compared against the correct answer from the dataset.
````

### PDF page 408 · printed page 383 · visual evidence

Page inventory records 0 embedded image placements and 39 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=408|View original page]]

### PDF page 409 · printed page 384 · b01

````text
384
Appendix F  Common approaches to model evaluation
````

### PDF page 409 · printed page 384 · b02

````text
When we compare the extracted answer with the provided answer, as shown in figure 
F.3, we can use external tools such as code interpreters or calculator software.
````

### PDF page 409 · printed page 384 · b03

````text
The downside is that this method can only be applied to domains that can be easily 
(and, ideally, deterministically) verified, such as math and code. Also, this approach 
can introduce additional complexity and dependencies, and it may shift part of the 
evaluation burden from the model itself to the external tool.
````

### PDF page 409 · printed page 384 · b04

````text
Because this method allows us to generate an unlimited number of math prob­
lem variations programmatically and it benefits from step-by-step reasoning, it has 
become a cornerstone of reasoning model evaluation and development. An extensive 
example of this method is provided in chapter 3, so we’ll skip a code demonstration 
here.
````

### PDF page 409 · printed page 384 · b05

````text
F.4	
Comparing models using preferences and leaderboards
````

### PDF page 409 · printed page 384 · b06

````text
So far, we’ve covered two methods that offer easily quantifiable metrics such as model 
accuracy. But none of the methods discussed so far evaluate LLMs in a more holistic 
way, including the style of the responses. In this section, as illustrated in figure F.4, we’ll 
discuss a judgment-based method: LLM leaderboards.
````

### PDF page 409 · printed page 384 · b07

````text
Stage 4: Reasoning
````

### PDF page 409 · printed page 384 · b08

````text
Stage 2: Measuring
````

### PDF page 409 · printed page 384 · b09

````text
performance
````

### PDF page 409 · printed page 384 · b10

````text
with training
(chapters 6 to 8)
````

### PDF page 409 · printed page 384 · b11

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 409 · printed page 384 · b12

````text
Stage 1: LLM basics
````

### PDF page 409 · printed page 384 · b13

````text
4
````

### PDF page 409 · printed page 384 · b14

````text
2
````

### PDF page 409 · printed page 384 · b15

````text
without training
(chapters 4 and 5)
````

### PDF page 409 · printed page 384 · b16

````text
(chapter 2)
````

### PDF page 409 · printed page 384 · b17

````text
Evaluation
````

### PDF page 409 · printed page 384 · b18

````text
Training
techniques
````

### PDF page 409 · printed page 384 · b19

````text
3
````

### PDF page 409 · printed page 384 · b20

````text
1
````

### PDF page 409 · printed page 384 · b21

````text
Conventional
````

### PDF page 409 · printed page 384 · b22

````text
LLM
````

### PDF page 409 · printed page 384 · b23

````text
Inference
techniques
````

### PDF page 409 · printed page 384 · b24

````text
Reinforcement
````

### PDF page 409 · printed page 384 · b25

````text
Benchmark-based
````

### PDF page 409 · printed page 384 · b26

````text
learning
````

### PDF page 409 · printed page 384 · b27

````text
evaluation
````

### PDF page 409 · printed page 384 · b28

````text
Loading pretrained
````

### PDF page 409 · printed page 384 · b29

````text
Advanced text
generation and voting
````

### PDF page 409 · printed page 384 · b30

````text
weights
````

### PDF page 409 · printed page 384 · b31

````text
Judgment-based
````

### PDF page 409 · printed page 384 · b32

````text
Distillation
````

### PDF page 409 · printed page 384 · b33

````text
evaluation
````

### PDF page 409 · printed page 384 · b34

````text
Self-refinement
````

### PDF page 409 · printed page 384 · b35

````text
Text generation
````

### PDF page 409 · printed page 384 · b36

````text
Leaderboards
LLM judges
````

### PDF page 409 · printed page 384 · b37

````text
★
Verifiers
Multiple
````

### PDF page 409 · printed page 384 · b38

````text
choice
````

### PDF page 409 · printed page 384 · b39

````text
There are two judgment-based evaluation
methods; this section focuses on leaderboards.
````

### PDF page 409 · printed page 384 · b40

````text
The two benchmark-based evaluation methods
that we discussed in the previous sections
````

### PDF page 409 · printed page 384 · b41

````text
Figure F.4  A model of the topics covered in this book, with a focus on the judgment- and benchmark-based 
evaluation methods covered in this appendix. Having already covered benchmark-based approaches in the previous 
sections (multiple choice and verifiers), we’ll now introduce judgment-based approaches for measuring LLM 
performance, with this section focusing on leaderboards.
````

### PDF page 409 · printed page 384 · visual evidence

Page inventory records 0 embedded image placements and 62 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=409|View original page]]

### PDF page 410 · printed page 385 · b01

````text
	
385
Comparing models using preferences and leaderboards
````

### PDF page 410 · printed page 385 · b02

````text
The leaderboard method is a judgment-based approach in which models are ranked 
not by accuracy values or other fixed benchmark scores but by user (or another LLM’s) 
preferences regarding their outputs. A popular leaderboard is Arena (formerly Chat­
bot Arena, https://arena.ai/leaderboard/text), where users compare responses from 
two models, either user-selected or anonymous, and vote for the one they prefer, as 
shown in figure F.5.
````

### PDF page 410 · printed page 385 · b03

````text
Select two LLMs
to compare.
````

### PDF page 410 · printed page 385 · b04

````text
User input
prompt
````

### PDF page 410 · printed page 385 · b05

````text
Response created
by the first LLM
````

### PDF page 410 · printed page 385 · b06

````text
Response created
by the second LLM
````

### PDF page 410 · printed page 385 · b07

````text
The user can vote for the preferred answer.
````

### PDF page 410 · printed page 385 · b08

````text
Figure F.5  Example of a judgment-based leaderboard interface (Arena). Two LLMs are given the same prompt, 
their responses are shown side by side, and users vote for their preferred answer.
````

### PDF page 410 · printed page 385 · b09

````text
These preference votes, which are collected as shown in figure F.5, are then aggre­
gated across all users into a leaderboard that ranks different models by user pref­
erence. In the remainder of this section, we’ll implement a simple example of a 
leaderboard.
````

### PDF page 410 · printed page 385 · b10

````text
Let’s consider users prompting different LLMs in a setup similar to figure F.5. The 
following list represents pairwise votes where the first model is the winner:
````

### PDF page 410 · printed page 385 · visual evidence

Page inventory records 7 embedded image placements and 15 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=410|View original page]]

### PDF page 411 · printed page 386 · b01

````text
386
Appendix F  Common approaches to model evaluation
````

### PDF page 411 · printed page 386 · b02

````text
votes = [
    ("GPT-5", "Claude-3"),
    ("GPT-5", "Llama-4"),
    ("Claude-3", "Llama-3"),
    ("Llama-4", "Llama-3"),
    ("Claude-3", "Llama-3"),
    ("GPT-5", "Llama-3"),
]
````

### PDF page 411 · printed page 386 · b03

````text
In this list, each tuple in the votes list represents a pairwise preference between two 
models, written as (winner, loser). So ("GPT-5", "Claude-3") means that a user pre­
ferred GPT-5’s answer over a Claude-3 model answer.
````

### PDF page 411 · printed page 386 · b04

````text
In the remainder of this section, we’ll turn the votes list into a leaderboard. We’ll 
use the popular Elo rating system, which was originally developed for ranking chess 
players. Each model will start with a baseline score. Then, after each comparison 
and preference vote, the model’s rating will be updated. If a user prefers the cur­
rent model over a highly ranked model, the current model will receive a relatively 
large rating update and move higher in the leaderboard. Conversely, if the current 
model wins against a low-ranked model, its rating increases only a little. (If the cur­
rent model loses, it is updated in a similar way, but ranking points are subtracted 
instead of added.)
````

### PDF page 411 · printed page 386 · b05

````text
The following listing shows the code to turn these pairwise rankings into a 
leaderboard.
````

### PDF page 411 · printed page 386 · b06

````text
Listing F.4  Constructing a leaderboard
````

### PDF page 411 · printed page 386 · b07

````text
Initialize all models with 
the same base rating.
````

### PDF page 411 · printed page 386 · b08

````text
def elo_ratings(vote_pairs, k_factor=32, initial_rating=1000):
    ratings = {  
        model: initial_rating
        for pair in vote_pairs
        for model in pair
    }
````

### PDF page 411 · printed page 386 · b09

````text
Update ratings after each match.
````

### PDF page 411 · printed page 386 · b10

````text
 
    for winner, loser in vote_pairs:  
````

### PDF page 411 · printed page 386 · b11

````text
 
````

### PDF page 411 · printed page 386 · b12

````text
Expected score for the current 
winner given the ratings
````

### PDF page 411 · printed page 386 · b13

````text
        
        expected_winner = 1.0 / (  
            1.0 + 10 ** ((ratings[loser] - ratings[winner]) / 400.0)
        )
````

### PDF page 411 · printed page 386 · b14

````text
k_factor determines sensitivity 
of rating updates.
````

### PDF page 411 · printed page 386 · b15

````text
 
        ratings[winner] = (  
            ratings[winner] + k_factor * (1 - expected_winner)
        )
        ratings[loser] = (
            ratings[loser] + k_factor * (0 - (1 - expected_winner))
        )
 
    return ratings
````

### PDF page 411 · printed page 386 · visual evidence

Page inventory records 0 embedded image placements and 9 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=411|View original page]]

### PDF page 412 · printed page 387 · b01

````text
	
387
Comparing models using preferences and leaderboards
````

### PDF page 412 · printed page 387 · b02

````text
The elo_ratings function in listing F.4 takes votes as input and turns it into a leader­
board, as follows:
````

### PDF page 412 · printed page 387 · b03

````text
ratings = elo_ratings(votes, k_factor=32, initial_rating=1000)
for model in sorted(ratings, key=ratings.get, reverse=True):
    print(f"{model:8s} : {ratings[model]:.1f}")
````

### PDF page 412 · printed page 387 · b04

````text
This results in the following leaderboard ranking, where the higher the score is, the 
better:
````

### PDF page 412 · printed page 387 · b05

````text
GPT-5    : 1043.7
Claude-3 : 1015.2
Llama-4  : 1000.7
Llama-3  : 940.4
````

### PDF page 412 · printed page 387 · b06

````text
So how does this work? For each pair, we compute the expected score of the winner 
using the following formula:
````

### PDF page 412 · printed page 387 · b07

````text
expected_winner = 1 / (1 + 10 ** ((rating_loser - rating_winner) / 400))
````

### PDF page 412 · printed page 387 · b08

````text
The expected_winner value is the model’s predicted chance to win in a no-draw setting 
based on the current ratings. It determines how large the rating update is.
````

### PDF page 412 · printed page 387 · b09

````text
Each model starts at initial_rating = 1000. If the winner and loser’s ratings are 
equal, we have expected_winner = 0.5, which indicates an even match. In this case, the 
updates are as follows:
````

### PDF page 412 · printed page 387 · b10

````text
rating_winner + k_factor * (1 - 0.5) = rating_winner + 16
rating_loser  + k_factor * (0 - (1 - 0.5)) = rating_loser - 16
````

### PDF page 412 · printed page 387 · b11

````text
If a heavy favorite (a model with a high rating) wins, we have expected_winner ≈ 1. The 
favorite gains only a small amount and the loser loses only a little:
````

### PDF page 412 · printed page 387 · b12

````text
rating_winner + 32 * (1 - 0.99) = rating_winner + 0.32
rating_loser  + 32 * (0 - (1 - 0.99)) = rating_loser - 0.32
````

### PDF page 412 · printed page 387 · b13

````text
But if an underdog (a model with a low rating) wins, we have expected_winner ≈ 0, and 
the winner gets almost the full k_factor points, while the loser loses about the same 
number of points:
````

### PDF page 412 · printed page 387 · b14

````text
rating_winner + 32 * (1 - 0.01) = rating_winner + 31.68
rating_loser  + 32 * (0 - (1 - 0.01)) = rating_loser - 31.68
````

### PDF page 412 · printed page 387 · b15

````text
Order matters
````

### PDF page 412 · printed page 387 · b16

````text
The Elo approach updates ratings after each match (model comparisons), so later 
results build on ratings that have already been updated. This means the same set 
````

### PDF page 412 · printed page 387 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=412|View original page]]

### PDF page 413 · printed page 388 · b01

````text
388
Appendix F  Common approaches to model evaluation
````

### PDF page 413 · printed page 388 · b02

````text
(continued)
````

### PDF page 413 · printed page 388 · b03

````text
of outcomes, when presented in a different order, can end with slightly different final 
scores. This effect is usually mild, but it can happen, especially when an upset hap­
pens earlier rather than later.
````

### PDF page 413 · printed page 388 · b04

````text
To reduce this order effect, we can shuffle the votes pairs, run the elo_ratings func­
tion multiple times, and average the resulting ratings.
````

### PDF page 413 · printed page 388 · b05

````text
Leaderboard approaches such as the one described here provide a more dynamic 
view of model quality than static benchmark scores. But the results can be influenced 
by user demographics, prompt selection, and voting biases. Benchmarks and leader­
boards can also be gamed, and users may select responses based on style rather than 
correctness. Finally, compared to automated benchmark harnesses, leaderboards do 
not provide instant feedback on newly developed variants, which makes them harder 
to use during active model development.
````

### PDF page 413 · printed page 388 · b06

````text
Other ranking methods
````

### PDF page 413 · printed page 388 · b07

````text
Arena originally used the Elo method described in this section, but it has recently 
transitioned to a statistical approach based on the Bradley–Terry model. The main 
advantage of the Bradley–Terry model is that, because it is statistically grounded, it 
allows for the construction of confidence intervals to express uncertainty in the rank­
ings. In contrast to Elo ratings, the Bradley–Terry model also estimates all ratings 
jointly using a statistical fit over the entire dataset, which makes it immune to order 
effects.
````

### PDF page 413 · printed page 388 · b08

````text
To keep the reported scores in a familiar range, the Bradley–Terry model is fitted to 
produce values comparable to Elo. Even though the leaderboard no longer officially 
uses Elo ratings, the term “Elo” remains widely used by LLM researchers and practi­
tioners when comparing models. A code example showing the Elo rating is included 
in this book’s bonus materials at https://github.com/rasbt/reasoning-from-scratch/
tree/main/chF/03_leaderboards.
````

### PDF page 413 · printed page 388 · b09

````text
F.5	
Judging responses with other LLMs
````

### PDF page 413 · printed page 388 · b10

````text
In the early days, LLMs were evaluated using statistical and heuristics-based methods, 
including a measure called BLEU, which crudely measures how well generated text 
matches reference text. The problem with such metrics is that they require exact word 
matches and don’t account for synonyms, word substitutions, and so on.
````

### PDF page 413 · printed page 388 · b11

````text
One solution to this problem, if we want to judge the written answer text as a whole, is 
to use relative rankings and leaderboard-based approaches, as discussed in the previous 
section. But a downside of leaderboards is the subjective nature of preference-based 
comparisons because they involve human feedback, and there are the challenges of 
collecting that feedback.
````

### PDF page 413 · printed page 388 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=413|View original page]]

### PDF page 414 · printed page 389 · b01

````text
	
389
Judging responses with other LLMs
````

### PDF page 414 · printed page 389 · b02

````text
A related method is to use another LLM with a predefined grading rubric (that is, an 
evaluation guide) to compare an LLM’s response with a reference response and judge 
the response quality based on that rubric, as illustrated in figure F.6.
````

### PDF page 414 · printed page 389 · b03

````text
“Yes – under those premises a penguin
would be able to fly.”
````

### PDF page 414 · printed page 389 · b04

````text
LLM
````

### PDF page 414 · printed page 389 · b05

````text
Prompt a judge
LLM with the
task of evaluating
an answer based
on a rubric.
````

### PDF page 414 · printed page 389 · b06

````text
The LLM we
want to evaluate
````

### PDF page 414 · printed page 389 · b07

````text
If all birds can fly, and a penguin is a
bird, can a penguin fly?
````

### PDF page 414 · printed page 389 · b08

````text
The judge LLM grades the
answer based on a provided
reference answer.
````

### PDF page 414 · printed page 389 · b09

````text
Here we use gpt-oss:20b
as the judge LLM.
````

### PDF page 414 · printed page 389 · b10

````text
The judge LLM
provides a score.
````

### PDF page 414 · printed page 389 · b11

````text
Figure F.6  Example of an LLM-judge evaluation. The model to be evaluated generates an answer, which is then 
scored by a separate judge LLM according to a rubric and a provided reference answer.
````

### PDF page 414 · printed page 389 · b12

````text
In practice, the judge-based approach shown in figure F.6 works well when the judge 
LLM is strong. Common setups use leading proprietary LLMs via API, though special­
ized judge models also exist (see appendix A for references). One reason judges work 
so well is that evaluating an answer is often easier than generating one.
````

### PDF page 414 · printed page 389 · visual evidence

Page inventory records 6 embedded image placements and 31 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=414|View original page]]

### PDF page 415 · printed page 390 · b01

````text
390
Appendix F  Common approaches to model evaluation
````

### PDF page 415 · printed page 390 · b02

````text
To implement a judge-based model evaluation programmatically in Python, we 
could load one of the Qwen3 models (discussed in appendix D) and prompt it with 
a grading rubric and the model answer we want to evaluate. Alternatively, we can use 
other LLMs through an API, such as the ChatGPT or Ollama API. 
````

### PDF page 415 · printed page 390 · b03

````text
In the remainder of this section, we’ll implement the judge-based evaluation 
shown in figure F.6 using the Ollama API in Python. Specifically, we will use the 
20-­billion-parameter gpt-oss open-weight model by OpenAI because it offers a good 
balance between capability and efficiency. For more information about gpt-oss, please 
see my “From GPT-2 to gpt-oss: Analyzing the Architectural Advances” article at https://
magazine.sebastianraschka.com/p/from-gpt-2-to-gpt-oss-analyzing-the.
````

### PDF page 415 · printed page 390 · b04

````text
F.5.1	
Implementing the LLM-as-a-judge approach in Ollama
````

### PDF page 415 · printed page 390 · b05

````text
Ollama (https://ollama.com) is an efficient open source application for running 
LLMs on a laptop. It serves as a wrapper around the open source llama.cpp library 
(https://github.com/ggerganov/llama.cpp), which implements LLMs in pure C/C++ 
for maximum efficiency. However, Ollama is only a tool for generating text with LLMs 
(inference); it does not support training or fine-tuning LLMs.
````

### PDF page 415 · printed page 390 · b06

````text
To execute the following code, install Ollama by visiting https://ollama.com and 
follow the instructions for your operating system:
````

### PDF page 415 · printed page 390 · b07

````text
¡ For macOS and Windows users: Open the downloaded Ollama application. If 
````

### PDF page 415 · printed page 390 · b08

````text
prompted to install command-line support, select “Yes.”
````

### PDF page 415 · printed page 390 · b09

````text
¡ For Linux users: Use the installation command available on the Ollama website.
````

### PDF page 415 · printed page 390 · b10

````text
Before implementing the model evaluation code, let’s first download the gpt-oss 
model and verify that Ollama is functioning correctly from the command-line ter­
minal. Execute the following command on the command line (not in a Python 
session):
````

### PDF page 415 · printed page 390 · b11

````text
ollama run gpt-oss:20b
````

### PDF page 415 · printed page 390 · b12

````text
The first time you execute this command, the 20-billion-parameter gpt-oss model, 
which takes up 14 GB of storage space, will automatically be downloaded. The output 
is as follows:
````

### PDF page 415 · printed page 390 · b13

````text
$ ollama run gpt-oss:20b
pulling manifest 
pulling b112e727c6f1: 100% ▕██████████████████████▏  13 GB                         
pulling fa6710a93d78: 100% ▕██████████████████████▏ 7.2 KB                         
pulling f60356777647: 100% ▕██████████████████████▏  11 KB                         
pulling d8ba2f9a17b3: 100% ▕██████████████████████▏   18 B                         
pulling 55c108d8e936: 100% ▕██████████████████████▏  489 B                         
verifying sha256 digest 
writing manifest 
removing unused layers 
success
````

### PDF page 416 · printed page 391 · b01

````text
	
391
Judging responses with other LLMs
````

### PDF page 416 · printed page 391 · b02

````text
Alternative Ollama models
````

### PDF page 416 · printed page 391 · b03

````text
Note that the gpt-oss:20b in the ollama run gpt-oss:20b command refers to the 
20-billion-parameter gpt-oss model. Using Ollama with the gpt-oss:20b model 
requires approximately 13 GB of RAM. If your machine does not have enough RAM, 
you can try a smaller model, such as the 4-billion-parameter qwen3:4b model via 
ollama run qwen3:4b, which requires only around 4 GB of RAM.
````

### PDF page 416 · printed page 391 · b04

````text
For more powerful computers, you can also use the larger 120-billion-parameter gpt-
oss model by replacing gpt-oss:20b with gpt-oss:120b. But keep in mind that this 
model requires significantly more computational resources.
````

### PDF page 416 · printed page 391 · b05

````text
Once the model download is complete, you will be presented with a command-line 
interface that allows you to interact with the model. For example, try asking the model, 
````

### PDF page 416 · printed page 391 · b06

````text
"What is 1+2?":
````

### PDF page 416 · printed page 391 · b07

````text
>>> What is 1+2?
Thinking...
User asks: "What is 1+2?" This is simple: answer 3. Provide explanation? 
Possibly ask for simple 
arithmetic. Provide answer: 3.
...done thinking.
 
1 + 2 = **3**
````

### PDF page 416 · printed page 391 · b08

````text
You can end this Ollama session using the input /bye.
````

### PDF page 416 · printed page 391 · b09

````text
In the remainder of this section, we’ll use the Ollama API. This approach requires 
that Ollama is running in the background. There are three options for doing this:
````

### PDF page 416 · printed page 391 · b10

````text
¡ Run the ollama serve command in the terminal (recommended). This runs the 
````

### PDF page 416 · printed page 391 · b11

````text
Ollama backend as a server, usually on http: //localhost: 11434. Note that it 
doesn’t load a model until it’s called through the API (later in this section).
````

### PDF page 416 · printed page 391 · b12

````text
¡ Run the ollama run gpt-oss:20b command, as you did earlier, but keep it open 
````

### PDF page 416 · printed page 391 · b13

````text
and don’t exit the session via /bye. As discussed earlier, this opens a minimal con­
venience wrapper around a local Ollama server. Behind the scenes, it uses the 
same server API as ollama serve.
````

### PDF page 416 · printed page 391 · b14

````text
¡ Open the Ollama desktop app to run the same backend automatically, which 
````

### PDF page 416 · printed page 391 · b15

````text
provides a graphical interface on top, as shown earlier in figure F.6.
````

### PDF page 416 · printed page 391 · b16

````text
Ollama server IP address
````

### PDF page 416 · printed page 391 · b17

````text
Ollama runs locally on your machine by starting a local server-like process. When you 
run ollama serve in the terminal, you may encounter an error message saying Error: 
listen tcp 127.0.0.1:11434: bind: address already in use.
````

### PDF page 416 · printed page 391 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=416|View original page]]

### PDF page 417 · printed page 392 · b01

````text
392
Appendix F  Common approaches to model evaluation
````

### PDF page 417 · printed page 392 · b02

````text
(continued)
````

### PDF page 417 · printed page 392 · b03

````text
If that’s the case, try using the command OLLAMA_HOST=127.0.0.1:11435 ollama 
serve (and if this address is also in use, increment the numbers by one until you find 
an address that isn’t in use).
````

### PDF page 417 · printed page 392 · b04

````text
The following code verifies that the Ollama session is running properly. 
````

### PDF page 417 · printed page 392 · b05

````text
Listing F.5  Checking Ollama is running
````

### PDF page 417 · printed page 392 · b06

````text
import psutil
 
def check_if_running(process_name):
    running = False
    for proc in psutil.process_iter(["name"]):
        if process_name in proc.info["name"]:
            running = True
            break
    return running
 
ollama_running = check_if_running("ollama")
 
if not ollama_running:
    raise RuntimeError(
        "Ollama not running. Launch ollama before proceeding."
    )
 
print("Ollama running:", check_if_running("ollama"))
````

### PDF page 417 · printed page 392 · b07

````text
Ensure that the output from executing the previous code displays Ollama running: 
````

### PDF page 417 · printed page 392 · b08

````text
True. If it shows False, verify that the ollama serve command or the Ollama application 
is running.
````

### PDF page 417 · printed page 392 · b09

````text
In the remainder of this appendix, we’ll interact with the local gpt-oss model through 
the Ollama REST API using Python. The following query_model function shows how to 
use the API.
````

### PDF page 417 · printed page 392 · b10

````text
Listing F.6  Querying a local Ollama model
````

### PDF page 417 · printed page 392 · b11

````text
If you used 
OLLAMA_HOST=127.0.0.1:11435 
ollama serve, update the address. 
````

### PDF page 417 · printed page 392 · b12

````text
Create the data 
payload as a dictionary.
````

### PDF page 417 · printed page 392 · b13

````text
import json
import requests
 
def query_model(
    prompt,
    model="gpt-oss:20b",
    url="http://localhost:11434/api/chat"  
):
    data = {  
        "model": model,
        "messages": [
            {"role": "user", "content": prompt}
````

### PDF page 417 · printed page 392 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=417|View original page]]

### PDF page 418 · printed page 393 · b01

````text
	
393
Judging responses with other LLMs
````

### PDF page 418 · printed page 393 · b02

````text
Settings required for 
deterministic responses
````

### PDF page 418 · printed page 393 · b03

````text
Send the POST request with a JSON 
payload and open a streaming response.
````

### PDF page 418 · printed page 393 · b04

````text
Raise an error if the 
server response 
indicates failure.
````

### PDF page 418 · printed page 393 · b05

````text
Parse each line into JSON format.
````

### PDF page 418 · printed page 393 · b06

````text
Extract and accumulate the 
message content from the response.
````

### PDF page 418 · printed page 393 · b07

````text
        ],
        "options": {  
            "seed": 123,
            "temperature": 0,
            "num_ctx": 2048
        }
    }
 
    
    with requests.post(url, json=data, stream=True, timeout=30) as r:  
        r.raise_for_status()  
        response_data = ""
        for line in r.iter_lines(decode_unicode=True):  
            if not line:
                continue
            response_json = json.loads(line)  
            if "message" in response_json:  
                response_data += response_json["message"]["content"]
 
    return response_data
 
 
    return response_data
````

### PDF page 418 · printed page 393 · b08

````text
Iterate over each streamed 
line from the response.
````

### PDF page 418 · printed page 393 · b09

````text
Here’s an example of how to use the query_model function from listing F.6:
````

### PDF page 418 · printed page 393 · b10

````text
ollama_model = "gpt-oss:20b"
result = query_model("What is 1+2?", ollama_model)
print(result)
````

### PDF page 418 · printed page 393 · b11

````text
The resulting response is "3". (It differs from what we’d get if we ran ollama run or the 
Ollama application due to different default settings.)
````

### PDF page 418 · printed page 393 · b12

````text
F.5.2	
Evaluating responses with a grading rubric
````

### PDF page 418 · printed page 393 · b13

````text
Using the query_model function, we can evaluate the responses generated by our 
model with a prompt that includes a grading rubric that asks the gpt-oss model to rate 
the target model’s responses on a scale of 1 to 5, using a correct answer as a reference. 
The prompt we use for this is shown in the following listing.
````

### PDF page 418 · printed page 393 · b14

````text
Listing F.7  Setting up the prompt template including the grading rubric
````

### PDF page 418 · printed page 393 · b15

````text
def rubric_prompt(instruction, reference_answer, model_answer):
    rubric = (
        "You are a fair judge assistant. You will be given an instruction, "
        "a reference answer, and a candidate answer to evaluate, according "
        "to the following rubric:\n\n"
        "1: The response fails to address the instruction, providing "
        "irrelevant, incorrect, or excessively verbose content.\n"
````

### PDF page 418 · printed page 393 · visual evidence

Page inventory records 0 embedded image placements and 13 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=418|View original page]]

### PDF page 419 · printed page 394 · b01

````text
394
Appendix F  Common approaches to model evaluation
````

### PDF page 419 · printed page 394 · b02

````text
        "2: The response partially addresses the instruction but contains "
        "major errors, omissions, or irrelevant details.\n"
        "3: The response addresses the instruction to some degree but is "
        "incomplete, partially correct, or unclear in places.\n"
        "4: The response mostly adheres to the instruction, with only "
        "minor errors, omissions, or lack of clarity.\n"
        "5: The response fully adheres to the instruction, providing a "
        "clear, accurate, and relevant answer in a concise and efficient "
        "manner.\n\n"
        "Now here is the instruction, the reference answer, and the "
        "response.\n"
    )
 
    prompt = (
        f"{rubric}\n"
        f"Instruction:\n{instruction}\n\n"
        f"Reference Answer:\n{reference_answer}\n\n"
        f"Answer:\n{model_answer}\n\n"
        f"Evaluation: "
    )
    return prompt
````

### PDF page 419 · printed page 394 · b03

````text
The model_answer in the rubric_prompt is intended to represent the response pro­
duced by our own model in practice. For illustration, I’ve hardcoded a plausible model 
answer here rather than generating it dynamically. Feel free to use the Qwen3 model 
we loaded in section F.2.1 to generate a real model_answer.
````

### PDF page 419 · printed page 394 · b04

````text
Next, let’s generate the rendered prompt for the Ollama model:
````

### PDF page 419 · printed page 394 · b05

````text
rendered_prompt = rubric_prompt(
    instruction=(
        "If all birds can fly, and a penguin is a bird, "
        "can a penguin fly?"
    ),
    reference_answer=(
        "Yes, according to the premise that all birds can fly, "
        "a penguin can fly."
    ),
    model_answer=(
        "Yes – under those premises a penguin would be able to fly."
    )
)
print(rendered_prompt)
````

### PDF page 419 · printed page 394 · b06

````text
The output is as follows:
````

### PDF page 419 · printed page 394 · b07

````text
You are a fair judge assistant. You will be given an instruction, a
reference answer, and a candidate answer to evaluate, according to the
following rubric:
 
1: The response fails to address the instruction, providing irrelevant,
incorrect, or excessively verbose content.
2: The response partially addresses the instruction but contains major
errors, omissions, or irrelevant details.
````

### PDF page 420 · printed page 395 · b01

````text
	
395
Judging responses with other LLMs
````

### PDF page 420 · printed page 395 · b02

````text
3: The response addresses the instruction to some degree but is
incomplete, partially correct, or unclear in places.
4: The response mostly adheres to the instruction, with only minor
errors, omissions, or lack of clarity.
5: The response fully adheres to the instruction, providing a clear,
accurate, and relevant answer in a concise and efficient manner.
 
Now here is the instruction, the reference answer, and the response.
 
Instruction:
If all birds can fly, and a penguin is a bird, can a penguin fly?
 
Reference Answer:
Yes, according to the premise that all birds can fly, a penguin can
fly.
 
Answer:
Yes – under those premises a penguin would be able to fly.
 
Evaluation: 
````

### PDF page 420 · printed page 395 · b03

````text
Ending the prompt with "Evaluation: " incentivizes the model to generate the answer. 
Let’s see how the gpt-oss:20b model judges the response:
````

### PDF page 420 · printed page 395 · b04

````text
result = query_model(rendered_prompt, ollama_model)
print(result)
````

### PDF page 420 · printed page 395 · b05

````text
The response is as follows:
````

### PDF page 420 · printed page 395 · b06

````text
**Score: 5**
 
The candidate answer directly addresses the question, correctly applies the 
given premises, and concisely states that a penguin would be able to fly. It 
is accurate, relevant, and clear.
````

### PDF page 420 · printed page 395 · b07

````text
As you can see, the answer receives the highest score, which is reasonable because it is 
indeed correct. 
````

### PDF page 420 · printed page 395 · b08

````text
This was a simple example of stepping through the process manually. We could take 
this idea further and implement a for loop that iteratively queries the model (such as 
the Qwen3 model from chapter 2 that we loaded in section F.2.1) with questions from 
an evaluation dataset, evaluates it via gpt-oss, and calculates the average score. By doing 
this for two models (such as the Qwen3 base and reasoning models), we could compare 
the models to each other.
````

### PDF page 420 · printed page 395 · b09

````text
Scoring intermediate reasoning steps with process reward models
````

### PDF page 420 · printed page 395 · b10

````text
In addition to symbolic verifiers and LLM judges, there is a class of learned mod­
els called process reward models (PRMs). Like judges, PRMs can evaluate reasoning 
traces beyond just the final answer, but unlike general judges, they focus specifically 
````

### PDF page 420 · printed page 395 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=420|View original page]]

### PDF page 421 · printed page 396 · b01

````text
396
Appendix F  Common approaches to model evaluation
````

### PDF page 421 · printed page 396 · b02

````text
(continued)
````

### PDF page 421 · printed page 396 · b03

````text
on the intermediate steps of reasoning. Unlike verifiers, which check correctness 
symbolically and usually only at the outcome level, PRMs provide step-by-step reward 
signals during reinforcement learning training. We can categorize PRMs as “step-level 
judges,” which are predominantly developed for training rather than for pure evalua­
tion. (In practice, PRMs are difficult to train reliably at scale. For example, DeepSeek 
R1 did not adopt PRMs and instead combined verifiers for reasoning training.)
````

### PDF page 421 · printed page 396 · b04

````text
Judge-based evaluations offer advantages over preference-based leaderboards, includ­
ing scalability and consistency, because they do not rely on large pools of human vot­
ers. However, while leaderboards are usually based on human preference rankings, it 
is technically possible to outsource the preference-based rating behind these leader­
boards to LLMs. Either way, LLM judges share weaknesses with human voters: results 
can be biased by model preferences, prompt design, and answer style. There is also a 
strong dependency on the choice of judge model and rubric, and they lack the repro­
ducibility of fixed benchmarks.
````

### PDF page 421 · printed page 396 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=421|View original page]]
