# Inference-time scaling via self-refinement

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=161|Original PDF pages 161–203]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Inference-time scaling via self-refinement

### PDF page 161 · printed page 136 · b01

````text
Inference-time scaling 
````

### PDF page 161 · printed page 136 · b02

````text
via self-refinement
````

### PDF page 161 · printed page 136 · b03

````text
5
````

### PDF page 161 · printed page 136 · b04

````text
This chapter covers
````

### PDF page 161 · printed page 136 · b05

````text
¡ Scoring LLM answers with a simple rule-based 
````

### PDF page 161 · printed page 136 · b06

````text
scorer
````

### PDF page 161 · printed page 136 · b07

````text
¡ Computing an LLM’s confidence in its answers
````

### PDF page 161 · printed page 136 · b08

````text
¡ Coding a self-refinement loop where the LLM 
````

### PDF page 161 · printed page 136 · b09

````text
iteratively improves its answers
````

### PDF page 161 · printed page 136 · b10

````text
The previous chapter introduced the concept of inference-time scaling (inference scaling 
for short), which improves the accuracy of model responses without further train­
ing. In particular, it focused on self-consistency, where the model generates multiple 
answers, and the final answer is the most frequent one.
````

### PDF page 161 · printed page 136 · b11

````text
As outlined in figure 5.1, this chapter will move beyond self-consistency for 
inference scaling and cover another popular and useful inference-scaling tech­
nique, self-refinement. Instead of generating and choosing from multiple answers, 
self-­refinement focuses on iteratively refining a single answer to correct potential 
mistakes.
````

### PDF page 161 · printed page 136 · b12

````text
136
````

### PDF page 161 · printed page 136 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=161|View original page]]

### PDF page 162 · printed page 137 · b01

````text
	
137
Scoring and iteratively improving model responses
````

### PDF page 162 · printed page 137 · b02

````text
This chapter covers techniques to improve
reasoning without model training.
````

### PDF page 162 · printed page 137 · b03

````text
Stage 2: Measuring
````

### PDF page 162 · printed page 137 · b04

````text
Stage 4: Reasoning
````

### PDF page 162 · printed page 137 · b05

````text
performance
````

### PDF page 162 · printed page 137 · b06

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 162 · printed page 137 · b07

````text
with training
(chapters 6 to 8)
````

### PDF page 162 · printed page 137 · b08

````text
Stage 1: LLM basics
````

### PDF page 162 · printed page 137 · b09

````text
4
````

### PDF page 162 · printed page 137 · b10

````text
2
````

### PDF page 162 · printed page 137 · b11

````text
without training
(chapters 4 and 5)
````

### PDF page 162 · printed page 137 · b12

````text
(chapter 2)
````

### PDF page 162 · printed page 137 · b13

````text
Evaluation
````

### PDF page 162 · printed page 137 · b14

````text
Training
techniques
````

### PDF page 162 · printed page 137 · b15

````text
3
````

### PDF page 162 · printed page 137 · b16

````text
1
````

### PDF page 162 · printed page 137 · b17

````text
Conventional
````

### PDF page 162 · printed page 137 · b18

````text
Inference
techniques
````

### PDF page 162 · printed page 137 · b19

````text
LLM
````

### PDF page 162 · printed page 137 · b20

````text
Reinforcement
````

### PDF page 162 · printed page 137 · b21

````text
Benchmark-based
````

### PDF page 162 · printed page 137 · b22

````text
learning
````

### PDF page 162 · printed page 137 · b23

````text
evaluation
````

### PDF page 162 · printed page 137 · b24

````text
Loading pretrained
````

### PDF page 162 · printed page 137 · b25

````text
Advanced text
generation and voting
````

### PDF page 162 · printed page 137 · b26

````text
weights
````

### PDF page 162 · printed page 137 · b27

````text
Judgment-based
````

### PDF page 162 · printed page 137 · b28

````text
Distillation
````

### PDF page 162 · printed page 137 · b29

````text
evaluation
````

### PDF page 162 · printed page 137 · b30

````text
Text generation
````

### PDF page 162 · printed page 137 · b31

````text
Self-refinement
````

### PDF page 162 · printed page 137 · b32

````text
The previous chapter focused on
extending the text generation function
and implementing a voting-based
technique to improve answer accuracy.
````

### PDF page 162 · printed page 137 · b33

````text
This chapter introduces an
inference-time-scaling technique
where the model iteratively
improves its own answers.
````

### PDF page 162 · printed page 137 · b34

````text
Figure 5.1  A model of the topics covered in this book. This chapter continues with stage 3 and focuses on 
inference-time techniques for improving reasoning without additional training. It introduces self-refinement, where 
the model iteratively critiques and improves its own answers.
````

### PDF page 162 · printed page 137 · b35

````text
5.1	
Scoring and iteratively improving model responses
````

### PDF page 162 · printed page 137 · b36

````text
As you’ve seen, inference scaling trades additional compute for better accuracy. 
We’ve covered two inference-scaling techniques so far: chain-of-thought prompting and 
self-consistency.
````

### PDF page 162 · printed page 137 · b37

````text
Chain-of-thought prompting, the first method illustrated in figure 5.2, modifies the 
prompt, such as by adding the phrase "Explain step by step.", which can trigger a 
base model to write longer explanations that can in turn improve answer accuracy. This 
method is particularly useful for base models that don’t naturally provide reasoning-­
like explanations. Models trained as reasoning models usually don’t benefit from this 
type of inference scaling because they already explain their answers.
````

### PDF page 162 · printed page 137 · b38

````text
Self-consistency, the second method in figure 5.2, lets the model produce several 
answers in parallel. We then choose the final answer by selecting the most frequent of 
these candidates.
````

### PDF page 162 · printed page 137 · b39

````text
Even though self-consistency is quite simple, it often yields large gains in answer 
accuracy, which is why it has become a common choice in LLM applications where accu­
racy is a higher priority than latency. Recent examples include DeepSeekMath-V2 and 
Google’s Gemini 3 Deep Think mode (see appendix A for references). One downside 
````

### PDF page 162 · printed page 137 · visual evidence

Page inventory records 0 embedded image placements and 42 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=162|View original page]]

### PDF page 163 · printed page 138 · b01

````text
138
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 163 · printed page 138 · b02

````text
Load pretrained LLM
````

### PDF page 163 · printed page 138 · b03

````text
Chain-of-thought prompting
Logprob scoring
````

### PDF page 163 · printed page 138 · b04

````text
Temperature scaling
````

### PDF page 163 · printed page 138 · b05

````text
6
````

### PDF page 163 · printed page 138 · b06

````text
Self-refinement
````

### PDF page 163 · printed page 138 · b07

````text
Top-p filtering
````

### PDF page 163 · printed page 138 · b08

````text
User prompt
````

### PDF page 163 · printed page 138 · b09

````text
Half the value of 3x-9 is
x+37. What is the value of x?
Explain step by step.
````

### PDF page 163 · printed page 138 · b10

````text
Self-consistency sampling
````

### PDF page 163 · printed page 138 · b11

````text
User prompt
````

### PDF page 163 · printed page 138 · b12

````text
9 is
Half the value of 3x-
x+37. What is the value of x?
x+37. What is the value o
````

### PDF page 163 · printed page 138 · b13

````text
1. Set up the equation: …
2. Eliminate the fraction …
Final answer: 83
````

### PDF page 163 · printed page 138 · b14

````text
User prompt
````

### PDF page 163 · printed page 138 · b15

````text
LLM response
````

### PDF page 163 · printed page 138 · b16

````text
21
21
First LLM
response
````

### PDF page 163 · printed page 138 · b17

````text
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 163 · printed page 138 · b18

````text
1st method:
CoT prompting
````

### PDF page 163 · printed page 138 · b19

````text
The answer is missing a step
of solving for x in the
equation.
````

### PDF page 163 · printed page 138 · b20

````text
LLM responses
````

### PDF page 163 · printed page 138 · b21

````text
8
18
3
83
````

### PDF page 163 · printed page 138 · b22

````text
3
83
````

### PDF page 163 · printed page 138 · b23

````text
4 
54
2
22
````

### PDF page 163 · printed page 138 · b24

````text
Most frequent answer: 83
ost frequent answer: 
````

### PDF page 163 · printed page 138 · b25

````text
LLM response
This first method changes the
prompt to encourage the LLM
to explain the answer (covered
in the previous chapter).
````

### PDF page 163 · printed page 138 · b26

````text
Explanation:
Explanatio
p
1. Start with the given
1
Start with the giv
1. Star
equation
equatio
e
…
Final answer: 83
````

### PDF page 163 · printed page 138 · b27

````text
2nd method:
Self-consistency
````

### PDF page 163 · printed page 138 · b28

````text
3rd method:
Self-refinement
````

### PDF page 163 · printed page 138 · b29

````text
The second method lets the LLM
generate multiple answers and then
select the most frequent one (covered
in the previous chapter).
````

### PDF page 163 · printed page 138 · b30

````text
The third method lets the LLM
improve (refine) its own answer
sequentially (covered in this
chapter).
````

### PDF page 163 · printed page 138 · b31

````text
Figure 5.2  The three inference-time methods to improve reasoning covered in this book. The first two methods 
were covered in the previous chapter. This chapter covers the third method, self-refinement, where the model 
iteratively improves its own answers.
````

### PDF page 163 · printed page 138 · b32

````text
of self-consistency is that selecting the most common answer requires short answers 
that can be compared.
````

### PDF page 163 · printed page 138 · b33

````text
In this chapter, we’ll implement a more versatile technique, self-refinement, in which 
the LLM learns to improve its own answers iteratively (method 3 in figure 5.2). Before 
we do so, though, we’ll first implement scoring functions to compare and rank different 
answers, as outlined in figure 5.3.
````

### PDF page 163 · printed page 138 · b34

````text
After loading the pretrained LLM, as in previous chapters (step 1 in figure 5.3), we’ll 
implement a simple rule-based scoring function to illustrate the concept of scoring (step 
2). Then we’ll go over the concepts of token probabilities (step 3) and token log probabilities 
````

### PDF page 163 · printed page 138 · visual evidence

Page inventory records 0 embedded image placements and 107 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=163|View original page]]

### PDF page 164 · printed page 139 · b01

````text
	
139
Loading a pretrained model
````

### PDF page 164 · printed page 139 · b02

````text
Load pretrained LLM
````

### PDF page 164 · printed page 139 · b03

````text
1
````

### PDF page 164 · printed page 139 · b04

````text
We load a pretrained
LLM as in previous
chapters.
````

### PDF page 164 · printed page 139 · b05

````text
Part of the self-refinement method
is a scoring function we can use to
compare answers.
````

### PDF page 164 · printed page 139 · b06

````text
Rule-based score
Token probabilities
````

### PDF page 164 · printed page 139 · b07

````text
Logprob scoring
````

### PDF page 164 · printed page 139 · b08

````text
3
````

### PDF page 164 · printed page 139 · b09

````text
5
````

### PDF page 164 · printed page 139 · b10

````text
2
````

### PDF page 164 · printed page 139 · b11

````text
Token log probabilities
````

### PDF page 164 · printed page 139 · b12

````text
Self-refinement
````

### PDF page 164 · printed page 139 · b13

````text
4
````

### PDF page 164 · printed page 139 · b14

````text
6
````

### PDF page 164 · printed page 139 · b15

````text
In this section, we implement
a rule-based score to rank or
compare different answers
generated by the LLM.
````

### PDF page 164 · printed page 139 · b16

````text
Figure 5.3  We’ll build a simple rule-based score, compute token probabilities and log probabilities, and 
use these scores as part of a self-refinement method in which the model iteratively improves its own 
answers.
````

### PDF page 164 · printed page 139 · b17

````text
(step 4), which we’ll need to implement the log-probability scoring (logprob scoring) 
method (step 5) for our self-refinement loop (step 6).
````

### PDF page 164 · printed page 139 · b18

````text
We will primarily use the logprob scoring function (step 5 in figure 5.3) to track 
progress within the self-refinement loop. These scoring functions can also be used to 
break ties in self-consistency or to select the best response instead of relying on a major­
ity vote.
````

### PDF page 164 · printed page 139 · b19

````text
The overview in figure 5.3, leading up to self-refinement, looks relatively short and 
straightforward, but the topics of token probability and log probability are somewhat 
complex. These topics will also be relevant in the next chapter, where we’ll implement 
reinforcement learning methods to train the LLM. To that end, we’ll spend some time 
here discussing the concept of log-probability scoring.
````

### PDF page 164 · printed page 139 · b20

````text
5.2	
Loading a pretrained model
````

### PDF page 164 · printed page 139 · b21

````text
As in the previous chapter, we’ll begin by loading the model and tokenizer we’ll use 
throughout this chapter.
````

### PDF page 164 · printed page 139 · b22

````text
Listing 5.1  Loading the tokenizer and base model
````

### PDF page 164 · printed page 139 · b23

````text
Delete this line to run the code on a 
GPU (if supported by your machine).
````

### PDF page 164 · printed page 139 · b24

````text
import torch
from reasoning_from_scratch.ch02 import get_device
from reasoning_from_scratch.ch03 import (
     load_model_and_tokenizer
)
 
device = get_device()
device = torch.device("cpu")  
 
model, tokenizer = load_model_and_tokenizer(
    which_model="base",
````

### PDF page 164 · printed page 139 · visual evidence

Page inventory records 0 embedded image placements and 39 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=164|View original page]]

### PDF page 165 · printed page 140 · b01

````text
140
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 165 · printed page 140 · b02

````text
    device=device,
    use_compile=False
)
````

### PDF page 165 · printed page 140 · b03

````text
The preceding code runs on the CPU by default, to ensure results that are generally 
more consistent with those shown in this chapter. Small numerical differences can still 
occur on the CPU, depending on the operating system and machine, but these differ­
ences are typically smaller and more predictable than those observed across different 
accelerator backends.
````

### PDF page 165 · printed page 140 · b04

````text
Sections 5.4 and 5.5 will use computations involving very small numbers with many 
digits after the decimal point, and these are more sensitive to device choice and low-
level implementation details. This is not a problem in practice, but such mismatches 
can be confusing on a first read-through. For that reason, I recommend starting with 
the CPU device and considering MPS or CUDA devices later.
````

### PDF page 165 · printed page 140 · b05

````text
To ensure that the model is loaded correctly, let’s use it with the temperature and 
top-p sampling code from the previous chapter on a MATH-500 prompt.
````

### PDF page 165 · printed page 140 · b06

````text
Listing 5.2  Generating text with temperature scaling and top-p sampling
````

### PDF page 165 · printed page 140 · b07

````text
from reasoning_from_scratch.ch03 import render_prompt
from reasoning_from_scratch.ch04 import (
    generate_text_stream_concat_flex,
    generate_text_top_p_stream_cache
)
 
raw_prompt = (
    "Half the value of $3x-9$ is $x+37$. "
    "What is the value of $x$?"
)
prompt = render_prompt(raw_prompt)
prompt_cot = prompt + "\n\nExplain step by step."
 
torch.manual_seed(0)
response_1 = generate_text_stream_concat_flex(
    model, tokenizer, prompt_cot, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_top_p_stream_cache,
    temperature=0.9,
    top_p=0.9
)
````

### PDF page 165 · printed page 140 · b08

````text
The model produces the following response:
````

### PDF page 165 · printed page 140 · b09

````text
Response truncated 
to preserve space
````

### PDF page 165 · printed page 140 · b10

````text
 The problem states that half the value of 3x−9 is equal to x+37. We need to 
find the value of \(x\). 
 
### Step 2: Translate the problem into an equation 
... 
 
### Final Answer
 
````

### PDF page 165 · printed page 140 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=165|View original page]]

### PDF page 166 · printed page 141 · b01

````text
	
141
Loading a pretrained model
````

### PDF page 166 · printed page 141 · b02

````text
\[
\boxed{83}
\]
````

### PDF page 166 · printed page 141 · b03

````text
Because we are using temperature scaling and top-p sampling, changing the random 
seed produces a different response:
````

### PDF page 166 · printed page 141 · b04

````text
torch.manual_seed(3)
response_2 = generate_text_stream_concat_flex(
    model, tokenizer, prompt_cot, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_top_p_stream_cache,
    temperature=0.9,
    top_p=0.9, 
)
````

### PDF page 166 · printed page 141 · b05

````text
This time, the model responds as follows:
````

### PDF page 166 · printed page 141 · b06

````text
Response truncated 
to preserve space
````

### PDF page 166 · printed page 141 · b07

````text
 We start with the given equation:
\[
\frac{1}{2} \times (3x - 9) = x + 37 
\]
... 
Final Answer:
\[
\boxed{83}
\]
````

### PDF page 166 · printed page 141 · b08

````text
In both cases, the model produces the correct final answer (83). The second response 
is much shorter, which we can confirm by printing the number of characters or tokens 
in each response:
````

### PDF page 166 · printed page 141 · b09

````text
print("Response 1 characters:", len(response_1))
print("Response 1 tokens:", len(tokenizer.encode(response_1)))
print("\nResponse 2 characters:", len(response_2))
print("Response 2 tokens:", len(tokenizer.encode(response_2)))
````

### PDF page 166 · printed page 141 · b10

````text
This is the result:
````

### PDF page 166 · printed page 141 · b11

````text
Response 1 characters: 1419 
Response 1 tokens: 534 
 
Response 2 characters: 533 
Response 2 tokens: 231 
````

### PDF page 166 · printed page 141 · b12

````text
A shorter response is not necessarily better. If two responses reach the same correct 
answer, judging which is better is not straightforward. It often depends on human pref­
erences regarding clarity, usefulness, and the partial correctness of the intermediate 
steps.
````

### PDF page 166 · printed page 141 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=166|View original page]]

### PDF page 167 · printed page 142 · b01

````text
142
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 167 · printed page 142 · b02

````text
Scoring the intermediate steps of a response remains an active research area (see 
appendix A), and methods such as process reward models, which evaluate the reason­
ing itself, do not always yield better outputs in practice.
````

### PDF page 167 · printed page 142 · b03

````text
If the qualitative value of two responses is comparable, one thing is certain: shorter 
responses are cheaper because they require fewer tokens to be generated, and these 
responses are therefore preferred.
````

### PDF page 167 · printed page 142 · b04

````text
5.3	
Scoring LLM responses with a rule-based score
````

### PDF page 167 · printed page 142 · b05

````text
In the previous section, the LLM generated two correct responses. In this section, 
we’ll develop a simple rule-based scoring function to compare them, as illustrated in 
figure 5.4.
````

### PDF page 167 · printed page 142 · b06

````text
Load pretrained LLM
````

### PDF page 167 · printed page 142 · b07

````text
1
````

### PDF page 167 · printed page 142 · b08

````text
In the previous section,
we loaded the
pretrained LLM.
````

### PDF page 167 · printed page 142 · b09

````text
Part of the self-refinement method
is a scoring function we can use
to compare answers.
````

### PDF page 167 · printed page 142 · b10

````text
Rule-based score
Token probabilities
````

### PDF page 167 · printed page 142 · b11

````text
Logprob scoring
````

### PDF page 167 · printed page 142 · b12

````text
3
````

### PDF page 167 · printed page 142 · b13

````text
5
````

### PDF page 167 · printed page 142 · b14

````text
2
````

### PDF page 167 · printed page 142 · b15

````text
Token log probabilities
````

### PDF page 167 · printed page 142 · b16

````text
Self-refinement
````

### PDF page 167 · printed page 142 · b17

````text
4
````

### PDF page 167 · printed page 142 · b18

````text
6
````

### PDF page 167 · printed page 142 · b19

````text
Begin with a rule-based score
to rank or compare different
answers generated by the LLM.
````

### PDF page 167 · printed page 142 · b20

````text
Figure 5.4  This section implements a rule-based scorer to rank different answers generated by the 
pretrained LLM.
````

### PDF page 167 · printed page 142 · b21

````text
The rule-based scoring function will assign a score to each of two LLM responses (see 
figure 5.5), which will allow us to rank them and select the better one. Here, “better” 
refers to format and brevity, not correctness.
````

### PDF page 167 · printed page 142 · b22

````text
There are several ways to implement a scoring function (scorer) for evaluating 
responses, as shown in figure 5.5. The scorer can be heuristic, meaning a simple rule-
based method. It can also be another LLM that rates the answers, often referred to as 
LLM-as-a-judge (see appendix F). It can also rely on internal probability scores or likeli­
hoods, which we will explore later in this chapter.
````

### PDF page 167 · printed page 142 · b23

````text
In this section, we’ll begin with a heuristic, a rule-based scorer, implemented in list­
ing 5.3. We begin with this version not because it is the most sophisticated option, but 
because it gives us a simple baseline that will make the later probability-based scorers 
easier to compare and reason about.
````

### PDF page 167 · printed page 142 · visual evidence

Page inventory records 0 embedded image placements and 37 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=167|View original page]]

### PDF page 168 · printed page 143 · b01

````text
	
143
Scoring LLM responses with a rule-based score
````

### PDF page 168 · printed page 143 · b02

````text
Input
````

### PDF page 168 · printed page 143 · b03

````text
Response 1
````

### PDF page 168 · printed page 143 · b04

````text
Response 2
````

### PDF page 168 · printed page 143 · b05

````text
LLM
````

### PDF page 168 · printed page 143 · b06

````text
Step 1: Understand the
problem
````

### PDF page 168 · printed page 143 · b07

````text
Step 2: Translate the
statement into an equation
````

### PDF page 168 · printed page 143 · b08

````text
Use temperature
scaling and top-
sampling to
generate different
answers.
````

### PDF page 168 · printed page 143 · b09

````text
Final answer:
````

### PDF page 168 · printed page 143 · b10

````text
Final answer
````

### PDF page 168 · printed page 143 · b11

````text
Scorer
````

### PDF page 168 · printed page 143 · b12

````text
We develop a scorer to
assign a score to each
answer.
````

### PDF page 168 · printed page 143 · b13

````text
Scorer
````

### PDF page 168 · printed page 143 · b14

````text
2.408
````

### PDF page 168 · printed page 143 · b15

````text
2.087
````

### PDF page 168 · printed page 143 · b16

````text
Figure 5.5  Two generated responses reach the same correct answer but differ in their explanations. A scorer 
evaluates the responses and assigns a score to each response.
````

### PDF page 168 · printed page 143 · b17

````text
Listing 5.3  A simple rule-based scorer
````

### PDF page 168 · printed page 143 · b18

````text
A placeholder that we 
ignore in this section
````

### PDF page 168 · printed page 143 · b19

````text
Reward answers 
that have a final 
boxed value.
````

### PDF page 168 · printed page 143 · b20

````text
from reasoning_from_scratch.ch03 import extract_final_candidate
import math
 
def heuristic_score(
    answer,
    prompt=None,  
    brevity_bonus=500.0,
    boxed_bonus=2.0,
    extract_bonus=1.0,
    fulltext_bonus=0.0,
):
    score = 0.0
 
    cand = extract_final_candidate(answer, fallback="none")    
    if cand:
        score += boxed_bonus
 
````

### PDF page 168 · printed page 143 · visual evidence

Page inventory records 3 embedded image placements and 44 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=168|View original page]]

### PDF page 169 · printed page 144 · b01

````text
144
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 169 · printed page 144 · b02

````text
Give weaker rewards if the answer 
````

### PDF page 169 · printed page 144 · b03

````text
doesn’t have a boxed value.
````

### PDF page 169 · printed page 144 · b04

````text
Add a brevity 
reward that decays 
with text length.
````

### PDF page 169 · printed page 144 · b05

````text
    else:     
        cand = extract_final_candidate(answer, fallback="number_only")
        if cand:
            score += extract_bonus
        else:
            cand = extract_final_candidate(
                answer, fallback="number_then_full"
            )
            if cand:
                score += fulltext_bonus
 
    score += 1.5 * math.exp(-len(answer) / brevity_bonus)    
    return score
````

### PDF page 169 · printed page 144 · b06

````text
This heuristic_score function assigns a numerical score to an LLM answer based on 
how cleanly the answer can be extracted and on the answer’s length. For instance, we 
award a bonus if the answer has a \boxed{} response (boxed_bonus). Otherwise, we give 
a smaller bonus if it contains at least a number (extract_bonus). The brevity_bonus 
assigns points based on how short the answer is.
````

### PDF page 169 · printed page 144 · b07

````text
The absolute values are not very important. What matters more is their relative scale. 
Here, boxed_bonus=2.0 is intentionally larger than extract_bonus=1.0 so that a cleanly 
boxed final answer is preferred over one where we can only extract a number. The 
brevity term contributes at most 1.5 additional points, so it mainly helps to break ties 
between answers of similar quality rather than dominating the extraction bonuses. We 
also keep fulltext_bonus=0.0 so that arbitrary long-form answers are not rewarded 
unless we can extract a clearer final candidate from them.
````

### PDF page 169 · printed page 144 · b08

````text
NOTE  We are developing a scorer here, and not using the verifier from chap­
ter 3, because we are assuming we don’t know the true answer to the question. 
We only use the verifier for evaluation when we’re evaluating the model on an 
existing test set.
````

### PDF page 169 · printed page 144 · b09

````text
The prompt argument is a placeholder that doesn’t serve a purpose in the function, but 
it will make life easier (and the code simpler) when we develop a self-refinement func­
tion with swappable scorer plugins later in the chapter.
````

### PDF page 169 · printed page 144 · b10

````text
Although brevity_bonus=500.0 may appear high, it is used as an exponentially 
decaying term via 1.5 * math.exp(-len(answer) / brevity_bonus). The following plot, 
whose results are shown in figure 5.6, illustrates the effect of the brevity_bonus on the 
score.
````

### PDF page 169 · printed page 144 · b11

````text
Listing 5.4  Plotting the brevity penalty curve
````

### PDF page 169 · printed page 144 · b12

````text
import matplotlib.pyplot as plt
 
def plot_brevity_curve(brevity_bonus, max_len=2048):
    lengths = torch.arange(1, max_len)
    scores = 1.5 * torch.exp(-lengths / brevity_bonus)
 
````

### PDF page 169 · printed page 144 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=169|View original page]]

### PDF page 170 · printed page 145 · b01

````text
	
145
Scoring LLM responses with a rule-based score
````

### PDF page 170 · printed page 145 · b02

````text
    plt.figure(figsize=(4, 3))
    plt.plot(lengths, scores)
    plt.xlabel("Text length (number of characters)")
    plt.ylabel("Score contribution")
    plt.tight_layout()
    plt.show()
 
plot_brevity_curve(500)
````

### PDF page 170 · printed page 145 · b03

````text
The score bonus approaches 1.5 for 
shorter answers, while answers longer than 
1,000 characters receive a bonus of 0.2 or 
less. A response of a few hundred charac­
ters corresponds to a short paragraph or 
a concise worked solution, whereas 1,000 
characters or more usually means a fairly 
long, multisentence explanation. This 
term mildly favors compact answers, but it 
does not force the model to collapse every­
thing into a one-line response.
````

### PDF page 170 · printed page 145 · b04

````text
Figure 5.6  A simple rule-based length penalty 
used by our scorer. Longer explanations receive 
a smaller score contribution.
````

### PDF page 170 · printed page 145 · b05

````text
For simplicity, the brevity bonus is com­
puted using the number of characters 
rather than the number of tokens, which 
avoids passing the tokenizer to the scoring function. Using token counts would also be 
reasonable and may even be preferable.
````

### PDF page 170 · printed page 145 · b06

````text
We can now apply the heuristic scorer to the first (longer) response from section 5.2:
````

### PDF page 170 · printed page 145 · b07

````text
print(round(heuristic_score(response_1), 3))
````

### PDF page 170 · printed page 145 · b08

````text
The resulting score is 2.088. Next, let’s try the second (shorter) response:
````

### PDF page 170 · printed page 145 · b09

````text
print(round(heuristic_score(response_2), 3))
````

### PDF page 170 · printed page 145 · b10

````text
The computed score is 2.517, which means the second (shorter) response would be 
the preferred answer.
````

### PDF page 170 · printed page 145 · b11

````text
You’ve now seen the basic idea of scoring methods. Later in the chapter, we’ll develop 
another scorer and return to the heuristic scorer as part of the self-refinement method.
````

### PDF page 170 · printed page 145 · b12

````text
Exercise 5.1: Using the heuristic scorer as a tiebreaker in self-consistency
````

### PDF page 170 · printed page 145 · b13

````text
Extend the self-consistency implementation (self_consistency_vote) in the previous 
chapter (listing 4.17) so that it can handle ties among candidate answers. For instance, 
when two or more answers receive the same number of votes, apply the heuristic scorer 
(heuristic_score) from this section to the tied candidates, and select the one with 
the highest score. Tip: You don’t need to modify the self_consistency_vote function 
````

### PDF page 170 · printed page 145 · visual evidence

Page inventory records 0 embedded image placements and 109 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=170|View original page]]

### PDF page 171 · printed page 146 · b01

````text
146
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 171 · printed page 146 · b02

````text
(continued)
````

### PDF page 171 · printed page 146 · b03

````text
itself to apply the tiebreaking; instead, apply the tiebreaking to the results dictionary 
returned by self_consistency_vote.
````

### PDF page 171 · printed page 146 · b04

````text
Exercise 5.2: Using the heuristic scorer in a best-of-N setup
````

### PDF page 171 · printed page 146 · b05

````text
Modify the self-consistency implementation so that the final answer is chosen using 
the heuristic scorer rather than majority voting. Generate N candidate answers for 
each problem (where N = 2 or higher), score each candidate with the heuristic scorer, 
and select the one with the highest score as the final prediction. (If we use a scorer 
instead of majority vote, the method is called best-of-N in the literature, as opposed 
to self-consistency.)
````

### PDF page 171 · printed page 146 · b06

````text
Apply this method to a small subset of MATH-500 and compare the results to both 
plain best-of-N and the self-consistency tiebreaker from exercise 5.1.
````

### PDF page 171 · printed page 146 · b07

````text
Note that the scorer includes several parameters chosen by intuition, which is why we 
refer to it as a heuristic score. To optimize the extraction and brevity reward settings, 
we could plug this scorer into the self-consistency or best-of-N methods from exercises 
5.1 and 5.2 and evaluate which settings yield higher accuracy on a benchmark dataset 
such as MATH-500.
````

### PDF page 171 · printed page 146 · b08

````text
As a practical rule of thumb, increase the extraction-related bonuses if the scorer too 
often prefers answers whose final result is hard to parse. Increase the brevity pressure if 
the scorer keeps favoring long, rambling answers that do not improve the final result. 
On the other hand, if the scorer starts preferring overly short but incomplete answers, 
reduce the brevity penalty or increase the reward for clearly extractable final answers. 
Thinking about these tradeoffs is often more useful than focusing on the exact numeric 
values in isolation.
````

### PDF page 171 · printed page 146 · b09

````text
5.4	
Understanding token probability scores
````

### PDF page 171 · printed page 146 · b10

````text
Let’s now take the first step toward building a scorer based on the model’s own 
confidence (step 5 in figure 5.7), where confidence is a probability that the model 
assigns. At each position, the model will distribute the probability mass over the 
possible next tokens. If the tokens in a proposed answer consistently receive high 
probability, this suggests that the answer is more compatible with the model’s own 
internal preferences. Conversely, if the model assigns very low probability to many 
of the answer tokens, that’s a sign that the model itself does not strongly support 
that answer. 
````

### PDF page 171 · printed page 146 · b11

````text
In this section, we’ll start by computing the token probability scores for a proposed 
answer and use them to estimate how likely the model considers that answer to be (step 
3 in figure 5.7). This may seem like a detour, but these probability and log-probability 
````

### PDF page 171 · printed page 146 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=171|View original page]]

### PDF page 172 · printed page 147 · b01

````text
	
147
Understanding token probability scores
````

### PDF page 172 · printed page 147 · b02

````text
In this section, we’ll illustrate the concept
of token probabilities, which we’ll use to
implement a scorer based on log-probability
scores (logprob scorer).
````

### PDF page 172 · printed page 147 · b03

````text
Load pretrained LLM
````

### PDF page 172 · printed page 147 · b04

````text
1
````

### PDF page 172 · printed page 147 · b05

````text
Rule-based score
Token probabilities
````

### PDF page 172 · printed page 147 · b06

````text
Logprob scoring
````

### PDF page 172 · printed page 147 · b07

````text
5
````

### PDF page 172 · printed page 147 · b08

````text
2
3
````

### PDF page 172 · printed page 147 · b09

````text
Self-refinement
````

### PDF page 172 · printed page 147 · b10

````text
4
````

### PDF page 172 · printed page 147 · b11

````text
6
````

### PDF page 172 · printed page 147 · b12

````text
Token log probabilities
In the previous section, we
implemented a simple rule-based
score to rank or compare different
answers generated by the LLM.
````

### PDF page 172 · printed page 147 · b13

````text
Figure 5.7  In this section, we’ll move from a simple rule-based scorer to token-level probabilities. These 
probabilities will form the basis for the logprob scoring method that we’ll use later in the self-refinement 
approach.
````

### PDF page 172 · printed page 147 · b14

````text
concepts will become important again in the next chapter, where they’ll reappear 
inside the training objective rather than only being an inference-time scoring signal.
````

### PDF page 172 · printed page 147 · b15

````text
The token probability scores we’ll compute in this section are also known in the lit­
erature as next-token probabilities, per-token probabilities, sequence likelihoods, or, more loosely, 
token-level likelihoods. They represent the probability that the model assigns to each pos­
sible next token, expressed as a normalized (softmax) distribution over the vocabulary. 
````

### PDF page 172 · printed page 147 · b16

````text
NOTE  The term logprob is common shorthand in the AI literature for log 
probability.
````

### PDF page 172 · printed page 147 · b17

````text
Although this discussion of probabilities may sound complicated, it relies on the same 
mechanism used for text generation that we covered in the previous chapter. For 
instance, in chapter 4, you saw that the model assigns a logit score to each token in the 
vocabulary at each stage, and it selects the next token based on these scores. This pro­
cess, which we discussed in section 4.4, is illustrated again in figure 5.8.
````

### PDF page 172 · printed page 147 · b18

````text
In the previous chapter, we looked up the vocabulary entry corresponding to the 
highest score (vocabulary index 19846, corresponding to the token "Berlin" in figure 
5.8) to get the next generated token. Here, we’ll revisit the logits with a different goal 
in mind. Instead of generating the next token, we want to use the scores to quantify the 
model’s confidence in a particular answer. In other words, we are not going to generate 
anything based on the scores here; we are just inspecting them.
````

### PDF page 172 · printed page 147 · b19

````text
For example, consider two candidate answers we want to score:
````

### PDF page 172 · printed page 147 · b20

````text
¡ "The capital of Germany is Berlin"
````

### PDF page 172 · printed page 147 · b21

````text
¡ "The capital of Germany is Bridge"
````

### PDF page 172 · printed page 147 · b22

````text
Our goal is to quantify how confident the model is in each answer. It is important to 
keep in mind that model confidence does not automatically imply correctness. A model 
````

### PDF page 172 · printed page 147 · visual evidence

Page inventory records 0 embedded image placements and 36 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=172|View original page]]

### PDF page 173 · printed page 148 · b01

````text
148
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 173 · printed page 148 · b02

````text
The model computes a score distribution over the entire vocabulary (set of possible
tokens); we select the token with the highest score as the next generated token.
````

### PDF page 173 · printed page 148 · b03

````text
Berlin
````

### PDF page 173 · printed page 148 · b04

````text
3. Find the vocabulary 
    index with the highest 
    score.
````

### PDF page 173 · printed page 148 · b05

````text
19846
````

### PDF page 173 · printed page 148 · b06

````text
2. Get scores for 
    the next token.
````

### PDF page 173 · printed page 148 · b07

````text
LLM
````

### PDF page 173 · printed page 148 · b08

````text
785, 6722, 315, 9856, 374
````

### PDF page 173 · printed page 148 · b09

````text
The capital of Germany is 
````

### PDF page 173 · printed page 148 · b10

````text
1. Convert input text
    into token IDs.
````

### PDF page 173 · printed page 148 · b11

````text
Figure 5.8  How an LLM selects the next token. The model converts the input text into token IDs, computes a 
score for every vocabulary token, and chooses the token with the highest score. The plot on the right shows the 
logit values for a subset of the vocabulary, with the token for Berlin having the highest score.
````

### PDF page 173 · printed page 148 · b12

````text
can assign high probability to an answer simply because it fits the patterns it has learned 
well, even if the answer is factually wrong. When this happens, we still need additional 
methods, such as retrieval-augmented generation, external tools such as web search, 
calculators, or code execution, or comparison-based approaches like self-consistency 
to detect and correct confidently wrong answers.
````

### PDF page 173 · printed page 148 · b13

````text
In figure 5.8, the input text "The capital of Germany is" is fed to the model, and the 
next token with the highest score ("Berlin") is selected. Instead of selecting a token, 
here we’ll compare the scores assigned to two candidate next tokens, "Berlin" and 
````

### PDF page 173 · printed page 148 · b14

````text
"Bridge", as shown in figure 5.9. ("Bridge" is used as an alternative because it appears 
within the vocabulary range shown in figure 5.8.)
````

### PDF page 173 · printed page 148 · b15

````text
Rather than working with the raw logits shown in figure 5.9, we convert them 
to probabilities. Probabilities are easier to interpret, they’re comparable across 
inputs, and they form the basis for the logprob scoring method we’ll use later in the 
chapter.
````

### PDF page 173 · printed page 148 · b16

````text
As discussed in chapter 4, applying torch.softmax converts logits into probability 
values. Figure 5.10 shows the resulting probability distribution. The token probabili­
ties shown in figure 5.10 are computed using torch.softmax as we did in section 4.4.3, 
as part of the multinomial sampling procedure. The difference here is that we do not
````

### PDF page 173 · printed page 148 · visual evidence

Page inventory records 0 embedded image placements and 456 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=173|View original page]]

### PDF page 174 · printed page 149 · b01

````text
	
149
Understanding token probability scores
````

### PDF page 174 · printed page 149 · b02

````text
4. Look up token
    score.
````

### PDF page 174 · printed page 149 · b03

````text
5
6.625
19.8750
````

### PDF page 174 · printed page 149 · b04

````text
Berlin
````

### PDF page 174 · printed page 149 · b05

````text
19846
````

### PDF page 174 · printed page 149 · b06

````text
2. Get scores for
   the next token.
````

### PDF page 174 · printed page 149 · b07

````text
LLM
````

### PDF page 174 · printed page 149 · b08

````text
785, 6722, 315, 9856, 374
785, 6722, 315, 9856, 374
````

### PDF page 174 · printed page 149 · b09

````text
The capital of Germany is 
````

### PDF page 174 · printed page 149 · b10

````text
19846
````

### PDF page 174 · printed page 149 · b11

````text
19874
````

### PDF page 174 · printed page 149 · b12

````text
1. Convert input text
   into token IDs and
   pass them to the
   LLM.
````

### PDF page 174 · printed page 149 · b13

````text
The capital of Germany is   Berlin
he capital of Germany is   Berlin
````

### PDF page 174 · printed page 149 · b14

````text
Bridge
Bridge
````

### PDF page 174 · printed page 149 · b15

````text
3. Convert tokens we
   want to score.
````

### PDF page 174 · printed page 149 · b16

````text
Figure 5.9  How we look up the logit scores for specific tokens. After passing the input text through the model, we 
obtain a logit value for every vocabulary token. We then convert the candidate tokens we want to score into token 
IDs and read off their corresponding logit values from the distribution.
````

### PDF page 174 · printed page 149 · b17

````text
sample from the distribution. Instead, we simply look up the probability assigned to 
specific tokens.
````

### PDF page 174 · printed page 149 · b18

````text
In figure 5.10, only the bar for "Berlin" is visible, with a probability of 0.1695. The 
probabilities for other tokens in the plotted range are near zero. This indicates that the 
model assigns higher confidence to "Berlin" than to "Bridge" as the next token, given 
the input text "The capital of Germany is".
````

### PDF page 174 · printed page 149 · b19

````text
NOTE  The bars shown in figure 5.10 do not sum to 1 because the full vocab­
ulary contains 151,000 tokens, and the figure displays only a small slice of the 
distribution (token indices 19,800–19,900).
````

### PDF page 174 · printed page 149 · b20

````text
In practice, we usually want to compare complete answers rather than individual tokens. 
This extension from single-token to sequence-level scoring is illustrated in figure 
````

### PDF page 174 · printed page 149 · visual evidence

Page inventory records 0 embedded image placements and 507 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=174|View original page]]

### PDF page 175 · printed page 150 · b01

````text
150
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 175 · printed page 150 · b02

````text
2. Get scores for
    next token.
````

### PDF page 175 · printed page 150 · b03

````text
LLM
````

### PDF page 175 · printed page 150 · b04

````text
torch.softmax()
ch.softmax()
````

### PDF page 175 · printed page 150 · b05

````text
785, 6722, 315, 9856, 374
5, 6722, 315, 9856, 3
````

### PDF page 175 · printed page 150 · b06

````text
2.9802e-07 ≈ 0
````

### PDF page 175 · printed page 150 · b07

````text
The capital of Germany is 
e capital of Germany i
````

### PDF page 175 · printed page 150 · b08

````text
0.1695
(1.6895e-01)
````

### PDF page 175 · printed page 150 · b09

````text
19846
````

### PDF page 175 · printed page 150 · b10

````text
1. Convert input text
    into token IDs and
    pass them to the
    LLM.
````

### PDF page 175 · printed page 150 · b11

````text
The capital of Germany is Berlin
e capital of Germany is Berlin
````

### PDF page 175 · printed page 150 · b12

````text
Token score in
scientific notation
````

### PDF page 175 · printed page 150 · b13

````text
Bridge
Bridge
````

### PDF page 175 · printed page 150 · b14

````text
19874
19874
````

### PDF page 175 · printed page 150 · b15

````text
Figure 5.10  Next-token scoring. The input text is converted into token IDs and fed to the LLM, which outputs 
logits for the next token. After applying a softmax, these logits become probabilities, where tokens like "Berlin" 
receive a high probability and unlikely alternatives such as "Bridge" receive values near zero.
````

### PDF page 175 · printed page 150 · b16

````text
5.11, where we compute the probability of each token given its preceding tokens. This 
is the same procedure as in figure 5.10, except that we repeat it for every token in the 
sequence. 
````

### PDF page 175 · printed page 150 · b17

````text
During ordinary text generation, the model does this one step at a time as it goes 
along, selecting the next token. Here, we use the same mechanism in a different way: 
instead of sampling new tokens, we take a completed candidate answer and score each 
of its tokens one by one under the model. We then multiply these probabilities to obtain 
the probability of the full sequence, also called the joint probability.
````

### PDF page 175 · printed page 150 · visual evidence

Page inventory records 0 embedded image placements and 851 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=175|View original page]]

### PDF page 176 · printed page 151 · b01

````text
	
151
Understanding token probability scores
````

### PDF page 176 · printed page 151 · b02

````text
Softmax probability score for “of”
given “The capital” as input
````

### PDF page 176 · printed page 151 · b03

````text
In each row, the text
left of the box is the
input to the LLM.
````

### PDF page 176 · printed page 151 · b04

````text
The capital
6.151e-05
````

### PDF page 176 · printed page 151 · b05

````text
The capital
6.151e-05
````

### PDF page 176 · printed page 151 · b06

````text
The capital of
0.46484
````

### PDF page 176 · printed page 151 · b07

````text
The capital of
0.46484
````

### PDF page 176 · printed page 151 · b08

````text
The capital of Germany
0.016724
````

### PDF page 176 · printed page 151 · b09

````text
The capital of Germany
0.016724
````

### PDF page 176 · printed page 151 · b10

````text
The only value that
differs compared
to the left side
````

### PDF page 176 · printed page 151 · b11

````text
The capital of Germany is
0.73828
````

### PDF page 176 · printed page 151 · b12

````text
The capital of Germany is
0.73828
````

### PDF page 176 · printed page 151 · b13

````text
The capital of Germany is Berlin
0.16895
````

### PDF page 176 · printed page 151 · b14

````text
The capital of Germany is Bridge
2.98e-07
````

### PDF page 176 · printed page 151 · b15

````text
6.151e-05 × 0.46484 × 0.016724 × 0.73828 × 2.98e-07
= 1.0481e-13 ≈ 0
````

### PDF page 176 · printed page 151 · b16

````text
6.151e-05 × 0.46484 × 0.016724
× 0.73828 × 0.16895
= 5.9372e-08 ≈ 0
````

### PDF page 176 · printed page 151 · b17

````text
Joint probability of the
sequence “The capital
of Germany is Berlin”
````

### PDF page 176 · printed page 151 · b18

````text
Conditional probability
of “Berlin” given “The
capital of Germany is”
````

### PDF page 176 · printed page 151 · b19

````text
Figure 5.11  Computing token probability scores for a given sequence. For each position, we feed the preceding 
text into the model and read off the softmax probability of the next token. Multiplying these conditional 
probabilities yields the joint probability of the full sequence.
````

### PDF page 176 · printed page 151 · b20

````text
Joint probability of a token sequence
````

### PDF page 176 · printed page 151 · b21

````text
For those comfortable with mathematical notation, the joint probability of a token 
sequence can be written compactly as a product of conditional probabilities. For a 
sequence 𝑥1, 𝑥2, ..., 𝑥𝑇 and model weights W, this is
````

### PDF page 176 · printed page 151 · b22

````text
Expanded, this becomes
````

### PDF page 176 · printed page 151 · b23

````text
This matches exactly what we compute in figure 5.11. At each position, we feed the 
context into the model, obtain the probability of the next token, and multiply these 
scores across the sequence.
````

### PDF page 176 · printed page 151 · b24

````text
Ideally, the probability assigned to the sequence "The capital of Germany is Berlin" 
should be much higher than that of the nonsensical answer "The capital of Germany 
````

### PDF page 176 · printed page 151 · b25

````text
is Bridge". Because the joint probability is obtained by multiplying many small val­
ues, the resulting probabilities for both sequences in figure 5.11 are close to zero. We 
address this issue in the next section.
````

### PDF page 176 · printed page 151 · visual evidence

Page inventory records 0 embedded image placements and 132 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=176|View original page]]

### PDF page 177 · printed page 152 · b01

````text
152
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 177 · printed page 152 · b02

````text
The two answers in this example are nearly identical, differing only in the final token 
("Berlin" versus "Bridge"). The same method can also be applied to sequences that dif­
fer more substantially, such as the answers generated in section 5.2 for the MATH-500 
prompt (“Half the value of $3x-9$ is $x+37$. What is the value of $x$?").
````

### PDF page 177 · printed page 152 · b03

````text
How this probability scoring differs from greedy sampling and temperature-
plus-top-p sampling
````

### PDF page 177 · printed page 152 · b04

````text
When we compute token probability scores, we are not generating text. The full 
sequence already exists, and we are simply querying the model for the probability of 
each next token, given the fixed context as input. Nothing about these probabilities 
influences later inputs. It is a retrospective scoring procedure, not a generation 
step.
````

### PDF page 177 · printed page 152 · b05

````text
Generation methods like the generate_text_stream_cache function (greedy sam­
pling) and the generate_text_top_p_stream_cache function that we coded in chap­
ter 4 behave very differently. Greedy sampling always selects the most likely next 
token, while temperature sampling and top-p sampling draw from a reshaped prob­
ability distribution. These procedures modify the distribution at each step and then 
commit to a single token, which becomes the input for the next position.
````

### PDF page 177 · printed page 152 · b06

````text
None of these sampling strategies, including greedy sampling, is guaranteed to pro­
duce the sequence with the highest overall probability under the model. A token that 
looks suboptimal at one step can lead to a future step where the following tokens are 
much more likely. On the other hand, a locally optimal choice may steer the model 
toward low-probability sequences later.
````

### PDF page 177 · printed page 152 · b07

````text
Even if we did find the globally highest-probability sequence under the model, that 
still would not guarantee that it is the correct answer or the most useful answer for 
the user. It would only mean that it is the sequence the model prefers most under its 
learned distribution.
````

### PDF page 177 · printed page 152 · b08

````text
Temperature and top-p sampling add even more variability by flattening or truncating 
the distribution before drawing samples, which may further disconnect the generated 
text from the globally most likely sequence.
````

### PDF page 177 · printed page 152 · b09

````text
By scoring an existing answer, we avoid all these complications. We do not run a sam­
pling algorithm, and the model does not choose any tokens. We only evaluate how 
probable the given sequence would have been, if it had already been written.
````

### PDF page 177 · printed page 152 · b10

````text
We’ve looked at the conceptual explanations, so now let’s see the token probability 
calculation in action.
````

### PDF page 177 · printed page 152 · b11

````text
Listing 5.5  Calculating next-token probabilities
````

### PDF page 177 · printed page 152 · b12

````text
@torch.inference_mode()
def calc_next_token_probas(model, tokenizer, prompt, device, show=True):
 
    token_ids = torch.tensor(tokenizer.encode(prompt), device=device)
 
````

### PDF page 177 · printed page 152 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=177|View original page]]

### PDF page 178 · printed page 153 · b01

````text
	
153
Understanding token probability scores
````

### PDF page 178 · printed page 153 · b02

````text
Get logits and probabilities as 
in text generation functions.
````

### PDF page 178 · printed page 153 · b03

````text
Select positions we score (here: all).
````

### PDF page 178 · printed page 153 · b04

````text
Get 
probabilities 
for each next 
token.
````

### PDF page 178 · printed page 153 · b05

````text
    logits = model(token_ids.unsqueeze(0)).squeeze(0)     
    all_probas = torch.softmax(logits, dim=-1)            
 
    t_idx = torch.arange(0, token_ids.shape[0] - 1, device=device) 
 
    next_ids = token_ids[1:] 
 
    next_token_probas = all_probas[t_idx, next_ids] 
 
    prod_next_token_probas = torch.prod(next_token_probas)  
 
    if show:
        print("Next-token probabilities:", next_token_probas)
        print("Joint probability:", prod_next_token_probas)
 
    else:
        return next_token_probas, prod_next_token_probas
````

### PDF page 178 · printed page 153 · b06

````text
The likelihood  of the sequence is the 
````

### PDF page 178 · printed page 153 · b07

````text
Since we have the text, we 
know the true next tokens.
````

### PDF page 178 · printed page 153 · b08

````text
product of the probability scores.
````

### PDF page 178 · printed page 153 · b09

````text
As you can see, the calc_next_token_probas function, which computes the next-­
token probabilities (illustrated in figure 5.11), is relatively short and appears simple 
at first glance. But a lot is happening in this function to carry out the computation. 
Figure 5.12 illustrates this with a simpler input text example and a tiny five-word 
vocabulary.
````

### PDF page 178 · printed page 153 · b10

````text
The calc_next_token_probas function, illustrated in figure 5.12, computes next-­
token probabilities in a few steps. First, it computes the logits in the same way as the 
text-generation functions introduced earlier (for example, the out = model(token_ids) 
line in generate_text_basic from section 2.7).
````

### PDF page 178 · printed page 153 · b11

````text
The resulting logits (step 2 in figure 5.12) have shape [sequence_length, vocab_
````

### PDF page 178 · printed page 153 · b12

````text
size] and are then converted into normalized probability distributions using torch
````

### PDF page 178 · printed page 153 · b13

````text
.softmax (step 3), so that the probabilities at each position sum to 1.
````

### PDF page 178 · printed page 153 · b14

````text
To extract the probability assigned to the actual next token at each position, we con­
struct an index tensor t_idx for the positions we want to score and another tensor, 
````

### PDF page 178 · printed page 153 · b15

````text
next_ids, containing the corresponding target tokens. For example, if the input text is 
````

### PDF page 178 · printed page 153 · b16

````text
"The capital of Germany is Berlin", then t_idx refers to the positions corresponding to 
````

### PDF page 178 · printed page 153 · b17

````text
"The capital of Germany is", and next_ids contains the tokens shifted by one position: 
````

### PDF page 178 · printed page 153 · b18

````text
"capital of Germany is Berlin".
````

### PDF page 178 · printed page 153 · b19

````text
These target tokens are simply the input tokens shifted by one position because an 
LLM is trained to predict the next token in a sequence. For example, given the input 
````

### PDF page 178 · printed page 153 · b20

````text
"The capital of Germany is Berlin", the model is asked at position 2 (the token for 
````

### PDF page 178 · printed page 153 · b21

````text
"capital") to predict position 3 (the token for "of"). Using all_probas[t_idx, next_
````

### PDF page 178 · printed page 153 · b22

````text
ids] (steps 4 and 5) retrieves exactly these probability values for each position in the 
sequence.
````

### PDF page 178 · printed page 153 · b23

````text
Finally, the function uses torch.prod to compute the sequence likelihood as the 
product of the per-token probabilities (step 6).
````

### PDF page 178 · printed page 153 · visual evidence

Page inventory records 0 embedded image placements and 9 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=178|View original page]]

### PDF page 179 · printed page 154 · b01

````text
154
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 179 · printed page 154 · b02

````text
"Some example text"
````

### PDF page 179 · printed page 154 · b03

````text
Input text
````

### PDF page 179 · printed page 154 · b04

````text
tokenizer.encode()
````

### PDF page 179 · printed page 154 · b05

````text
1
````

### PDF page 179 · printed page 154 · b06

````text
token_ids = [2, 1, 3]
````

### PDF page 179 · printed page 154 · b07

````text
2
````

### PDF page 179 · printed page 154 · b08

````text
model()
````

### PDF page 179 · printed page 154 · b09

````text
logits = [
````

### PDF page 179 · printed page 154 · b10

````text
    [2.0, 1.0, 0.0, 3.0, -1.0],   # 1st token
````

### PDF page 179 · printed page 154 · b11

````text
    [-1.0, 0.5, 1.0, 0.0, 2.0],   # 2nd token
````

### PDF page 179 · printed page 154 · b12

````text
    [0.3, -0.2, 2.0, 1.0, 0.0]    # 3rd token
````

### PDF page 179 · printed page 154 · b13

````text
A
````

### PDF page 179 · printed page 154 · b14

````text
]
````

### PDF page 179 · printed page 154 · b15

````text
Zoo
````

### PDF page 179 · printed page 154 · b16

````text
some
````

### PDF page 179 · printed page 154 · b17

````text
text
````

### PDF page 179 · printed page 154 · b18

````text
example
````

### PDF page 179 · printed page 154 · b19

````text
We have a tiny vocabulary with only 5
entries for illustration purposes.
````

### PDF page 179 · printed page 154 · b20

````text
3
````

### PDF page 179 · printed page 154 · b21

````text
torch.softmax()
````

### PDF page 179 · printed page 154 · b22

````text
all_probas = [
````

### PDF page 179 · printed page 154 · b23

````text
    [0.259, 0.095, 0.035, 0.636, 0.014],
````

### PDF page 179 · printed page 154 · b24

````text
Joint probability or
sequence likelihood
of “Some example text”
````

### PDF page 179 · printed page 154 · b25

````text
    [0.036, 0.098, 0.163, 0.060, 0.643],
````

### PDF page 179 · printed page 154 · b26

````text
    [0.097, 0.059, 0.535, 0.196, 0.113]
````

### PDF page 179 · printed page 154 · b27

````text
0.095 * 0.060 = 0.0057
````

### PDF page 179 · printed page 154 · b28

````text
]
t_idx = [0, 1] 
````

### PDF page 179 · printed page 154 · b29

````text
4
````

### PDF page 179 · printed page 154 · b30

````text
6
````

### PDF page 179 · printed page 154 · b31

````text
torch.prod()
````

### PDF page 179 · printed page 154 · b32

````text
[
````

### PDF page 179 · printed page 154 · b33

````text
next_ids = [1, 3] 
[
````

### PDF page 179 · printed page 154 · b34

````text
    [0.259, 0.095, 0.035, 0.636, 0.014],
````

### PDF page 179 · printed page 154 · b35

````text
 [0.095]
````

### PDF page 179 · printed page 154 · b36

````text
For the first token
position, “Some”,
we want the
probability of
the next token,
“example”.
````

### PDF page 179 · printed page 154 · b37

````text
    [0.036, 0.098, 0.163, 0.060, 0.643]
````

### PDF page 179 · printed page 154 · b38

````text
 [0.060]
````

### PDF page 179 · printed page 154 · b39

````text
5
````

### PDF page 179 · printed page 154 · b40

````text
A
````

### PDF page 179 · printed page 154 · b41

````text
]
````

### PDF page 179 · printed page 154 · b42

````text
]
````

### PDF page 179 · printed page 154 · b43

````text
Zoo
````

### PDF page 179 · printed page 154 · b44

````text
some
````

### PDF page 179 · printed page 154 · b45

````text
text
````

### PDF page 179 · printed page 154 · b46

````text
example
````

### PDF page 179 · printed page 154 · b47

````text
Probability for “Some example” 
 “text”
````

### PDF page 179 · printed page 154 · b48

````text
Probability for “Some” 
 “example”
````

### PDF page 179 · printed page 154 · b49

````text
For the second token position,
“example”, we want the probability
of the next token, “text”.
````

### PDF page 179 · printed page 154 · b50

````text
Figure 5.12  Extracting next-token probabilities. After converting the input text into token IDs, the model 
computes logits that are transformed into probabilities with a softmax function. Using index tensors for positions 
and true next tokens, we then get the model’s computed probability for each next token.
````

### PDF page 179 · printed page 154 · b51

````text
Let’s see this function in action:
````

### PDF page 179 · printed page 154 · b52

````text
torch.set_printoptions(precision=4, sci_mode=True)
calc_next_token_probas(
        model, tokenizer, device=device,
        prompt="The capital of Germany is Berlin"
    )
````

### PDF page 179 · printed page 154 · b53

````text
This is the resulting output:
````

### PDF page 179 · printed page 154 · b54

````text
Next-token probabilities: tensor([6.1512e-05, 4.6484e-01, 
1.6724e-02, 7.3828e-01, 1.6895e-01], dtype=torch.bfloat16) 
Joint probability: tensor(5.9372e-08, dtype=torch.bfloat16)
````

### PDF page 179 · printed page 154 · visual evidence

Page inventory records 0 embedded image placements and 37 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=179|View original page]]

### PDF page 180 · printed page 155 · b01

````text
	
155
Understanding token probability scores
````

### PDF page 180 · printed page 155 · b02

````text
Let’s try another text:
````

### PDF page 180 · printed page 155 · b03

````text
calc_next_token_probas(
        model, tokenizer, device=device,
        prompt="The capital of Germany is Bridge"
    )
````

### PDF page 180 · printed page 155 · b04

````text
This results in the following output:
````

### PDF page 180 · printed page 155 · b05

````text
Next-token probabilities: tensor([6.1512e-05, 4.6484e-01, 1.6724e-02,
7.3828e-01, 2.9802e-07], dtype=torch.bfloat16) 
Joint probability: tensor(1.0481e-13, dtype=torch.bfloat16)
````

### PDF page 180 · printed page 155 · b06

````text
Analyzing these results, the first response (ending in "Berlin") had a joint probabil­
ity (sequence likelihood) of 5.9372e-08, which is larger than the joint probability of 
the second response, 1.0481e-13. (In decimal form, 5.9372e-08 is 0.000000059372 and 
````

### PDF page 180 · printed page 155 · b07

````text
1.0481e-13 is 0.00000000000010481.)
These results make sense because the "Berlin" answer receives a higher sequence 
likelihood than the "Bridge" answer. Both values are extremely small because multi­
plying many probabilities less than one quickly produces numbers that approach zero. 
This makes raw likelihoods difficult to work with in practice, especially for longer 
sequences where underflow becomes a problem.
````

### PDF page 180 · printed page 155 · b08

````text
NOTE  These scores reflect the model’s internal likelihood, not a calibrated 
probability of correctness. In other words, they tell us how strongly the model 
prefers one answer over another under its own distribution, not whether the 
answer is actually true, correct, or useful. A high score means the answer fits 
the model’s learned patterns well, not that it is guaranteed to be right.
````

### PDF page 180 · printed page 155 · b09

````text
In the next section, we’ll modify this calculation with log probabilities, which will let us 
avoid these numerical issues and give us a more stable way to score entire sequences.
````

### PDF page 180 · printed page 155 · b10

````text
Probabilities vs. likelihoods
````

### PDF page 180 · printed page 155 · b11

````text
You may have noticed that we’ve used both the terms “probability” and “likelihood.” 
Is there a difference? In statistics, probabilities describe how likely an event is before 
we observe any data, and they must sum to one across all possible outcomes. Like­
lihoods, in contrast, measure how well a specific model explains observed data, and 
they are viewed as a function of the model’s weights or parameters, not the data. 
In short, probabilities predict data given a model, while likelihoods evaluate mod­
els given data. (For a more detailed example, see my article on probabilities versus 
likelihoods: “What is the difference between likelihood and probability?” at https://­
sebastianraschka.com/faq/docs/probability-vs-likelihood.html.)
````

### PDF page 180 · printed page 155 · b12

````text
In LLMs, the next-token probability is technically a probability, not a likelihood, 
because it comes from a normalized distribution over all possible next tokens that 
sums to one. In other words, the values in next_token_probas are probabilities, not 
````

### PDF page 180 · printed page 155 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=180|View original page]]

### PDF page 181 · printed page 156 · b01

````text
156
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 181 · printed page 156 · b02

````text
(continued)
````

### PDF page 181 · printed page 156 · b03

````text
likelihoods. They come directly from the model’s softmax over the vocabulary for each 
position, which is a normalized probability distribution.
````

### PDF page 181 · printed page 156 · b04

````text
The product, computed as the joint probability (torch.prod(next_token_probas)), 
is the model-assigned probability of the sequence. This quantity is often referred 
to as the sequence likelihood (especially when viewed as a function of the model 
parameters).
````

### PDF page 181 · printed page 156 · b05

````text
5.5	
From token probability scores to log probabilities
````

### PDF page 181 · printed page 156 · b06

````text
The token probabilities computed in the previous section can be used as a scoring 
function to rank different responses. As we saw, the probability scores can be very small, 
especially when multiplied to obtain the joint probability or sequence likelihood.
````

### PDF page 181 · printed page 156 · b07

````text
In this section, to avoid the numerical stability issues that often arise when working 
with such small values, we’ll apply logarithmic scaling (also called log scaling) to these 
probabilities, as shown in the overview in figure 5.13.
````

### PDF page 181 · printed page 156 · b08

````text
In the previous section, we calculated token
probabilities using the softmax function.
````

### PDF page 181 · printed page 156 · b09

````text
Load pretrained LLM
````

### PDF page 181 · printed page 156 · b10

````text
1
````

### PDF page 181 · printed page 156 · b11

````text
Rule-based score
Token probabilities
````

### PDF page 181 · printed page 156 · b12

````text
Logprob scoring
````

### PDF page 181 · printed page 156 · b13

````text
5
````

### PDF page 181 · printed page 156 · b14

````text
2
3
````

### PDF page 181 · printed page 156 · b15

````text
Token log probabilities
````

### PDF page 181 · printed page 156 · b16

````text
Self-refinement
````

### PDF page 181 · printed page 156 · b17

````text
4
````

### PDF page 181 · printed page 156 · b18

````text
6
````

### PDF page 181 · printed page 156 · b19

````text
In this section, we calculate log
probabilities, which are numerically more
stable than regular softmax probabilities.
````

### PDF page 181 · printed page 156 · b20

````text
Figure 5.13  Overview of moving from token probabilities to token log probabilities, which provide a 
numerically more stable basis for the log-probability scoring used later in self-refinement.
````

### PDF page 181 · printed page 156 · b21

````text
NOTE  This section focuses on applying a scaling transformation to the proba­
bilities from the previous section. Our overall goal is still to compute the token 
probabilities, or, in this case, log probabilities (which you’ll see soon).
````

### PDF page 181 · printed page 156 · b22

````text
Consider this simple example of computing probabilities for a selection of logit 
values:
````

### PDF page 181 · printed page 156 · visual evidence

Page inventory records 0 embedded image placements and 40 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=181|View original page]]

### PDF page 182 · printed page 157 · b01

````text
	
157
From token probability scores to log probabilities
````

### PDF page 182 · printed page 157 · b02

````text
torch.set_printoptions(precision=4, sci_mode=False)
logits = torch.linspace(-2, 2, steps=7)
probas = torch.softmax(logits, dim=-1)
print(probas)
````

### PDF page 182 · printed page 157 · b03

````text
The probability values are as follows:
````

### PDF page 182 · printed page 157 · b04

````text
tensor([0.0090, 0.0175, 0.0341, 0.0665, 0.1295, 0.2522, 0.4912])
````

### PDF page 182 · printed page 157 · b05

````text
We can turn them into log-probability scores via the torch.log function:
````

### PDF page 182 · printed page 157 · b06

````text
print(torch.log(probas))
````

### PDF page 182 · printed page 157 · b07

````text
These are the log-probability values:
````

### PDF page 182 · printed page 157 · b08

````text
tensor([-4.7109, -4.0442, -3.3776, -2.7109, -2.0442, -1.3776, -0.7109])
````

### PDF page 182 · printed page 157 · b09

````text
Instead of chaining torch.log(torch.softmax(...)), PyTorch also has an optimized 
````

### PDF page 182 · printed page 157 · b10

````text
Here, torch.log applies the natural logarithm, where 𝑙𝑜𝑔(0.0090) = –4.7109, and vice 
versa, 𝑒–4.7109 = 0.0090.
````

### PDF page 182 · printed page 157 · b11

````text
torch.log_softmax function that combines these two operations:
````

### PDF page 182 · printed page 157 · b12

````text
log_probas = torch.log_softmax(logits, dim=-1)
print(log_probas)
````

### PDF page 182 · printed page 157 · b13

````text
Similar to before, this returns the following:
````

### PDF page 182 · printed page 157 · b14

````text
tensor([-4.7109, -4.0442, -3.3776, -2.7109, -2.0442, -1.3776, -0.7109])
````

### PDF page 182 · printed page 157 · b15

````text
Note that log scaling changes only the magnitude of the values, not their ordering, so 
a sequence with a higher likelihood will always have a higher log likelihood as well. To 
see this visually, let’s plot the logits, probabilities, and log probabilities side by side.
````

### PDF page 182 · printed page 157 · b16

````text
Listing 5.6  Plotting logits, softmax probabilities, and log-softmax values
````

### PDF page 182 · printed page 157 · b17

````text
Plotting logits
````

### PDF page 182 · printed page 157 · b18

````text
Plotting softmax 
probabilities
````

### PDF page 182 · printed page 157 · b19

````text
plt.figure(figsize=(9, 4))
 
plt.subplot(1, 3, 1)
plt.bar(range(len(logits)), logits, color="C0", alpha=0.7)
plt.title("Logits")
plt.xlabel("Token index")
plt.ylabel("Value")
plt.grid(alpha=0.3)
 
plt.subplot(1, 3, 2)
plt.bar(range(len(probas)), probas, color="C1", alpha=0.7)
plt.title("torch.softmax(logits)")
plt.xlabel("Token index")
plt.ylabel("Probability")
````

### PDF page 182 · printed page 157 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=182|View original page]]

### PDF page 183 · printed page 158 · b01

````text
158
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 183 · printed page 158 · b02

````text
Plotting softmax 
probabilities
````

### PDF page 183 · printed page 158 · b03

````text
Plotting 
log-softmax 
values
````

### PDF page 183 · printed page 158 · b04

````text
plt.ylim(0, 1)
plt.grid(alpha=0.3)
 
plt.subplot(1, 3, 3)
plt.bar(range(len(log_probas)), log_probas, color="C2", alpha=0.7)
plt.title("torch.log_softmax(logits)")
plt.xlabel("Token index")
plt.ylabel("Log-probability")
plt.grid(alpha=0.3)
 
plt.tight_layout()
plt.savefig("logits_softmax_log_softmax.pdf")
plt.show()
````

### PDF page 183 · printed page 158 · b05

````text
The resulting plot is shown in figure 5.14. As you can see, the log probabilities have the 
same order as the logits and probability values. A larger logit corresponds to a larger 
probability and a less negative log probability. Smaller logits, in turn, produce smaller 
probabilities and more negative log probabilities.
````

### PDF page 183 · printed page 158 · b06

````text
Figure 5.14  Comparing logits, softmax probabilities, and log probabilities for a simple example. The log 
probabilities preserve the ordering of the probabilities.
````

### PDF page 183 · printed page 158 · b07

````text
In practical terms, higher probabilities are better because they indicate the model 
assigns more confidence to a token. For log probabilities, values closer to zero are better, 
since zero corresponds to a probability of one, while very negative values correspond to 
extremely small probabilities. This makes it easy to compare tokens: the least negative log 
probability is the most likely one, and the most negative log probability is the least likely.
````

### PDF page 183 · printed page 158 · b08

````text
While figure 5.14 illustrates the relationship between logits, probabilities, and log 
probabilities for a simple example, we can apply it to the probability values from the 
earlier "The capital of Germany is" prompt, as shown in figure 5.15.
````

### PDF page 183 · printed page 158 · visual evidence

Page inventory records 0 embedded image placements and 508 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=183|View original page]]

### PDF page 184 · printed page 159 · b01

````text
	
159
From token probability scores to log probabilities
````

### PDF page 184 · printed page 159 · b02

````text
Note that these
logit values can
be positive or
negative.
````

### PDF page 184 · printed page 159 · b03

````text
torch.softmax() 
````

### PDF page 184 · printed page 159 · b04

````text
2. Get scores 
    for the next 
    token.
````

### PDF page 184 · printed page 159 · b05

````text
LLM
````

### PDF page 184 · printed page 159 · b06

````text
785, 6722, 315, 9856, 374
785, 6722, 315, 9856, 374
````

### PDF page 184 · printed page 159 · b07

````text
The capital of Germany is 
he capital of Germany is
````

### PDF page 184 · printed page 159 · b08

````text
This largest
probability
value
corresponds
to the largest
logit value.
This largest
logprob value
corresponds to
the largest
probability
value.
````

### PDF page 184 · printed page 159 · b09

````text
1. Convert input
    text into token
    IDs and pass
    them to the LLM.
````

### PDF page 184 · printed page 159 · b10

````text
torch.log() 
````

### PDF page 184 · printed page 159 · b11

````text
n
The capital of Germany is Berlin
````

### PDF page 184 · printed page 159 · b12

````text
Bridge
Bridge
````

### PDF page 184 · printed page 159 · b13

````text
4
19874
````

### PDF page 184 · printed page 159 · b14

````text
19846
````

### PDF page 184 · printed page 159 · b15

````text
-1.7812
0
-15.0
````

### PDF page 184 · printed page 159 · b16

````text
Figure 5.15  How logits are converted to probabilities and log probabilities for next-token scoring. The correct 
next token ("Berlin") receives a high logit, which becomes a high probability and a less negative log probability, 
while unlikely candidates like "Bridge" map to very small probabilities and large negative log probabilities.
````

### PDF page 184 · printed page 159 · visual evidence

Page inventory records 0 embedded image placements and 1312 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=184|View original page]]

### PDF page 185 · printed page 160 · b01

````text
160
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 185 · printed page 160 · b02

````text
We use probabilities instead of logits because probabilities are normalized and easier 
to interpret as confidence values. Earlier, we also noted that log probabilities offer an 
additional benefit, since they allow more numerically stable calculations than working 
with raw probabilities.
````

### PDF page 185 · printed page 160 · b03

````text
The numerical stability comes from the fact that even very small probability scores 
map to log probabilities in a reasonable numeric range. Another reason is that mul­
tiplying many probabilities quickly drives the result toward zero, while taking the log 
turns this multiplication into addition, which avoids underflow and is much more sta­
ble for long sequences.
````

### PDF page 185 · printed page 160 · b04

````text
Figure 5.16 shows how the joint log probability (or sequence log likelihood) is com­
puted for the two example texts we used earlier. When we computed the regular joint 
probability score, we saw that both sequences had values close to zero. Now, with the 
joint log probability, we can see that even changing just the final token (for exam­
ple, "Berlin" versus "Bridge") results in a noticeably different total log probability 
(-16.6250 versus -29.8750).
````

### PDF page 185 · printed page 160 · b05

````text
Log-probability score for “of” given
“The capital” as input
````

### PDF page 185 · printed page 160 · b06

````text
In each row, the text
left of the box is the
input to the LLM.
````

### PDF page 185 · printed page 160 · b07

````text
The capital
````

### PDF page 185 · printed page 160 · b08

````text
The capital
````

### PDF page 185 · printed page 160 · b09

````text
-9.6875
````

### PDF page 185 · printed page 160 · b10

````text
-9.6875
````

### PDF page 185 · printed page 160 · b11

````text
The capital of
````

### PDF page 185 · printed page 160 · b12

````text
The capital of
````

### PDF page 185 · printed page 160 · b13

````text
-0.7695
````

### PDF page 185 · printed page 160 · b14

````text
-0.7695
````

### PDF page 185 · printed page 160 · b15

````text
The only value that
differs compared
to the left side
````

### PDF page 185 · printed page 160 · b16

````text
-4.0938
````

### PDF page 185 · printed page 160 · b17

````text
-4.0938
````

### PDF page 185 · printed page 160 · b18

````text
The capital of Germany
````

### PDF page 185 · printed page 160 · b19

````text
The capital of Germany
````

### PDF page 185 · printed page 160 · b20

````text
-0.3008
````

### PDF page 185 · printed page 160 · b21

````text
The capital of Germany is
````

### PDF page 185 · printed page 160 · b22

````text
The capital of Germany is
````

### PDF page 185 · printed page 160 · b23

````text
-0.3008
````

### PDF page 185 · printed page 160 · b24

````text
The capital of Germany is Berlin
-1.7812
````

### PDF page 185 · printed page 160 · b25

````text
The capital of Germany is Bridge
-15.0
````

### PDF page 185 · printed page 160 · b26

````text
-9.6875 + -0.7695 + -4.0938 + -0.3008 + -15.0
= -29.8750
````

### PDF page 185 · printed page 160 · b27

````text
-9.6875 + -0.7695 + -4.0938 + -0.3008
+ -1.7812 = -16.6250
````

### PDF page 185 · printed page 160 · b28

````text
Joint log probability of the
sequence “The capital of
Germany is Berlin”
````

### PDF page 185 · printed page 160 · b29

````text
Conditional log probability
of “Berlin” given “The capital
of Germany is”
````

### PDF page 185 · printed page 160 · b30

````text
Figure 5.16  How token-level log probabilities accumulate to form sequence log probabilities. Each row shows the 
log probability of the next token, given the preceding text. Summing these values results in the joint log probability 
of the full sequence.
````

### PDF page 185 · printed page 160 · b31

````text
Working with log probabilities
````

### PDF page 185 · printed page 160 · b32

````text
When we compute the joint probability of a sequence, we multiply many numbers 
between 0 and 1:
````

### PDF page 185 · printed page 160 · visual evidence

Page inventory records 0 embedded image placements and 88 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=185|View original page]]

### PDF page 186 · printed page 161 · b01

````text
	
161
From token probability scores to log probabilities
````

### PDF page 186 · printed page 161 · b02

````text
We can write the expanded form as follows:
````

### PDF page 186 · printed page 161 · b03

````text
These products quickly become extremely small, which is inconvenient and can cause 
numerical underflow. When numbers become too tiny, the computer may round them 
down to zero, and we lose useful information. To avoid this, we often work in log 
space. Taking the logarithm of the joint probability gives us this:
````

### PDF page 186 · printed page 161 · b04

````text
Using the fact that the logarithm of a product is the sum of the logarithms, this 
expands to
````

### PDF page 186 · printed page 161 · b05

````text
In other words, the log probability of a sequence is just the sum of the log probabili­
ties of its individual tokens. This is both numerically more stable and easier to work 
with. It also matches the values returned by torch.log_softmax, which provides the 
log probabilities directly.
````

### PDF page 186 · printed page 161 · b06

````text
Summing log probabilities is therefore the standard approach in machine learning 
and AI.
````

### PDF page 186 · printed page 161 · b07

````text
Implementing the token log probability function is straightforward because it requires 
only two small changes to the code in listing 5.6: changing torch.softmax to torch
````

### PDF page 186 · printed page 161 · b08

````text
.log_softmax and changing torch.prod to torch.sum.
````

### PDF page 186 · printed page 161 · b09

````text
WARNING  Using mismatched combinations, such as torch.softmax with 
````

### PDF page 186 · printed page 161 · b10

````text
torch.sum or torch.log_softmax with torch.prod, is technically possible but 
mathematically incorrect.
````

### PDF page 186 · printed page 161 · b11

````text
Listing 5.7  Calculating next-token log probabilities
````

### PDF page 186 · printed page 161 · b12

````text
We now use 
log_softmax.
````

### PDF page 186 · printed page 161 · b13

````text
@torch.inference_mode()
def calc_next_token_logprobas(model, tokenizer, prompt, device, show=True):
 
    token_ids = torch.tensor(tokenizer.encode(prompt), device=device)
 
    logits = model(token_ids.unsqueeze(0)).squeeze(0)
    all_logprobas = torch.log_softmax(logits, dim=-1)    
 
````

### PDF page 186 · printed page 161 · visual evidence

Page inventory records 0 embedded image placements and 196 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=186|View original page]]

### PDF page 187 · printed page 162 · b01

````text
162
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 187 · printed page 162 · b02

````text
    t_idx = torch.arange(0, token_ids.shape[0] - 1, device=device)
    next_ids = token_ids[1:]
    next_token_logprobas = all_logprobas[t_idx, next_ids]
````

### PDF page 187 · printed page 162 · b03

````text
We replace 
the product 
with a sum.
````

### PDF page 187 · printed page 162 · b04

````text
    sum_next_token_logprobas = torch.sum(next_token_logprobas)    
 
    if show:
        print("Next-token log-probabilities:", next_token_logprobas)
        print("Joint log-probability:", sum_next_token_logprobas)
    else:
        return next_token_logprobas, sum_next_token_logprobas
````

### PDF page 187 · printed page 162 · b05

````text
Let’s now try the updated function on the example prompts from earlier:
````

### PDF page 187 · printed page 162 · b06

````text
calc_next_token_logprobas(
        model, tokenizer, device=device,
        prompt="The capital of Germany is Berlin"
    )
````

### PDF page 187 · printed page 162 · b07

````text
The result is as follows:
````

### PDF page 187 · printed page 162 · b08

````text
Next-token log-probabilities: tensor([-9.6875, -0.7695, -4.0938,
-0.3008, -1.7812], dtype=torch.bfloat16) 
Joint log-probability: tensor(-16.6250, dtype=torch.bfloat16)
````

### PDF page 187 · printed page 162 · b09

````text
Now let’s try the second sequence:
````

### PDF page 187 · printed page 162 · b10

````text
calc_next_token_logprobas(
        model, tokenizer, device=device,
        prompt="The capital of Germany is Bridge"
    )
````

### PDF page 187 · printed page 162 · b11

````text
This returns the following:
````

### PDF page 187 · printed page 162 · b12

````text
Next-token log-probabilities: tensor([ -9.6875,  -0.7695,  -4.0938,
-0.3008, -15.0000], dtype=torch.bfloat16) 
Joint log-probability: tensor(-29.8750, dtype=torch.bfloat16)
````

### PDF page 187 · printed page 162 · b13

````text
As you can see, the difference between the "Berlin" and "Bridge" is now much more 
pronounced (-16.6250 and -29.8750), with "Berlin" scoring much higher (better).
````

### PDF page 187 · printed page 162 · b14

````text
5.6	
Scoring model confidence with log probabilities
````

### PDF page 187 · printed page 162 · b15

````text
The previous two sections explained the concepts of token probabilities and log 
probabilities in great detail. In this section, we’ll make slight modifications to the log-­
probability computation to develop a log-probability-based scorer function analogous 
to the heuristic scorer we developed at the beginning of this chapter (see figure 5.17).
````

### PDF page 187 · printed page 162 · b16

````text
The logprob scoring method we’ll develop is very similar to the procedure we cov­
ered in the previous section. We’ll make two main modifications. First, we’ll exclude the 
prompt from the score calculation and calculate the score only for the answer tokens. 
````

### PDF page 187 · printed page 162 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=187|View original page]]

### PDF page 188 · printed page 163 · b01

````text
	
163
Scoring model confidence with log probabilities
````

### PDF page 188 · printed page 163 · b02

````text
In this section, we prepare a scoring
function to calculate the log-probability
scores of the LLM answers.
````

### PDF page 188 · printed page 163 · b03

````text
Load pretrained LLM
````

### PDF page 188 · printed page 163 · b04

````text
1
````

### PDF page 188 · printed page 163 · b05

````text
Rule-based score
Token probabilities
````

### PDF page 188 · printed page 163 · b06

````text
Logprob scoring
````

### PDF page 188 · printed page 163 · b07

````text
5
````

### PDF page 188 · printed page 163 · b08

````text
2
3
````

### PDF page 188 · printed page 163 · b09

````text
Token log probabilities
````

### PDF page 188 · printed page 163 · b10

````text
Self-refinement
````

### PDF page 188 · printed page 163 · b11

````text
4
````

### PDF page 188 · printed page 163 · b12

````text
6
````

### PDF page 188 · printed page 163 · b13

````text
In the previous sections, we covered how
to calculate the token probability and
log-probability scores.
````

### PDF page 188 · printed page 163 · b14

````text
Figure 5.17  This section implements a logprob scorer based on token log probabilities, which we’ll use 
in the self-refinement method later in this chapter.
````

### PDF page 188 · printed page 163 · b15

````text
Second, we’ll average (instead of sum) the token log probabilities so that it is fairer to 
compare two sequences of different lengths. The updated calculation with these two 
modifications is shown in figure 5.18.
````

### PDF page 188 · printed page 163 · b16

````text
For illustration, let’s implement the two modifications shown in figure 5.18 using the 
````

### PDF page 188 · printed page 163 · b17

````text
calc_next_token_logprobas function from listing 5.7. For example, suppose we have 
the following prompt and answer:
````

### PDF page 188 · printed page 163 · b18

````text
example_prompt = "What is the capital of Germany?"
example_answer = " The capital of Germany is Berlin."
 
next_token_logprobas, sum_next_token_logprobas = calc_next_token_logprobas(
        model, tokenizer, device=device,
        prompt=example_prompt+example_answer,
        show=False
    )
 
print("Next-token logprobas:", next_token_logprobas)
print("Joint log-probability:", sum_next_token_logprobas)
````

### PDF page 188 · printed page 163 · b19

````text
This prints the following output. (Note that the tensor contains scores for the prompt 
token as well, which is why the numbers appear different from figure 5.18. This will 
become clearer as you read on.)
````

### PDF page 188 · printed page 163 · b20

````text
Next-token logprobas: tensor([-0.4512, -0.3418, -8.3125, -0.3906,
-3.8125, -3.0469, -1.1719,  0.0000, -0.0155,  0.0000, 
-0.0078, -0.0752, -0.1582], dtype=torch.bfloat16) 
Joint log-probability: tensor(-17.7500, dtype=torch.bfloat16)
````

### PDF page 188 · printed page 163 · visual evidence

Page inventory records 0 embedded image placements and 38 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=188|View original page]]

### PDF page 189 · printed page 164 · b01

````text
164
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 189 · printed page 164 · b02

````text
What is the capital of Germany?
````

### PDF page 189 · printed page 164 · b03

````text
Response:
````

### PDF page 189 · printed page 164 · b04

````text
The
````

### PDF page 189 · printed page 164 · b05

````text
-1.1719
````

### PDF page 189 · printed page 164 · b06

````text
Include the prompt to calculate
the log probability for the next token.
````

### PDF page 189 · printed page 164 · b07

````text
What is the capital of Germany?
````

### PDF page 189 · printed page 164 · b08

````text
The capital
````

### PDF page 189 · printed page 164 · b09

````text
0.0000
````

### PDF page 189 · printed page 164 · b10

````text
What is the capital of Germany?
````

### PDF page 189 · printed page 164 · b11

````text
The capital of
````

### PDF page 189 · printed page 164 · b12

````text
-0.0155
````

### PDF page 189 · printed page 164 · b13

````text
What is the capital of Germany?
````

### PDF page 189 · printed page 164 · b14

````text
The capital of Germany
````

### PDF page 189 · printed page 164 · b15

````text
0.0000
````

### PDF page 189 · printed page 164 · b16

````text
What is the capital of Germany?
````

### PDF page 189 · printed page 164 · b17

````text
-0.0078
````

### PDF page 189 · printed page 164 · b18

````text
The capital of Germany is
````

### PDF page 189 · printed page 164 · b19

````text
What is the capital of Germany?
````

### PDF page 189 · printed page 164 · b20

````text
-0.0752
````

### PDF page 189 · printed page 164 · b21

````text
The capital of Germany is Berlin
````

### PDF page 189 · printed page 164 · b22

````text
What is the capital of Germany?
````

### PDF page 189 · printed page 164 · b23

````text
-0.1582
````

### PDF page 189 · printed page 164 · b24

````text
The capital of Germany is Berlin.
````

### PDF page 189 · printed page 164 · b25

````text
(-1.1719 + 0.0000 + -0.01550 + 0.0000 +
-0.0078 + -0.0752 + -0.1582) / 7
= -0.2041
````

### PDF page 189 · printed page 164 · b26

````text
Average log probability of
the sequence “The capital
of Germany is Berlin.”
````

### PDF page 189 · printed page 164 · b27

````text
Divide by the number of
values to calculate the
average log probability
(also known as the
“per-token log-likelihood”).
````

### PDF page 189 · printed page 164 · b28

````text
Figure 5.18  The modified logprob scoring procedure. The prompt tokens are excluded from the 
calculation, and only the log probabilities of the answer tokens are collected. These values are then 
averaged to obtain a length-normalized score, allowing us to compare answers of different lengths fairly.
````

### PDF page 189 · printed page 164 · b29

````text
We can then calculate the number of answer tokens with the following code, which 
yields 7:
````

### PDF page 189 · printed page 164 · b30

````text
print(len(tokenizer.encode(example_answer)))
````

### PDF page 189 · printed page 164 · b31

````text
Then, to calculate the average log probability over the answer tokens, as shown in fig­
ure 5.18, we need to average over those seven answer tokens:
````

### PDF page 189 · printed page 164 · b32

````text
last_7 = next_token_logprobas[-7:]
print(last_7)
print(torch.mean(last_7))
````

### PDF page 189 · printed page 164 · visual evidence

Page inventory records 0 embedded image placements and 28 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=189|View original page]]

### PDF page 190 · printed page 165 · b01

````text
	
165
Scoring model confidence with log probabilities
````

### PDF page 190 · printed page 165 · b02

````text
This prints:
tensor([-1.1719,  0.0000, -0.0155,  0.0000, -0.0078, -0.0752, -0.1582], 
       dtype=torch.bfloat16)
tensor(-0.2041, dtype=torch.bfloat16) 
````

### PDF page 190 · printed page 165 · b03

````text
We can see that the resulting average, -0.2041, is similar to what’s shown in figure 5.18.
````

### PDF page 190 · printed page 165 · b04

````text
We can combine the calc_next_token_logprobas code with this calculation into a 
new function, avg_logprob_answer.
````

### PDF page 190 · printed page 165 · b05

````text
Listing 5.8  Average log-probability scoring for answer tokens
````

### PDF page 190 · printed page 165 · b06

````text
Encode prompt and answer tokens 
separately to get the prompt length later.
````

### PDF page 190 · printed page 165 · b07

````text
Same as in calc_next_
token_logprobas before
````

### PDF page 190 · printed page 165 · b08

````text
Index range for positions 
corresponding to answer tokens
````

### PDF page 190 · printed page 165 · b09

````text
@torch.inference_mode()
def avg_logprob_answer(model, tokenizer, prompt, answer, device="cpu"):
 
    prompt_ids = tokenizer.encode(prompt)  
    answer_ids = tokenizer.encode(answer)  
    full_ids = torch.tensor(prompt_ids + answer_ids, device=device)
 
    logits = model(full_ids.unsqueeze(0)).squeeze(0)  
    logprobs = torch.log_softmax(logits, dim=-1)      
 
    start = len(prompt_ids) - 1  
    end = full_ids.shape[0] - 1  
 
````

### PDF page 190 · printed page 165 · b10

````text
Same as before, except 
for using start and end
````

### PDF page 190 · printed page 165 · b11

````text
    t_idx = torch.arange(start, end, device=device)
    next_tokens = full_ids[start + 1 : end + 1]
    next_token_logps = logprobs[t_idx, next_tokens]
 
````

### PDF page 190 · printed page 165 · b12

````text
Average over the answer token scores.
````

### PDF page 190 · printed page 165 · b13

````text
    return torch.mean(next_token_logps)
````

### PDF page 190 · printed page 165 · b14

````text
The avg_logprob_answer function is similar to the calc_next_token_logprobas func­
tion in listing 5.7, except that we calculate logprobs only for the answer tokens rather 
than for the whole sequence, including the prompt, and we average the calculated 
logprob values instead of summing them.
````

### PDF page 190 · printed page 165 · b15

````text
Let’s apply this new function to the prompt and answer from earlier in this section:
````

### PDF page 190 · printed page 165 · b16

````text
score_1 = avg_logprob_answer(
    model, tokenizer,
    prompt="What is the capital of Germany?",
    answer=" The capital of Germany is Berlin.",
    device=device
)
print(score_1)
````

### PDF page 190 · printed page 165 · b17

````text
This returns -0.2041, as before, which indicates that we implemented the function cor­
rectly. We can now also apply this function to the nonsensical "Bridge" answer:
````

### PDF page 190 · printed page 165 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=190|View original page]]

### PDF page 191 · printed page 166 · b01

````text
166
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 191 · printed page 166 · b02

````text
score_2 = avg_logprob_answer(
    model, tokenizer,
    prompt="What is the capital of Germany?",
    answer=" The capital of Germany is Bridge.",
    device=device
)
print(score_2)
````

### PDF page 191 · printed page 166 · b03

````text
The resulting score here is -3.8906, which is much lower than the "Berlin" score, as 
expected.
````

### PDF page 191 · printed page 166 · b04

````text
With the average logprob scoring function now in place, we could also calculate 
the scores for the MATH-500 prompt (prompt_cot) we defined at the beginning of this 
chapter and the responses we stored as response_1 and response_2. I’ll leave that to you 
as an exercise.
````

### PDF page 191 · printed page 166 · b05

````text
We’ve spent a lot of time in this chapter going through the concepts of next-token 
probability and log-probability scoring. One reason for doing so is that we can use these 
as scorers in the upcoming section on self-refinement. A second reason is that the con­
cept of log probabilities will also be relevant when we implement the reinforcement 
learning with verifiable rewards training in the next chapter.
````

### PDF page 191 · printed page 166 · b06

````text
At the same time, it is important not to assume logprob scoring can be a universal 
fix. Because it measures what the model itself strongly prefers, logprob scoring can still 
favor confident mistakes over correct but less strongly preferred answers. In practice, 
logprob scoring is best viewed as one useful scoring signal among several, not as a guar­
anteed tiebreaker.
````

### PDF page 191 · printed page 166 · b07

````text
Exercise 5.3: Using the logprob scorer as a tiebreaker in self-consistency
````

### PDF page 191 · printed page 166 · b08

````text
Using the logprob scorer instead of the heuristic scorer in exercise 5.1, extend the 
self-consistency implementation (self_consistency_vote) from the previous chapter 
(listing 4.17) so it can handle ties among candidate answers. Then run the two imple­
mentations on a subset of the MATH-500 dataset to see which tiebreaking method 
performs better.
````

### PDF page 191 · printed page 166 · b09

````text
Exercise 5.4: Using the logprob scorer in a best-of-N setup
````

### PDF page 191 · printed page 166 · b10

````text
Extend the self-consistency implementation so that the final answer is chosen using 
the logprob scorer (avg_logprob_answer) rather than the heuristic scorer or majority 
voting, as in exercise 5.2. Then run the different implementations on a subset of the 
MATH-500 dataset to see which tiebreaking method performs better.
````

### PDF page 191 · printed page 166 · b11

````text
Tip: You don’t need to modify the self_consistency_vote function itself to apply the 
tiebreaking. You can apply tiebreaking to the results dictionary returned by self_
consistency_vote, which is used inside the evaluate_math500_stream function from 
listing 3.15.
````

### PDF page 191 · printed page 166 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=191|View original page]]

### PDF page 192 · printed page 167 · b01

````text
	
167
Self-refinement through iterative feedback
````

### PDF page 192 · printed page 167 · b02

````text
5.7	
Self-refinement through iterative feedback
````

### PDF page 192 · printed page 167 · b03

````text
Having introduced several methods for scoring LLM answers, let’s now get to the core 
inference-scaling technique of this chapter, self-refinement (figure 5.19). We’ll first intro­
duce self-refinement and walk through the process manually. In the next section, as 
shown in figure 5.19, we’ll automate the self-refinement loop and add support for the 
scoring methods developed earlier in the chapter (the heuristic scorer and the average 
logprob scorer).
````

### PDF page 192 · printed page 167 · b04

````text
Load pretrained LLM
````

### PDF page 192 · printed page 167 · b05

````text
1
````

### PDF page 192 · printed page 167 · b06

````text
Rule-based score
Token probabilities
````

### PDF page 192 · printed page 167 · b07

````text
Logprob scoring
````

### PDF page 192 · printed page 167 · b08

````text
5
````

### PDF page 192 · printed page 167 · b09

````text
2
3
````

### PDF page 192 · printed page 167 · b10

````text
Token log probabilities
````

### PDF page 192 · printed page 167 · b11

````text
Self-refinement
````

### PDF page 192 · printed page 167 · b12

````text
4
````

### PDF page 192 · printed page 167 · b13

````text
6
````

### PDF page 192 · printed page 167 · b14

````text
We’ll now code the self-refinement
method, which will make use of the
logprob scorer we developed previously.
````

### PDF page 192 · printed page 167 · b15

````text
Figure 5.19  The final step in our workflow, where the logprob scorer we developed earlier is used in the 
self-refinement method
````

### PDF page 192 · printed page 167 · b16

````text
Self-refinement is a technique in which the LLM analyzes and refines its own answers. 
As shown in figure 5.20, the LLM starts with an initial answer to the prompt, as in regu­
lar LLM usage. Then it critiques the answer and refines it.
````

### PDF page 192 · printed page 167 · b17

````text
The self-refinement procedure in figure 5.20 may look complicated at first, but it’s 
essentially just a sequential application of the text generation function to different 
prompts and inputs. Let’s walk through it step by step with a code example.
````

### PDF page 192 · printed page 167 · b18

````text
NOTE  In this example, we won’t use chain-of-thought prompting. In practice, 
though, you can combine self-refinement with chain-of-thought prompting 
when working with a base model.
````

### PDF page 192 · printed page 167 · b19

````text
We’ll start with the base prompt and the answer (steps 1 and 2 in figure 5.20), based on 
the code from section 5.2.
````

### PDF page 192 · printed page 167 · visual evidence

Page inventory records 0 embedded image placements and 37 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=192|View original page]]

### PDF page 193 · printed page 168 · b01

````text
168
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 193 · printed page 168 · b02

````text
Similar to using a regular LLM, we feed a prompt
to the LLM, which responds with an answer.
````

### PDF page 193 · printed page 168 · b03

````text
1
````

### PDF page 193 · printed page 168 · b04

````text
2
````

### PDF page 193 · printed page 168 · b05

````text
Prompt
````

### PDF page 193 · printed page 168 · b06

````text
\boxed{18}
````

### PDF page 193 · printed page 168 · b07

````text
Half the value of 3x-9 is
x+37. What is the value of x?
LLM
````

### PDF page 193 · printed page 168 · b08

````text
Initial answer
````

### PDF page 193 · printed page 168 · b09

````text
Next, we have the
LLM write a critique
of its previous answer.
````

### PDF page 193 · printed page 168 · b10

````text
Critique prompt
````

### PDF page 193 · printed page 168 · b11

````text
3
4
````

### PDF page 193 · printed page 168 · b12

````text
raw_prompt }
````

### PDF page 193 · printed page 168 · b13

````text
Draft answer: {draft}
````

### PDF page 193 · printed page 168 · b14

````text
LLM
````

### PDF page 193 · printed page 168 · b15

````text
The question seems to be asking for the
value of x ...
However, the question itself is incomplete.
... is incorrect because it doesn't match
the equation.
````

### PDF page 193 · printed page 168 · b16

````text
Write a short critique and bullet-point fix
plan (under ~120 words).
````

### PDF page 193 · printed page 168 · b17

````text
Fix plan: ...
````

### PDF page 193 · printed page 168 · b18

````text
Critique:
````

### PDF page 193 · printed page 168 · b19

````text
Critique
````

### PDF page 193 · printed page 168 · b20

````text
Refine prompt
````

### PDF page 193 · printed page 168 · b21

````text
5
6
````

### PDF page 193 · printed page 168 · b22

````text
Revise the answer using the critique.
End with a final boxed result: \boxed{ANSWER}
````

### PDF page 193 · printed page 168 · b23

````text
...
Critique:
The question asks for the value of ...
````

### PDF page 193 · printed page 168 · b24

````text
}
````

### PDF page 193 · printed page 168 · b25

````text
LLM
````

### PDF page 193 · printed page 168 · b26

````text
}
````

### PDF page 193 · printed page 168 · b27

````text
Question: raw_prompt
Previous answer: {draft
Critique: {critique}
````

### PDF page 193 · printed page 168 · b28

````text
Revised answer:
````

### PDF page 193 · printed page 168 · b29

````text
Fix plan:
1. Rewrite the equation as ...
...
Revised answer: \( \boxed{83} \)
````

### PDF page 193 · printed page 168 · b30

````text
Revised answer
````

### PDF page 193 · printed page 168 · b31

````text
Using the critique,
the LLM refines its
own answer.
````

### PDF page 193 · printed page 168 · b32

````text
Figure 5.20  The self-refinement process. The LLM first produces an initial answer to the prompt, and then 
receives a critique prompt that asks it to analyze its own response and produce a short critique with a plan to refine 
the answer. In the final step, the model is given a refine prompt that contains the original question, its draft answer, 
and the critique, and it generates a revised answer that incorporates the suggested improvements.
````

### PDF page 193 · printed page 168 · b33

````text
Listing 5.9  Base prompt and answer
````

### PDF page 193 · printed page 168 · b34

````text
raw_prompt = (
    "Half the value of $3x-9$ is $x+37$. "
    "What is the value of $x$?"
)
prompt = render_prompt(raw_prompt)
 
torch.manual_seed(123)
````

### PDF page 193 · printed page 168 · visual evidence

Page inventory records 0 embedded image placements and 61 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=193|View original page]]

### PDF page 194 · printed page 169 · b01

````text
	
169
Self-refinement through iterative feedback
````

### PDF page 194 · printed page 169 · b02

````text
initial_response = generate_text_stream_concat_flex(
    model, tokenizer, prompt, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_top_p_stream_cache,
    temperature=0.7,
    top_p=0.9, 
)
````

### PDF page 194 · printed page 169 · b03

````text
The LLM responds with " \boxed{18}", which is incorrect (the correct answer is 83).
````

### PDF page 194 · printed page 169 · b04

````text
Next, we have the LLM critique the answer. To do this, we write a critique prompt 
that includes the original question (raw_prompt) and the answer (draft), as shown in 
steps 3 and 4 in figure 5.20. 
````

### PDF page 194 · printed page 169 · b05

````text
Listing 5.10  Critique prompt and refinement plan
````

### PDF page 194 · printed page 169 · b06

````text
def make_critique_prompt(raw_prompt, draft):
    return (
        "You are a meticulous reviewer. Identify logical errors, missing "
        "steps, or arithmetic mistakes. If the answer seems correct, "
        "say so briefly. Then propose a concise plan to fix issues.\n\n"
        f"Question:\n{raw_prompt}\n\n"
        f"Draft answer:\n{draft}\n\n"
        "Write a short critique and bullet-point fix plan "
        "(under ~120 words).\n"
        "Critique:"
    )
 
 
critique_prompt = make_critique_prompt(raw_prompt, initial_response)
torch.manual_seed(123)
critique = generate_text_stream_concat_flex(
    model, tokenizer, critique_prompt, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_top_p_stream_cache,
    temperature=0.7,
    top_p=0.9, 
)
````

### PDF page 194 · printed page 169 · b07

````text
The preceding critique prompt lets the LLM write an elaborate critique that even con­
tains the correct answer itself:
````

### PDF page 194 · printed page 169 · b08

````text
 The question seems to have a logical error in its setup. The statement 
````

### PDF page 194 · printed page 169 · b09

````text
"Half the value of $3x-9$ is $x+37$" is incorrect because half of $3x-
9$ should be $(3x-9)/2$, not $3x-9$. The equation should be $\frac{1}{2}
(3x-9) = x + 37$. 
 
Fix Plan: 
1. Correct the equation to $\frac{1}{2}(3x-9) = x + 37$. 
2. Multiply both sides by 2 to eliminate the fraction: $3x - 9 = 2(x + 37)$. 
3. Distribute the 2 on the right side: $3x - 9 = 2x + 74$. 
4. Subtract $2x$ from both sides: $x - 9 = 74$. 
5. Add 9 to both sides: $x = 83$.
````

### PDF page 194 · printed page 169 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=194|View original page]]

### PDF page 195 · printed page 170 · b01

````text
170
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 195 · printed page 170 · b02

````text
 Note that the critique can contain factual errors. For instance, it says "The question 
````

### PDF page 195 · printed page 170 · b03

````text
itself is incomplete", which is not true, yet it still proceeds with a correct plan for a 
fix. This is important because, in self-refinement, a critique can be useful even if parts 
of it are wrong, as long as it pushes the model toward a better revision overall.
````

### PDF page 195 · printed page 170 · b04

````text
Finally, we use this refinement prompt to revise the original answer (steps 5 and 6 in 
figure 5.20).
````

### PDF page 195 · printed page 170 · b05

````text
Listing 5.11  Answer refinement
````

### PDF page 195 · printed page 170 · b06

````text
def make_refine_prompt(raw_prompt, draft, critique):
    return (
        "Revise the answer using the critique. Keep it concise and "
        "end with a final boxed result: \\boxed{ANSWER}\n\n"
        f"Question:\n{raw_prompt}\n\n"
        f"Previous answer:\n{draft}\n\n"
        f"Critique:\n{critique}\n\n"
        "Revised answer:"
    )
 
refine_prompt = make_refine_prompt(raw_prompt, initial_response, critique)
torch.manual_seed(123)
revised_answer = generate_text_stream_concat_flex(
    model, tokenizer, refine_prompt, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_top_p_stream_cache,
    temperature=0.7,
    top_p=0.9, 
)
````

### PDF page 195 · printed page 170 · b07

````text
While the base model is not the best instruction follower, the refinement prompt gets 
the LLM to generate the correct answer:
````

### PDF page 195 · printed page 170 · b08

````text
...
 \boxed{83} 
Final result: The value of $x$ is \boxed{83}.
````

### PDF page 195 · printed page 170 · b09

````text
This example illustrates a single refinement loop. In practice, it’s common to repeat 
this loop for multiple iterations. Next, we’ll code a function to automate this process.
````

### PDF page 195 · printed page 170 · b10

````text
5.8	
Coding the self-refinement loop
````

### PDF page 195 · printed page 170 · b11

````text
We’ll now package the previous section’s manual self-refinement steps into a conve­
nient function, simplifying the use of self-refinement and allowing the process to be 
repeated for a fixed number of iterations.
````

### PDF page 195 · printed page 170 · b12

````text
In addition, the function will support plugging in the scoring methods we developed 
earlier in the chapter (heuristic scoring and logprob scoring) to compute a score for 
each answer (figure 5.21). This score can then be used to decide whether a refined 
answer should be accepted.
````

### PDF page 195 · printed page 170 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=195|View original page]]

### PDF page 196 · printed page 171 · b01

````text
	
171
Coding the self-refinement loop
````

### PDF page 196 · printed page 171 · b02

````text
1
````

### PDF page 196 · printed page 171 · b03

````text
2
````

### PDF page 196 · printed page 171 · b04

````text
Prompt
````

### PDF page 196 · printed page 171 · b05

````text
\boxed{14}
````

### PDF page 196 · printed page 171 · b06

````text
LLM
````

### PDF page 196 · printed page 171 · b07

````text
Scorer
````

### PDF page 196 · printed page 171 · b08

````text
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 196 · printed page 171 · b09

````text
Initial answer
````

### PDF page 196 · printed page 171 · b10

````text
-1.258 
````

### PDF page 196 · printed page 171 · b11

````text
We score the LLM’s
answer.
````

### PDF page 196 · printed page 171 · b12

````text
Critique prompt
````

### PDF page 196 · printed page 171 · b13

````text
4
````

### PDF page 196 · printed page 171 · b14

````text
3
````

### PDF page 196 · printed page 171 · b15

````text
Question: raw_prompt
}
````

### PDF page 196 · printed page 171 · b16

````text
Draft answer: {draft
}
````

### PDF page 196 · printed page 171 · b17

````text
LLM
````

### PDF page 196 · printed page 171 · b18

````text
The question seems to be asking for the
value of x ...
However, the question itself is incomplete.
... is incorrect because it doesn't match
the equation.
````

### PDF page 196 · printed page 171 · b19

````text
Write a short critique and bullet-point fix
plan (under ~120 words).
````

### PDF page 196 · printed page 171 · b20

````text
Fix plan: ...
````

### PDF page 196 · printed page 171 · b21

````text
Critique:
````

### PDF page 196 · printed page 171 · b22

````text
Critique
````

### PDF page 196 · printed page 171 · b23

````text
Refine prompt
````

### PDF page 196 · printed page 171 · b24

````text
5
````

### PDF page 196 · printed page 171 · b25

````text
6
````

### PDF page 196 · printed page 171 · b26

````text
Revise the answer using the critique.
End with a final boxed result: \boxed{ANSWER}
````

### PDF page 196 · printed page 171 · b27

````text
...
Critique:
The question asks for the value of ...
````

### PDF page 196 · printed page 171 · b28

````text
}
````

### PDF page 196 · printed page 171 · b29

````text
LLM
````

### PDF page 196 · printed page 171 · b30

````text
Scorer
````

### PDF page 196 · printed page 171 · b31

````text
}
````

### PDF page 196 · printed page 171 · b32

````text
Question: raw_prompt
Previous answer: {draft
Critique: {critique}
````

### PDF page 196 · printed page 171 · b33

````text
Revised answer:
````

### PDF page 196 · printed page 171 · b34

````text
Fix plan:
1. Rewrite the equation as ...
...
Revised answer: \( \boxed{83} \)
````

### PDF page 196 · printed page 171 · b35

````text
-0.377
````

### PDF page 196 · printed page 171 · b36

````text
Revised answer
````

### PDF page 196 · printed page 171 · b37

````text
We also score the revised
answer and only accept it
if its score is better than
the previous score.
````

### PDF page 196 · printed page 171 · b38

````text
Figure 5.21  The self-refinement loop with optional scoring. The model produces an initial answer, then critiques it, 
and generates a revised answer based on the critique. Both answers can be evaluated with scoring functions (such 
as logprob scoring), and the revised answer is only accepted if its score improves on the previous one.
````

### PDF page 196 · printed page 171 · b39

````text
In figure 5.21, the revised answer receives a higher logprob score (-0.377) than the 
initial answer (-1.258), which makes it reasonable to accept the revision. In practice, 
self-refinement can also produce worse answers, especially when it’s run for multiple 
iterations. The scorer therefore provides a way to decide whether a revised answer rep­
resents an improvement.
````

### PDF page 196 · printed page 171 · b40

````text
NOTE  Scoring does not always improve the results. Whether you should use 
a scorer in self-refinement, and which one you should use, depends on the 
LLM. You can determine this by experimenting on a benchmark dataset like 
MATH-500.
````

### PDF page 196 · printed page 171 · visual evidence

Page inventory records 0 embedded image placements and 107 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=196|View original page]]

### PDF page 197 · printed page 172 · b01

````text
172
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 197 · printed page 172 · b02

````text
The complete code, which combines the steps from the previous section and adds an 
````

### PDF page 197 · printed page 172 · b03

````text
iterations parameter and a scoring function (score_fn) option, is shown in the fol­
lowing listing.
````

### PDF page 197 · printed page 172 · b04

````text
Listing 5.12  Self-refinement with multiple iterations and scoring support
````

### PDF page 197 · printed page 172 · b05

````text
Initial response 
(draft)
````

### PDF page 197 · printed page 172 · b06

````text
Run for one or more iterations.
````

### PDF page 197 · printed page 172 · b07

````text
Critique the response.
````

### PDF page 197 · printed page 172 · b08

````text
def self_refinement_loop(
    model,
    tokenizer,
    raw_prompt,
    device,
    iterations=2,
    max_response_tokens=2048,
    max_critique_tokens=256,
    score_fn=None,
    prompt_renderer=render_prompt,
    prompt_suffix="",
    verbose=False,
    temperature=0.7,
    top_p=0.9,
):
    steps = []
 
    prompt = prompt_renderer(raw_prompt) + prompt_suffix 
    current_full = generate_text_stream_concat_flex(
        model=model,
        tokenizer=tokenizer,
        prompt=prompt,
        device=device,
        max_new_tokens=max_response_tokens,
        verbose=False,
        generate_func=generate_text_top_p_stream_cache,
        temperature=temperature,
        top_p=top_p,
    )
 
    current_extracted = extract_final_candidate(
        current_full, fallback="number_then_full"
    )
    if score_fn:
        current_score = score_fn(answer=current_full, prompt=prompt)
    else:
        current_score = 0.0
 
    for it in range(iterations):     
        draft_before_full = current_full
        draft_before_extracted = current_extracted
        score_before = current_score
 
        critique_prompt = make_critique_prompt(        
            raw_prompt, draft_before_full
        )
        critique_full = generate_text_stream_concat_flex(
            model=model,
````

### PDF page 197 · printed page 172 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=197|View original page]]

### PDF page 198 · printed page 173 · b01

````text
	
173
Coding the self-refinement loop
````

### PDF page 198 · printed page 173 · b02

````text
Refine the response.
````

### PDF page 198 · printed page 173 · b03

````text
Log the results.
````

### PDF page 198 · printed page 173 · b04

````text
            tokenizer=tokenizer,
            prompt=critique_prompt,
            device=device,
            max_new_tokens=max_critique_tokens,
            verbose=False,
            generate_func=generate_text_top_p_stream_cache,
            temperature=temperature,
            top_p=top_p,
        )
 
        refine_prompt = make_refine_prompt(         
            raw_prompt, draft_before_full, critique_full
        )
        revised_full = generate_text_stream_concat_flex(
            model=model,
            tokenizer=tokenizer,
            prompt=refine_prompt,
            device=device,
            max_new_tokens=max_response_tokens,
            verbose=False,
            generate_func=generate_text_top_p_stream_cache,
            temperature=temperature,
            top_p=top_p,
        )
 
        revised_extracted = extract_final_candidate(
            revised_full, fallback="number_then_full"
        )
        if score_fn:
            revised_score = score_fn(
                answer=revised_full, prompt=prompt
            )
        else:
            revised_score = 0.0
        
        step = {         
            "iteration": it + 1,
            "draft_full": draft_before_full,
            "draft_extracted": draft_before_extracted,
            "critique": critique_full,
            "revised_full": revised_full,
            "revised_extracted": revised_extracted,
            "score_before": score_before,
            "score_after": revised_score,
        }
        steps.append(step)
 
        if verbose:
            print(
                f"[Refinement {it+1}/{iterations}]"
                f"\nCurrent: {draft_before_extracted}"
                f"\nRevised: {revised_extracted}"
                f"\nScore before: {score_before:.3f}"
                f"\nScore after: {revised_score:.3f}"
                f"\n{'=' * 25}\n"
            )
 
````

### PDF page 198 · printed page 173 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=198|View original page]]

### PDF page 199 · printed page 174 · b01

````text
174
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 199 · printed page 174 · b02

````text
Accept revised response 
if it’s not worse.
````

### PDF page 199 · printed page 174 · b03

````text
        if revised_score >= current_score:         
            current_full = revised_full
            current_extracted = revised_extracted
            current_score = revised_score
 
    return {
        "final_full": current_full,
        "final_extracted": current_extracted,
        "steps": steps,
    }
````

### PDF page 199 · printed page 174 · b04

````text
The self_refinement_loop function runs the self-refinement procedure from the pre­
vious section for one or more iterations (for it in range(iterations)). At the end of 
each iteration, it compares the revised score to the current score (revised_score >= 
````

### PDF page 199 · printed page 174 · b05

````text
current_score) and keeps the revised answer only if its score is equal or higher.
````

### PDF page 199 · printed page 174 · b06

````text
Using a scoring function is optional. When score_fn=None (the default), the score 
is always set to 0.0. Since 0.0 >= 0.0 evaluates to True, the most recent answer is always 
accepted when running multiple refinement iterations.
````

### PDF page 199 · printed page 174 · b07

````text
Then we run the self-refinement loop using the average logprob scorer, avg_logprob_
````

### PDF page 199 · printed page 174 · b08

````text
answer. This function, shown in listing 5.8, takes several arguments (model, tokenizer, 
````

### PDF page 199 · printed page 174 · b09

````text
prompt, answer, and device). As you can see in the previous listing, the scoring function 
is called with only two arguments:
````

### PDF page 199 · printed page 174 · b10

````text
# ...
        if score_fn:
            revised_score = score_fn(
                answer=revised_full, prompt=prompt
            )
# ...
````

### PDF page 199 · printed page 174 · b11

````text
To make avg_logprob_answer compatible with this score_fn call, we can use the 
````

### PDF page 199 · printed page 174 · b12

````text
partial function from Python’s built-in functools module to prespecify the remaining 
arguments.
````

### PDF page 199 · printed page 174 · b13

````text
Listing 5.13  Creating an average log-probability scorer
````

### PDF page 199 · printed page 174 · b14

````text
from functools import partial
 
avg_logprob_score = partial(
    avg_logprob_answer,
    model=model,
    tokenizer=tokenizer,
    device=device
)
````

### PDF page 199 · printed page 174 · b15

````text
Now we can use the avg_logprob_score function in the self-refinement loop:
````

### PDF page 199 · printed page 174 · b16

````text
torch.manual_seed(1)
 
results_logprob = self_refinement_loop(
````

### PDF page 199 · printed page 174 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=199|View original page]]

### PDF page 200 · printed page 175 · b01

````text
	
175
Coding the self-refinement loop
````

### PDF page 200 · printed page 175 · b02

````text
    model=model,
    tokenizer=tokenizer,
    raw_prompt=raw_prompt,
    device=device,
    iterations=2,
    max_response_tokens=2048,
    max_critique_tokens=256,
    score_fn=avg_logprob_score,
    verbose=True,
    temperature=0.7,
    top_p=0.9,
)
````

### PDF page 200 · printed page 175 · b03

````text
The output is shown here:
````

### PDF page 200 · printed page 175 · b04

````text
[Refinement 1/2]
Current: 10 
Revised: 83
Score before: -0.855
Score after: -0.226 
=========================
[Refinement 2/2]
Current: 83
Revised: 83
Score before: -0.226 
Score after: -1.320
=========================
````

### PDF page 200 · printed page 175 · b05

````text
Looking at the preceding results, we can see that the model corrected the initially 
incorrect answer (from 10 to 83) in the first iteration, and the score improved from 
````

### PDF page 200 · printed page 175 · b06

````text
-0.855 to -0.226. In the second iteration, the score gets worse, but that’s okay since we 
already have the correct answer.
````

### PDF page 200 · printed page 175 · b07

````text
We can also access the final answer extracted from the best-scoring response, typi­
cally from its boxed content when present, via results_logprob["final_extracted"], 
which in this case returns 83. If you are interested in the full answer, use results_­
````

### PDF page 200 · printed page 175 · b08

````text
logprob["final_full"]. To read through the critiques and longer answers, you 
can print the results_logprob dictionary, which contains the detailed results for all 
iterations.
````

### PDF page 200 · printed page 175 · b09

````text
Exercise 5.5: Using the heuristic score for self-refinement
````

### PDF page 200 · printed page 175 · b10

````text
Run self_refinement_loop using the heuristic_score function, which we defined in 
listing 5.3.
````

### PDF page 200 · printed page 175 · b11

````text
The previous example showed that self-refinement can help the model generate the 
correct answer. To get a better idea of how useful this self-refinement method really is, 
I ran it on MATH-500 and summarized the results in table 5.1.
````

### PDF page 200 · printed page 175 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=200|View original page]]

### PDF page 201 · printed page 176 · b01

````text
176
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 201 · printed page 176 · b02

````text
Table 5.1  MATH-500 task accuracy for different self-refinement methods
````

### PDF page 201 · printed page 176 · b03

````text
Method
Scoring
Iterations
Model
Accuracy
Time
````

### PDF page 201 · printed page 176 · b04

````text
1
Baseline (chapter 3)
-
-
Base
15.2%
10.1 min
````

### PDF page 201 · printed page 176 · b05

````text
2
Self-refinement
None
1
Base
25.0%
84.8 min
````

### PDF page 201 · printed page 176 · b06

````text
3
Self-refinement
None
2
Base
22.0%
165.4 min
````

### PDF page 201 · printed page 176 · b07

````text
4
Self-refinement
Heuristic
1
Base
21.6%
84.7 min
````

### PDF page 201 · printed page 176 · b08

````text
5
Self-refinement
Heuristic
2
Base
20.8%
151.4 min
````

### PDF page 201 · printed page 176 · b09

````text
6
Self-refinement
Avg. logprob
1
Base
21.4%
85.3 min
````

### PDF page 201 · printed page 176 · b10

````text
7
Self-refinement
Avg. logprob
2
Base
22.0%
165.3 min
````

### PDF page 201 · printed page 176 · b11

````text
8
Baseline (chapter 3)
-
-
Reasoning
48.2%
182.1 min
````

### PDF page 201 · printed page 176 · b12

````text
9
Self-refinement
None
1
Reasoning
56.6%
498.8 min
````

### PDF page 201 · printed page 176 · b13

````text
10
Self-refinement
Heuristic
1
Reasoning
57.8%
498.6 min
````

### PDF page 201 · printed page 176 · b14

````text
11
Self-refinement
Avg. logprob
1
Reasoning
48.4%
499.7 min
````

### PDF page 201 · printed page 176 · b15

````text
The accuracy values shown in table 5.1 were computed on all 500 samples in the 
MATH-500 test set using a "cuda" GPU (DGX Spark).
````

### PDF page 201 · printed page 176 · b16

````text
As shown in table 5.1, self-refinement improves performance over the base model 
(rows 1–7), but the improvement is very moderate, with the best accuracy achieved 
when no scoring is used in self-refinement. This means that both the heuristic score 
and the average logprob score can sometimes lead to incorrect answers being accepted 
over the initial correct answer.
````

### PDF page 201 · printed page 176 · b17

````text
Note that when adding "Explain step by step." chain-of-thought to both the base 
model and the self-refinement, the model failed to improve over the base model 
(results not shown).
````

### PDF page 201 · printed page 176 · b18

````text
Looking at the reasoning model results (rows 8–11), we can see that the combi­
nation of self-refinement and heuristic scoring improved answer accuracy by almost 
10%. (As explained in chapter 3, the reasoning model can be used by changing which_­
````

### PDF page 201 · printed page 176 · b19

````text
model="base" to which_model="reasoning" in load_model_and_tokenizer in listing 5.1.)
````

### PDF page 201 · printed page 176 · b20

````text
In both cases, it seems that average logprob scoring results in worse performance 
than no scorer or the heuristic scorer. This is likely because the average logprob score is 
more closely related to how natural or expected an answer looks under the model than 
to whether the answer is actually correct. As a result, it can favor answers that are fluent, 
familiar, or syntactically clean, even when they are semantically wrong. In other words, 
the logprob criterion can unintentionally select confident mistakes, whereas the heuris­
tic score is more focused on the format and structure of the answer.
````

### PDF page 201 · printed page 176 · b21

````text
At this point, it may seem that we’ve spent a lot of time discussing the concept of 
average logprob scoring. Logprob scoring is a fundamental concept when working with 
````

### PDF page 201 · printed page 176 · visual evidence

Page inventory records 0 embedded image placements and 100 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=201|View original page]]

### PDF page 202 · printed page 177 · b01

````text
	
177
Coding the self-refinement loop
````

### PDF page 202 · printed page 177 · b02

````text
LLMs, and it will come in handy in upcoming chapters, when we implement the rein­
forcement learning training procedure.
````

### PDF page 202 · printed page 177 · b03

````text
Comparing the results in table 5.1 with those in the previous chapter (table 4.1), we 
also observe that self-refinement is less effective than self-consistency for this model on 
this math task. Self-consistency remains widely used because it works well in practice, 
despite its simplicity.
````

### PDF page 202 · printed page 177 · b04

````text
Another method we haven’t explored in this chapter is self-refinement with an exter­
nal model in an LLM-as-a-judge setup, similar to what’s described in appendix F (sec­
tion F.5). For instance, instead of using the heuristic score or average logprob, we can 
use a second LLM to compute a score and write the critique.
````

### PDF page 202 · printed page 177 · b05

````text
In November 2025, with DeepSeekMath-V2, the DeepSeek team demonstrated that 
self-refinement with a second LLM can be very successful, leading to gold-level perfor­
mance in several math competitions. Specifically, the team proposed a new method in 
which they trained a second LLM to be a strong critique model and further trained their 
base model to become a better math problem solver in the context of self-refinement (by 
contrast, in this chapter, we applied self-refinement without any additional training).
````

### PDF page 202 · printed page 177 · b06

````text
This concludes our discussion of inference scaling without additional training (see 
figure 5.22). In the next chapter, we’ll begin covering training techniques that update 
the model weights to improve reasoning.
````

### PDF page 202 · printed page 177 · b07

````text
The next chapter covers techniques that
train and update the model to improve
reasoning performance.
````

### PDF page 202 · printed page 177 · b08

````text
Stage 2: Measuring
````

### PDF page 202 · printed page 177 · b09

````text
Stage 4: Reasoning
````

### PDF page 202 · printed page 177 · b10

````text
performance
````

### PDF page 202 · printed page 177 · b11

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 202 · printed page 177 · b12

````text
with training
(chapters 6 to 8)
````

### PDF page 202 · printed page 177 · b13

````text
Stage 1: LLM basics
````

### PDF page 202 · printed page 177 · b14

````text
4
````

### PDF page 202 · printed page 177 · b15

````text
2
````

### PDF page 202 · printed page 177 · b16

````text
without training
(chapters 4 and 5)
````

### PDF page 202 · printed page 177 · b17

````text
(chapter 2)
````

### PDF page 202 · printed page 177 · b18

````text
Evaluation
````

### PDF page 202 · printed page 177 · b19

````text
Training
techniques
````

### PDF page 202 · printed page 177 · b20

````text
3
````

### PDF page 202 · printed page 177 · b21

````text
1
````

### PDF page 202 · printed page 177 · b22

````text
Conventional
````

### PDF page 202 · printed page 177 · b23

````text
LLM
````

### PDF page 202 · printed page 177 · b24

````text
Inference
techniques
````

### PDF page 202 · printed page 177 · b25

````text
Reinforcement
````

### PDF page 202 · printed page 177 · b26

````text
Benchmark-based
````

### PDF page 202 · printed page 177 · b27

````text
learning
````

### PDF page 202 · printed page 177 · b28

````text
evaluation
````

### PDF page 202 · printed page 177 · b29

````text
Loading pretrained
````

### PDF page 202 · printed page 177 · b30

````text
weights
````

### PDF page 202 · printed page 177 · b31

````text
Advanced text
generation and voting
````

### PDF page 202 · printed page 177 · b32

````text
Judgment-based
````

### PDF page 202 · printed page 177 · b33

````text
Distillation
````

### PDF page 202 · printed page 177 · b34

````text
evaluation
````

### PDF page 202 · printed page 177 · b35

````text
Text generation
````

### PDF page 202 · printed page 177 · b36

````text
Self-refinement
````

### PDF page 202 · printed page 177 · b37

````text
In this and the previous chapter, we
covered two popular inference-scaling
techniques to improve answer accuracy
and reasoning performance.
````

### PDF page 202 · printed page 177 · b38

````text
Figure 5.22  Overview of the book’s progression from basic LLM use to inference-time reasoning methods and 
finally to training-based techniques. This chapter concludes our discussion of inference-scaling methods that don’t 
require additional training. The next chapters introduce approaches that update model weights to further improve 
reasoning performance.
````

### PDF page 202 · printed page 177 · visual evidence

Page inventory records 0 embedded image placements and 42 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=202|View original page]]

### PDF page 203 · printed page 178 · b01

````text
178
Chapter 5  Inference-time scaling via self-refinement
````

### PDF page 203 · printed page 178 · b02

````text
Summary
````

### PDF page 203 · printed page 178 · b03

````text
¡ Self-refinement extends the inference-time scaling ideas from the previous chap­
````

### PDF page 203 · printed page 178 · b04

````text
ter by iteratively critiquing and improving a single answer, rather than relying on 
multiple independent samples as in self-consistency.
````

### PDF page 203 · printed page 178 · b05

````text
¡ A simple rule-based scoring function ranks model outputs by rewarding extract­
````

### PDF page 203 · printed page 178 · b06

````text
able final answers and shorter, more economical completions.
````

### PDF page 203 · printed page 178 · b07

````text
¡ Next-token scoring quantifies model confidence by converting logits into nor­
````

### PDF page 203 · printed page 178 · b08

````text
malized probabilities and combining these into a sequence-level likelihood.
````

### PDF page 203 · printed page 178 · b09

````text
¡ Log probabilities replace raw probabilities to avoid numerical underflow and to 
````

### PDF page 203 · printed page 178 · b10

````text
turn products over many tokens into stable sums and averages.
````

### PDF page 203 · printed page 178 · b11

````text
¡ These scoring functions are useful beyond self-refinement, such as for breaking 
````

### PDF page 203 · printed page 178 · b12

````text
ties in self-consistency or implementing best-of-N selection strategies.
````

### PDF page 203 · printed page 178 · b13

````text
¡ The self-refinement procedure consists of three stages: generating an initial 
````

### PDF page 203 · printed page 178 · b14

````text
draft, producing a short critique and fix plan, and generating a revised answer.
````

### PDF page 203 · printed page 178 · b15

````text
¡ A reusable refinement function automates the self-refinement workflow across 
````

### PDF page 203 · printed page 178 · b16

````text
multiple iterations (refinement rounds), and it can use score-based acceptance 
to keep only revisions that do not degrade the computed answer’s score using 
one of the scoring functions we developed earlier.
````
