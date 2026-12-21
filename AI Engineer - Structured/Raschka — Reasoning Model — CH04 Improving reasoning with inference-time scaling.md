# Improving reasoning with inference-time scaling

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=119|Original PDF pages 119–160]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Improving reasoning with inference-time scaling

### PDF page 119 · printed page 94 · b01

````text
Improving reasoning 
````

### PDF page 119 · printed page 94 · b02

````text
with inference-time 
````

### PDF page 119 · printed page 94 · b03

````text
scaling
````

### PDF page 119 · printed page 94 · b04

````text
4
````

### PDF page 119 · printed page 94 · b05

````text
This chapter covers
````

### PDF page 119 · printed page 94 · b06

````text
¡ Prompting an LLM to explain its reasoning to 
````

### PDF page 119 · printed page 94 · b07

````text
improve answer accuracy
````

### PDF page 119 · printed page 94 · b08

````text
¡ Modifying the text generation function to produce 
````

### PDF page 119 · printed page 94 · b09

````text
diverse responses
````

### PDF page 119 · printed page 94 · b10

````text
¡ Improving reasoning reliability by sampling 
````

### PDF page 119 · printed page 94 · b11

````text
multiple responses
````

### PDF page 119 · printed page 94 · b12

````text
Reasoning performance and answer accuracy can be improved without retraining 
or modifying the model itself. As shown in the overview in figure 4.1, this chapter 
covers two inference-time-scaling methods. These methods operate during infer­
ence, when the model generates text.  As you’ll see later in this chapter, both meth­
ods more than double the accuracy of the base model used in previous chapters.
````

### PDF page 119 · printed page 94 · b13

````text
We’ll first look at what inference-time scaling is, before we discuss the inference 
methods shown in figure 4.1.
````

### PDF page 119 · printed page 94 · b14

````text
94
````

### PDF page 119 · printed page 94 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=119|View original page]]

### PDF page 120 · printed page 95 · b01

````text
	
95
Introduction to inference-time scaling
````

### PDF page 120 · printed page 95 · b02

````text
This chapter covers techniques to improve
reasoning without model training.
````

### PDF page 120 · printed page 95 · b03

````text
Stage 4: Reasoning
````

### PDF page 120 · printed page 95 · b04

````text
Stage 2: Measuring
````

### PDF page 120 · printed page 95 · b05

````text
performance
````

### PDF page 120 · printed page 95 · b06

````text
with training
(chapters 6 to 8)
````

### PDF page 120 · printed page 95 · b07

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 120 · printed page 95 · b08

````text
Stage 1: LLM basics
````

### PDF page 120 · printed page 95 · b09

````text
4
````

### PDF page 120 · printed page 95 · b10

````text
2
````

### PDF page 120 · printed page 95 · b11

````text
without training
(chapters 4 and 5)
````

### PDF page 120 · printed page 95 · b12

````text
(chapter 2)
````

### PDF page 120 · printed page 95 · b13

````text
Evaluation
````

### PDF page 120 · printed page 95 · b14

````text
Training
techniques
````

### PDF page 120 · printed page 95 · b15

````text
3
````

### PDF page 120 · printed page 95 · b16

````text
1
````

### PDF page 120 · printed page 95 · b17

````text
Conventional
````

### PDF page 120 · printed page 95 · b18

````text
Inference
techniques
````

### PDF page 120 · printed page 95 · b19

````text
LLM
````

### PDF page 120 · printed page 95 · b20

````text
Reinforcement
````

### PDF page 120 · printed page 95 · b21

````text
Benchmark-based
````

### PDF page 120 · printed page 95 · b22

````text
learning
````

### PDF page 120 · printed page 95 · b23

````text
evaluation
````

### PDF page 120 · printed page 95 · b24

````text
Loading pretrained
````

### PDF page 120 · printed page 95 · b25

````text
Advanced text
generation and voting
````

### PDF page 120 · printed page 95 · b26

````text
weights
````

### PDF page 120 · printed page 95 · b27

````text
Judgment-based
````

### PDF page 120 · printed page 95 · b28

````text
Distillation
````

### PDF page 120 · printed page 95 · b29

````text
evaluation
````

### PDF page 120 · printed page 95 · b30

````text
Text generation
````

### PDF page 120 · printed page 95 · b31

````text
Self-refinement
````

### PDF page 120 · printed page 95 · b32

````text
This chapter focuses on extending
the text generation function and
implementing a voting-based technique
to improve answer accuracy.
````

### PDF page 120 · printed page 95 · b33

````text
The next chapter introduces an
inference-time-scaling technique
where the model iteratively
improves its own answers.
````

### PDF page 120 · printed page 95 · b34

````text
Figure 4.1  A model of the topics covered in this book. This chapter focuses on inference-time-scaling techniques, 
which improve reasoning without additional training (stage 3). In particular, it extends the text generation function 
and implements a voting-based method to improve answer accuracy. The next chapter will introduce another 
inference-time-scaling approach where the model iteratively refines its own answers.
````

### PDF page 120 · printed page 95 · b35

````text
4.1	
Introduction to inference-time scaling
````

### PDF page 120 · printed page 95 · b36

````text
There are two main strategies to improve reasoning:
````

### PDF page 120 · printed page 95 · b37

````text
¡ Increasing training compute
````

### PDF page 120 · printed page 95 · b38

````text
¡ Increasing inference compute (also known as inference-time scaling or test-time 
````

### PDF page 120 · printed page 95 · b39

````text
scaling)
````

### PDF page 120 · printed page 95 · b40

````text
NOTE  In machine learning and AI, “compute” refers to the computational 
resources required to train or run a model.
````

### PDF page 120 · printed page 95 · b41

````text
These two approaches are illustrated in figure 4.2, and the plots make it look like we 
can improve reasoning either by increasing training-time compute or inference-time 
compute. In reality, LLMs are usually designed to improve reasoning by combining 
heavy training-time compute (a topic of future chapters) and increased inference-time 
compute (the topic of this chapter).
````

### PDF page 120 · printed page 95 · b42

````text
Inference-time compute scaling (also called inference-time scaling or test-time compute scal­
ing) means increasing computation at answer-generation time, after the model has 
already been trained, to improve the quality of its response. Instead of changing the 
````

### PDF page 120 · printed page 95 · visual evidence

Page inventory records 0 embedded image placements and 40 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=120|View original page]]

### PDF page 121 · printed page 96 · b01

````text
96
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 121 · printed page 96 · b02

````text
Inference-time scaling (this chapter)
````

### PDF page 121 · printed page 96 · b03

````text
Training (after chapter 5)
````

### PDF page 121 · printed page 96 · b04

````text
Spending more
resources during
inference can result
in better accuracy.
````

### PDF page 121 · printed page 96 · b05

````text
Spending more resources
for training can result in
better accuracy.
````

### PDF page 121 · printed page 96 · b06

````text
Less expensive
More expensive
````

### PDF page 121 · printed page 96 · b07

````text
Figure 4.2  Comparing inference-time scaling (discussed in this chapter) and training-time scaling (discussed in 
chapters 6-8). Both approaches improve accuracy by using more compute, but inference-time scaling does this on 
the fly, without changing the model’s weight parameters. The plots are inspired by OpenAI’s article introducing its 
first reasoning model (https://openai.com/index/learning-to-reason-with-llms/).
````

### PDF page 121 · printed page 96 · b08

````text
model’s weights, we let the trained model do more work per question, such as by gen­
erating more tokens and “thinking” longer, sampling multiple answers, or successively 
refining its answer.
````

### PDF page 121 · printed page 96 · b09

````text
In this book, we’ll focus on three practical and foundational inference-time tech­
niques (illustrated in figure 4.3):
````

### PDF page 121 · printed page 96 · b10

````text
¡ Method 1: Extending the chain-of-thought response to prompt the model 
````

### PDF page 121 · printed page 96 · b11

````text
to explain its reasoning. This simple technique can substantially improve 
accuracy.  
````

### PDF page 121 · printed page 96 · b12

````text
¡ Method 2: Parallel sampling via self-consistency, where the model generates multi­
````

### PDF page 121 · printed page 96 · b13

````text
ple responses and selects the most frequent one.
````

### PDF page 121 · printed page 96 · b14

````text
¡ Method 3: Iterative self-refinement, where the model reviews and improves its own 
````

### PDF page 121 · printed page 96 · b15

````text
reasoning and answers across multiple steps.
````

### PDF page 121 · printed page 96 · b16

````text
These methods fall under the category of inference-time scaling because they cause 
the model to generate more tokens, which increases compute requirements during 
inference. They improve accuracy while making inference more expensive, which is a 
common theme of inference-time-scaling techniques. In this chapter, we’ll discuss the 
first two methods; the third will be covered in chapter 5.
````

### PDF page 121 · printed page 96 · visual evidence

Page inventory records 0 embedded image placements and 211 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=121|View original page]]

### PDF page 122 · printed page 97 · b01

````text
	
97
Introduction to inference-time scaling
````

### PDF page 122 · printed page 97 · b02

````text
1
````

### PDF page 122 · printed page 97 · b03

````text
Load pretrained LLM
````

### PDF page 122 · printed page 97 · b04

````text
Chain-of-thought
````

### PDF page 122 · printed page 97 · b05

````text
6
````

### PDF page 122 · printed page 97 · b06

````text
2
3
````

### PDF page 122 · printed page 97 · b07

````text
prompting
Logprob scoring
6
Temperature scaling
````

### PDF page 122 · printed page 97 · b08

````text
1st inference-scaling
method
````

### PDF page 122 · printed page 97 · b09

````text
Self-refinement
````

### PDF page 122 · printed page 97 · b10

````text
7
````

### PDF page 122 · printed page 97 · b11

````text
4
````

### PDF page 122 · printed page 97 · b12

````text
Top-p filtering
````

### PDF page 122 · printed page 97 · b13

````text
User prompt
````

### PDF page 122 · printed page 97 · b14

````text
3rd inference-scaling
method
````

### PDF page 122 · printed page 97 · b15

````text
Half the value of 3x-9 is
x+37. What is the value of x?
Explain step by step.
````

### PDF page 122 · printed page 97 · b16

````text
5
````

### PDF page 122 · printed page 97 · b17

````text
Self-consistency sampling
````

### PDF page 122 · printed page 97 · b18

````text
User prompt
````

### PDF page 122 · printed page 97 · b19

````text
2nd inference-scaling
method
````

### PDF page 122 · printed page 97 · b20

````text
9 is
Half the value of 3x-
x+37. What is the value of x?
x+37. What is the value o
````

### PDF page 122 · printed page 97 · b21

````text
1. Set up the equation: …
2. Eliminate the fraction …
Final answer: 83
````

### PDF page 122 · printed page 97 · b22

````text
User prompt
````

### PDF page 122 · printed page 97 · b23

````text
LLM response
````

### PDF page 122 · printed page 97 · b24

````text
21
21
First LLM
response
````

### PDF page 122 · printed page 97 · b25

````text
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 122 · printed page 97 · b26

````text
The answer is missing a step
of solving for x in the
equation.
````

### PDF page 122 · printed page 97 · b27

````text
LLM responses
````

### PDF page 122 · printed page 97 · b28

````text
8
18
3
83
````

### PDF page 122 · printed page 97 · b29

````text
3
83
````

### PDF page 122 · printed page 97 · b30

````text
4
54
2
22
````

### PDF page 122 · printed page 97 · b31

````text
Most frequent answer: 83
ost frequent answer: 
````

### PDF page 122 · printed page 97 · b32

````text
LLM response
This first inference-scaling
method changes the prompt to
encourage the LLM to explain
the answer (covered in this
chapter).
````

### PDF page 122 · printed page 97 · b33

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

### PDF page 122 · printed page 97 · b34

````text
The second method lets the LLM
generate multiple answers and
then select the most frequent one
(covered in this chapter).
````

### PDF page 122 · printed page 97 · b35

````text
The third method lets the LLM
improve (refine) its own answer
sequentially (covered in the next
chapter).
````

### PDF page 122 · printed page 97 · b36

````text
Figure 4.3  Three inference-time methods to improve reasoning. The first modifies the prompt to encourage 
step-by-step reasoning, and the second samples multiple answers and selects the most frequent one. Those two 
approaches are discussed in this chapter. The third method, in which the model iteratively refines its own response, 
is introduced in the next chapter.
````

### PDF page 122 · printed page 97 · b37

````text
The first method improves answer accuracy by prompting the model to explain its rea­
soning, a simple yet highly effective approach.
````

### PDF page 122 · printed page 97 · b38

````text
The second method samples multiple responses for the same input and selects the 
most frequent one. We’ll do this by extending the text generation function introduced 
in the previous chapter and implementing self-consistency, a voting-based inference-time- 
scaling technique.
````

### PDF page 122 · printed page 97 · b39

````text
In total, I evaluated more than ten different inference-time-scaling techniques across 
thousands of experiments. I chose the three methods illustrated in figure 4.3 because 
they combine three desirable properties: they improve accuracy on the model used 
here, they represent the main practical paradigms of inference-time scaling, and they 
````

### PDF page 122 · printed page 97 · visual evidence

Page inventory records 0 embedded image placements and 102 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=122|View original page]]

### PDF page 123 · printed page 98 · b01

````text
98
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 123 · printed page 98 · b02

````text
are simple enough to implement from scratch without too much extra machinery. They 
also cover the two main patterns: generating longer responses and generating multiple 
responses.
````

### PDF page 123 · printed page 98 · b03

````text
Longer responses that include reasoning and explanations (methods 1 and 3) are 
what we typically expect from reasoning models. Parallel sampling (method 2) is also 
widely used in production systems, such as Claude 4 (as described in the May 2025 intro­
duction of Claude 4: https://www.anthropic.com/news/claude-4).
````

### PDF page 123 · printed page 98 · b04

````text
4.2	
Loading a pretrained model
````

### PDF page 123 · printed page 98 · b05

````text
Before we begin implementing inference-time-scaling methods, we’ll load the pre­
trained base model and tokenizer. The following code is similar to the code we used in 
the previous chapter. 
````

### PDF page 123 · printed page 98 · b06

````text
Listing 4.1  Load tokenizer and base model
````

### PDF page 123 · printed page 98 · b07

````text
Delete this line to run the code on a 
GPU (if supported by your machine).
````

### PDF page 123 · printed page 98 · b08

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
    device=device,
    use_compile=False
)
````

### PDF page 123 · printed page 98 · b09

````text
Since the code in this chapter is cheap to run, I recommend running it on the "cpu" 
device the first time to get the same results that are shown in this chapter (running it 
on a GPU can subtly alter the results).
````

### PDF page 123 · printed page 98 · b10

````text
Let’s try the model on a prompt from the MATH-500 dataset, which we worked with 
in the previous chapter:
````

### PDF page 123 · printed page 98 · b11

````text
from reasoning_from_scratch.ch03 import render_prompt
 
raw_prompt = (
    "Half the value of $3x-9$ is $x+37$. "
    "What is the value of $x$?"
)
prompt = render_prompt(raw_prompt)
print(prompt)
````

### PDF page 123 · printed page 98 · b12

````text
The formatted prompt is as follows:
````

### PDF page 123 · printed page 98 · b13

````text
You are a helpful math assistant.
Answer the question and write the final result on a new line as:
````

### PDF page 123 · printed page 98 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=123|View original page]]

### PDF page 124 · printed page 99 · b01

````text
	
99
Loading a pretrained model
````

### PDF page 124 · printed page 99 · b02

````text
\boxed{ANSWER}
 
Question:
Half the value of $3x-9$ is $x+37$. What is the value of $x$?
 
Answer:
````

### PDF page 124 · printed page 99 · b03

````text
We can use the preceding prompt as input to the generate_text_stream_concat func­
tion we defined in the previous chapter. 
````

### PDF page 124 · printed page 99 · b04

````text
We want to compare several inference-time-scaling strategies, so we’ll make a small 
modification to the text generation wrapper that will let us swap in different generation 
functions and settings without changing the surrounding prompt-handling and output 
code. The changes are highlighted in the code comments in the following listing.
````

### PDF page 124 · printed page 99 · b05

````text
Listing 4.2  Modified generate_text_stream_concat function
````

### PDF page 124 · printed page 99 · b06

````text
We add parameters to accept a text generation 
function and additional arguments.
````

### PDF page 124 · printed page 99 · b07

````text
If the text generation 
function is undefined, 
we use generate_text_
basic_stream_cache 
similar to chapter 3.
````

### PDF page 124 · printed page 99 · b08

````text
We can pass additional 
arguments to the text 
generation function if needed.
````

### PDF page 124 · printed page 99 · b09

````text
from reasoning_from_scratch.ch02 import generate_text_basic_stream_cache
 
 
def generate_text_stream_concat_flex(
    model, tokenizer, prompt, device, max_new_tokens,
    verbose=False, 
    generate_func=None,  
    **generate_kwargs    
):
 
    if generate_func is None:  
        generate_func = generate_text_basic_stream_cache
        
    input_ids = torch.tensor(
        tokenizer.encode(prompt), device=device
        ).unsqueeze(0)
 
    generated_ids = []
    for token in generate_func(
        model=model,
        token_ids=input_ids,
        max_new_tokens=max_new_tokens,
        eos_token_id=tokenizer.eos_token_id,
        **generate_kwargs,  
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

### PDF page 124 · printed page 99 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=124|View original page]]

### PDF page 125 · printed page 100 · b01

````text
100
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 125 · printed page 100 · b02

````text
In short, the preceding generate_text_stream_concat_flex function is similar to the 
````

### PDF page 125 · printed page 100 · b03

````text
generate_text_stream_concat function from the previous chapter, except that we can 
now pass the text generation function (such as generate_text_basic_stream_cache) as 
an argument instead of hardcoding it. The practical benefit is that the outer wrapper 
can keep handling the prompt encoding, streaming, and decoding in one place, while 
the inner generation step can be replaced with different decoding strategies. This 
makes it easier to compare methods fairly, because we are changing only the genera­
tion logic rather than the entire pipeline. In future sections, we’ll swap the ­generate_
````

### PDF page 125 · printed page 100 · b04

````text
text_basic_stream_cache function for more advanced functions.
````

### PDF page 125 · printed page 100 · b05

````text
The use of the generate_text_basic_stream_cache function is also similar to before, 
except that we can now pass the function explicitly:
````

### PDF page 125 · printed page 100 · b06

````text
response = generate_text_stream_concat_flex(
    model, tokenizer, prompt, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_basic_stream_cache
)
````

### PDF page 125 · printed page 100 · b07

````text
This is the generated output:
````

### PDF page 125 · printed page 100 · b08

````text
\boxed{20}
````

### PDF page 125 · printed page 100 · b09

````text
Note that this answer is wrong; the correct solution is 83. In the remainder of this chap­
ter and the next, we’ll implement inference-time-scaling methods to get the model to 
generate the correct answer.
````

### PDF page 125 · printed page 100 · b10

````text
4.3	
Generating better responses with chain-of-thought prompting
````

### PDF page 125 · printed page 100 · b11

````text
We’ve loaded the pretrained base model and set up the text generation function; now 
we’ll focus on improving model output through so-called chain-of-thought prompting. 
This prompting technique is classic, simple, and effective. It modifies the input prompt 
to encourage the LLM to generate an explanation, or a chain of thought (also called a 
reasoning chain), as illustrated in figure 4.4.
````

### PDF page 125 · printed page 100 · b12

````text
The simplest way to try chain-of-thought prompting is to append an extra instruction 
that asks the model to reason step by step. There are multiple ways to phrase this. For 
example, the original paper on the topic used "Let's think step by step." (https://
arxiv.org/abs/2205.11916), but different phrasings may work better depending on the 
model and task. Here, we’ll use "Explain step by step." because it worked well in my 
experiments for this chapter, and it keeps the example simple:
````

### PDF page 125 · printed page 100 · b13

````text
prompt_cot = prompt + " \n\nExplain step by step."
 
response_cot = generate_text_stream_concat_flex(
    model, tokenizer, prompt_cot, device,
    max_new_tokens=2048, verbose=True,
)
````

### PDF page 125 · printed page 100 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=125|View original page]]

### PDF page 126 · printed page 101 · b01

````text
	
101
Generating better responses with chain-of-thought prompting
````

### PDF page 126 · printed page 101 · b02

````text
1
````

### PDF page 126 · printed page 101 · b03

````text
Load pretrained LLM
````

### PDF page 126 · printed page 101 · b04

````text
Chain-of-thought
````

### PDF page 126 · printed page 101 · b05

````text
6
````

### PDF page 126 · printed page 101 · b06

````text
2
3
````

### PDF page 126 · printed page 101 · b07

````text
prompting
Logprob scoring
Temperature scaling
````

### PDF page 126 · printed page 101 · b08

````text
1st inference-scaling
method
````

### PDF page 126 · printed page 101 · b09

````text
Self-refinement
````

### PDF page 126 · printed page 101 · b10

````text
7
````

### PDF page 126 · printed page 101 · b11

````text
4
````

### PDF page 126 · printed page 101 · b12

````text
Top-p filtering
````

### PDF page 126 · printed page 101 · b13

````text
User prompt
````

### PDF page 126 · printed page 101 · b14

````text
3rd inference-scaling
method
````

### PDF page 126 · printed page 101 · b15

````text
Half the value of 3x-9 is
x+37. What is the value of x?
Explain step by step.
````

### PDF page 126 · printed page 101 · b16

````text
5
````

### PDF page 126 · printed page 101 · b17

````text
Self-consistency sampling
````

### PDF page 126 · printed page 101 · b18

````text
2nd inference-scaling
method
````

### PDF page 126 · printed page 101 · b19

````text
1. Set up the equation: …
2. Eliminate the fraction …
Final answer: 83
````

### PDF page 126 · printed page 101 · b20

````text
LLM response
````

### PDF page 126 · printed page 101 · b21

````text
This first method changes the
prompt to encourage the LLM
to explain the answer.
````

### PDF page 126 · printed page 101 · b22

````text
Figure 4.4  Our first inference-time method, chain-of-thought prompting, modifies the prompt to encourage the 
model to explain its reasoning, step by step, before producing a final answer.
````

### PDF page 126 · printed page 101 · b23

````text
The response is now as follows:
````

### PDF page 126 · printed page 101 · b24

````text
The response was truncated to save space.
````

### PDF page 126 · printed page 101 · b25

````text
 To solve the problem, we need to find the value of \( x \) such that 
half the value of \( 3x - 9 \) is equal to \( x + 37 \).
 
# ...  
 
### Step 3: Solve for \( x \)
Subtract \( 2x \) from both sides to isolate \( x \):
\[
3x - 2x - 9 = 74
\]
Simplify:
\[
x - 9 = 74
\]
Add 9 to both sides to solve for \( x \):
\[
x = 74 + 9
\]
\[
x = 83
\]
 
### Final Answer:
````

### PDF page 126 · printed page 101 · visual evidence

Page inventory records 0 embedded image placements and 46 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=126|View original page]]

### PDF page 127 · printed page 102 · b01

````text
102
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 127 · printed page 102 · b02

````text
\[
\boxed{83}
\]
````

### PDF page 127 · printed page 102 · b03

````text
As you can see, the model now writes a lengthy step-by-step explanation and, in this 
case, arrives at the correct answer.
````

### PDF page 127 · printed page 102 · b04

````text
This simple chain-of-thought prompt is a good demonstration of the inference-time- 
scaling tradeoff. While the model now answers correctly, it expends many more tokens 
than before. As discussed in chapter 2, LLMs generate text one token at a time, and 
each additional token requires another forward pass through the model. So these inter­
mediate reasoning steps do not just make the answer longer; they also directly increase 
latency, compute cost, and often API cost.
````

### PDF page 127 · printed page 102 · b05

````text
Note that while the model generated the correct answer in this case, not all 
problems benefit from chain-of-thought prompting. On simple problems, it 
can sometimes even degrade the model’s performance, as the model might gen­
erate erroneous explanations and mislead itself. This phenomenon is known as 
“overthinking.”
````

### PDF page 127 · printed page 102 · b06

````text
Lastly, not every model benefits from the “Explain step by step” (or similar) instruc­
tion. In this case, we used a simple base model that doesn’t always generate explana­
tions, so chain-of-thought prompting can help. Trained reasoning models, such as the 
“reasoning” variant of the Qwen3 model we used in the previous chapter, already write 
explanations alongside their responses and don’t need or benefit from this type of 
chain-of-thought prompting.
````

### PDF page 127 · printed page 102 · b07

````text
Why chain-of-thought can improve accuracy
````

### PDF page 127 · printed page 102 · b08

````text
Chain-of-thought prompting asks the model to write out the intermediate steps that 
lead to a final answer. This helps in two practical ways.
````

### PDF page 127 · printed page 102 · b09

````text
First, walking through the steps gives the model more opportunities to correct itself.
````

### PDF page 127 · printed page 102 · b10

````text
Second, step-by-step reasoning matches the way many training examples are 
written. For instance, large math and logic datasets often contain detailed solu­
tions, so asking for a chain of thought aligns the model with patterns it has already 
learned.
````

### PDF page 127 · printed page 102 · b11

````text
At the same time, chain-of-thought reasoning is no guarantee of correctness. It 
can still produce faulty reasoning, and for very simple problems it may even intro­
duce unnecessary steps that lead to more mistakes. In other words, chain-of-
thought can improve accuracy on many reasoning tasks, but it is not universally 
beneficial.
````

### PDF page 127 · printed page 102 · b12

````text
Overall, chain-of-thought prompting does not provide the model with new knowledge, 
but it changes how the model uses its existing knowledge. Often, this shift can lead 
to more reliable answers. This is especially true for math, code, logic, and other mul­
tistep problems.
````

### PDF page 127 · printed page 102 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=127|View original page]]

### PDF page 128 · printed page 103 · b01

````text
	
103
Controlling output diversity with temperature scaling
````

### PDF page 128 · printed page 103 · b02

````text
Exercise 4.1: Using chain-of-thought prompting on MATH-500
````

### PDF page 128 · printed page 103 · b03

````text
Modify the evaluate_math500_stream function from listing 3.15 to see whether 
chain-of-thought prompting improves the MATH-500 accuracy of the base model.
````

### PDF page 128 · printed page 103 · b04

````text
4.4	
Controlling output diversity with temperature scaling
````

### PDF page 128 · printed page 103 · b05

````text
The previous section gave a brief taste of inference-time scaling by extending the mod­
el’s answer via chain-of-thought prompting. Chain-of-thought prompting can be seen 
as a sequential technique because it extends the number of next-token prediction 
steps.
````

### PDF page 128 · printed page 103 · b06

````text
In the remainder of this chapter, we’ll implement a self-consistency technique (also 
called self-consistency sampling) that generates multiple answers, as illustrated in fig­
ure 4.5. This technique was formally described in the Google Research paper “Self-­
Consistency Improves Chain of Thought Reasoning in Language Models” (https://
arxiv.org/abs/2203.11171).
````

### PDF page 128 · printed page 103 · b07

````text
1
````

### PDF page 128 · printed page 103 · b08

````text
Load pretrained LLM
````

### PDF page 128 · printed page 103 · b09

````text
Temperature scaling is part of a
method that helps with influencing
how an LLM selects its next token.
````

### PDF page 128 · printed page 103 · b10

````text
 
Chain-of-thought
````

### PDF page 128 · printed page 103 · b11

````text
2
````

### PDF page 128 · printed page 103 · b12

````text
Temperature scaling
````

### PDF page 128 · printed page 103 · b13

````text
3
````

### PDF page 128 · printed page 103 · b14

````text
prompting
````

### PDF page 128 · printed page 103 · b15

````text
Get next-token scores
````

### PDF page 128 · printed page 103 · b16

````text
3.1
````

### PDF page 128 · printed page 103 · b17

````text
1st inference-scaling
method
````

### PDF page 128 · printed page 103 · b18

````text
4
````

### PDF page 128 · printed page 103 · b19

````text
Top-p filtering
````

### PDF page 128 · printed page 103 · b20

````text
User prompt
````

### PDF page 128 · printed page 103 · b21

````text
Rescale next-token scores
````

### PDF page 128 · printed page 103 · b22

````text
3.2
````

### PDF page 128 · printed page 103 · b23

````text
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 128 · printed page 103 · b24

````text
5
````

### PDF page 128 · printed page 103 · b25

````text
Self-consistency sampling
 
````

### PDF page 128 · printed page 103 · b26

````text
LLM responses
````

### PDF page 128 · printed page 103 · b27

````text
18 
83 
````

### PDF page 128 · printed page 103 · b28

````text
3.3
````

### PDF page 128 · printed page 103 · b29

````text
2nd inference-scaling
method
````

### PDF page 128 · printed page 103 · b30

````text
Convert next-token scores
into a probability distribution
````

### PDF page 128 · printed page 103 · b31

````text
83 
````

### PDF page 128 · printed page 103 · b32

````text
54 
22 
````

### PDF page 128 · printed page 103 · b33

````text
Most frequent answer: 83
````

### PDF page 128 · printed page 103 · b34

````text
Sample the next token
````

### PDF page 128 · printed page 103 · b35

````text
3.4
````

### PDF page 128 · printed page 103 · b36

````text
Self-consistency sampling lets the
LLM generate multiple answers and
then select the most frequent one;
to enable this, we need to implement
temperature scaling first.
````

### PDF page 128 · printed page 103 · b37

````text
Figure 4.5  Self-consistency sampling, our second inference-time method, generates multiple answers and selects 
the most frequent one. This method relies on temperature scaling, which influences how the model samples its 
next token.
````

### PDF page 128 · printed page 103 · visual evidence

Page inventory records 0 embedded image placements and 69 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=128|View original page]]

### PDF page 129 · printed page 104 · b01

````text
104
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 129 · printed page 104 · b02

````text
Since the multiple answers generated with this technique are independent of each 
other, this can be implemented through parallel sampling (if you have the necessary 
resources, such as multiple GPUs), which won’t increase the time for the user to get an 
answer. (Chain-of-thought prompting can be combined with this technique, but more 
on that later.)
````

### PDF page 129 · printed page 104 · b03

````text
Before we implement self-consistency sampling (step 5 in figure 4.5), we first need 
to extend the text generation function so that it can produce different answers for 
the same prompt. To achieve this, we’ll implement two techniques that allow the 
model to sample different responses: temperature scaling (step 3) and top-p filtering 
(step 4).
````

### PDF page 129 · printed page 104 · b04

````text
Temperature scaling is the main focus of this section; it will be one of the key con­
trols for output diversity in the rest of this chapter, and it forms the basis for the 
top-p filtering method that follows. First, though, we’ll look at how the next token 
is sampled in an LLM. These low-level sampling controls may seem overly technical, 
but they are what will let us generate diverse candidate answers for self-consistency 
sampling.
````

### PDF page 129 · printed page 104 · b05

````text
4.4.1	
Understanding the process of selecting the next token
````

### PDF page 129 · printed page 104 · b06

````text
Let’s take a closer look at the text generation process we’ve implemented so far and see 
how the next-token selection process works under the hood. This will help you under­
stand the motivation behind temperature scaling.
````

### PDF page 129 · printed page 104 · b07

````text
Suppose we have the following simple prompt:
````

### PDF page 129 · printed page 104 · b08

````text
ex_prompt = "The capital of Germany is"
````

### PDF page 129 · printed page 104 · b09

````text
 
response = generate_text_stream_concat_flex(
    model, tokenizer, ex_prompt, device,
    max_new_tokens=1, verbose=True
)
````

### PDF page 129 · printed page 104 · b10

````text
The model’s response is " Berlin". This looks relatively simple, but multiple steps are 
happening under the hood, as illustrated in figure 4.6.
````

### PDF page 129 · printed page 104 · b11

````text
When generating text, the inputs are first converted into token IDs (as discussed in 
chapter 2):
````

### PDF page 129 · printed page 104 · b12

````text
input_token_ids = torch.tensor(
    tokenizer.encode(ex_prompt), device=device
).unsqueeze(0)
print(input_token_ids)
````

### PDF page 129 · printed page 104 · b13

````text
In this case, these are the token IDs:
````

### PDF page 129 · printed page 104 · b14

````text
tensor([[ 785, 6722,  315, 9856,  374]])
````

### PDF page 130 · printed page 105 · b01

````text
	
105
Controlling output diversity with temperature scaling
````

### PDF page 130 · printed page 105 · b02

````text
The model computes a score distribution over the entire vocabulary (set of possible
tokens); we select the token with the highest score as the next generated token.
````

### PDF page 130 · printed page 105 · b03

````text
Berlin
````

### PDF page 130 · printed page 105 · b04

````text
3. Find vocabulary
   index with highest
   score
````

### PDF page 130 · printed page 105 · b05

````text
19846
````

### PDF page 130 · printed page 105 · b06

````text
2. Get scores for
    next token
````

### PDF page 130 · printed page 105 · b07

````text
LLM
````

### PDF page 130 · printed page 105 · b08

````text
785, 6722, 315, 9856, 374
````

### PDF page 130 · printed page 105 · b09

````text
The capital of Germany is 
````

### PDF page 130 · printed page 105 · b10

````text
1. Convert input text
    into token IDs
````

### PDF page 130 · printed page 105 · b11

````text
Figure 4.6  How an LLM generates the next token. As in all process diagrams in this book, the flow runs from 
bottom to top. The model converts the input into token IDs, computes scores for all possible next tokens, and 
selects the one with the highest score as the next output.
````

### PDF page 130 · printed page 105 · b12

````text
In the second step in figure 4.6, we get the scores for the output token we want to gen­
erate. These output scores are also called logits. An LLM generates one output token 
for each input token, but we are interested only in the last token, which we select 
via the [:, -1] tensor indexing. This last token corresponds to the token we want to 
generate:
````

### PDF page 130 · printed page 105 · b13

````text
with torch.inference_mode():
    next_token_logits = model(input_token_ids)[:, -1]
print(next_token_logits.shape)
````

### PDF page 130 · printed page 105 · b14

````text
The printed output shape is [1, 151936], where 151936 is the vocabulary size for this 
tokenizer and model. The vocabulary includes all the unique tokens the tokenizer can 
handle and the LLM can generate.
````

### PDF page 130 · printed page 105 · b15

````text
To obtain the next generated token (" Berlin" in this example), we have to find the 
vocabulary entry associated with the largest score (step 3 in figure 4.6):
````

### PDF page 130 · printed page 105 · b16

````text
max_token_id = torch.argmax(next_token_logits)
print(f"Token ID: {max_token_id}")
print(f"Decoded token: '{tokenizer.decode([max_token_id])}'")
````

### PDF page 130 · printed page 105 · visual evidence

Page inventory records 0 embedded image placements and 456 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=130|View original page]]

### PDF page 131 · printed page 106 · b01

````text
106
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 131 · printed page 106 · b02

````text
The output follows:
````

### PDF page 131 · printed page 106 · b03

````text
Token ID: 19846
Decoded token: ' Berlin'
````

### PDF page 131 · printed page 106 · b04

````text
We’ve now covered the three main steps in generating the next token. Before we move 
on to the next section, let’s take a closer look at the score distribution of the next_
````

### PDF page 131 · printed page 106 · b05

````text
token_logits tensor we passed to the torch.argmax function to obtain the token IDs. 
We’ll plot it in Matplotlib.
````

### PDF page 131 · printed page 106 · b06

````text
Listing 4.3  Plotting the next-token logit scores
````

### PDF page 131 · printed page 106 · b07

````text
Select the vocabulary subsection.
````

### PDF page 131 · printed page 106 · b08

````text
.cpu() is a shortcut for 
to(torch.device(“cpu”)).
````

### PDF page 131 · printed page 106 · b09

````text
Plot the logits (scores) within 
the selected range.
````

### PDF page 131 · printed page 106 · b10

````text
Draw an arrow to highlight 
the largest score.
````

### PDF page 131 · printed page 106 · b11

````text
import matplotlib.pyplot as plt
 
def plot_scores_bar(
    next_token_logits, start=19_800, end=19_900,
    arrow=True, ylabel="Logit value"
):
    x = torch.arange(start, end)  
    logits_section = next_token_logits[0, start:end].float().cpu() 
 
    plt.bar(x, logits_section)  
    plt.xlabel("Vocabulary index")
    plt.ylabel(ylabel)
 
    if arrow:  
        max_idx = torch.argmax(logits_section)
        plt.annotate(
            "Berlin",
            xy=(x[max_idx], logits_section[max_idx]),
            xytext=(x[max_idx] - 25, logits_section[max_idx] - 2),
            arrowprops={
                "facecolor": "black", "arrowstyle": "->", "lw": 1.5
            },
            fontsize=10,
        )
 
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()
 
plot_scores_bar(next_token_logits)
````

### PDF page 131 · printed page 106 · b12

````text
We are restricting the plot to the 100 vocabulary index tokens between 19,800 and 
19,900, rather than plotting the scores for all 151,936 entries, which would make the 
plot too crowded. I selected this range because it contains the entry with the highest 
score. The resulting plot is shown in figure 4.7.
````

### PDF page 131 · printed page 106 · b13

````text
The plot in figure 4.7 shows the 100 logit values (scores) for vocabulary indices 
19,800–19,899. The values range approximately from –8 to 20, and the value 20 corre­
sponds to the vocabulary index for the token " Berlin".
````

### PDF page 131 · printed page 106 · visual evidence

Page inventory records 0 embedded image placements and 9 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=131|View original page]]

### PDF page 132 · printed page 107 · b01

````text
	
107
Controlling output diversity with temperature scaling
````

### PDF page 132 · printed page 107 · b02

````text
Figure 4.7  Next-
token logits for a 
100-token slice 
of a language 
model’s much larger 
vocabulary. Each 
bar represents one 
possible token’s score 
within this slice, with 
"Berlin" having the 
highest logit value 
and being selected as 
the next token.
````

### PDF page 132 · printed page 107 · b03

````text
4.4.2	
Rescaling token scores (logits) via a temperature parameter
````

### PDF page 132 · printed page 107 · b04

````text
Now that you know how the model selects its next token, we can introduce the concept 
of temperature. Temperature, or, more precisely, the temperature parameter, rescales 
the logits, which makes the corresponding probability distribution sharper or flatter 
and thereby affects how the next token is selected.
````

### PDF page 132 · printed page 107 · b05

````text
As shown in figure 4.8, this section focuses on rescaling the next-token logits with a 
temperature parameter before using them for sampling. Rescaling here means adjust­
ing the magnitude of the scores so the sampling step becomes more or less sensitive to 
differences in the scores.
````

### PDF page 132 · printed page 107 · b06

````text
The code for implementing the temperature rescaling step (step 3.2 in figure 4.8), 
is relatively short and simple. In essence, the following code rescales the logit values 
before converting them to probabilities (discussed in the next section).
````

### PDF page 132 · printed page 107 · b07

````text
Listing 4.4  Rescaling next-token scores via temperature scaling
````

### PDF page 132 · printed page 107 · b08

````text
def scale_logits_by_temperature(logits, temperature):
    if temperature <= 0:
        raise ValueError("Temperature must be positive")
    return logits / temperature
````

### PDF page 132 · printed page 107 · b09

````text
In practice, temperature values are expected to be positive numbers, so we raise an 
error if the temperature is zero or less. We will add more temperature-scaling safe­
guards later, when we add temperature scaling to our text generation function.
````

### PDF page 132 · printed page 107 · b10

````text
For all other values, the logits are divided by the temperature. A temperature of 1.0 
means no change, because dividing a number by 1 leaves it unchanged. A temperature 
````

### PDF page 132 · printed page 107 · visual evidence

Page inventory records 0 embedded image placements and 426 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=132|View original page]]

### PDF page 133 · printed page 108 · b01

````text
108
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 133 · printed page 108 · b02

````text
1
````

### PDF page 133 · printed page 108 · b03

````text
Load pretrained LLM
````

### PDF page 133 · printed page 108 · b04

````text
 
Chain-of-thought
````

### PDF page 133 · printed page 108 · b05

````text
2
````

### PDF page 133 · printed page 108 · b06

````text
Temperature scaling
````

### PDF page 133 · printed page 108 · b07

````text
3
````

### PDF page 133 · printed page 108 · b08

````text
prompting
````

### PDF page 133 · printed page 108 · b09

````text
Get next-token scores
````

### PDF page 133 · printed page 108 · b10

````text
3.1
````

### PDF page 133 · printed page 108 · b11

````text
1st inference-scaling
method
````

### PDF page 133 · printed page 108 · b12

````text
4
````

### PDF page 133 · printed page 108 · b13

````text
Top-p filtering
````

### PDF page 133 · printed page 108 · b14

````text
User prompt
````

### PDF page 133 · printed page 108 · b15

````text
Rescale next-token scores
````

### PDF page 133 · printed page 108 · b16

````text
3.2
````

### PDF page 133 · printed page 108 · b17

````text
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 133 · printed page 108 · b18

````text
5
````

### PDF page 133 · printed page 108 · b19

````text
Self-consistency sampling
 
````

### PDF page 133 · printed page 108 · b20

````text
LLM responses
````

### PDF page 133 · printed page 108 · b21

````text
18 
83 
````

### PDF page 133 · printed page 108 · b22

````text
3.3
````

### PDF page 133 · printed page 108 · b23

````text
2nd inference-scaling
method
````

### PDF page 133 · printed page 108 · b24

````text
Convert next-token scores
into a probability distribution
````

### PDF page 133 · printed page 108 · b25

````text
83 
````

### PDF page 133 · printed page 108 · b26

````text
54 
22 
````

### PDF page 133 · printed page 108 · b27

````text
Most frequent answer: 83
````

### PDF page 133 · printed page 108 · b28

````text
Sample the next token
````

### PDF page 133 · printed page 108 · b29

````text
3.4
````

### PDF page 133 · printed page 108 · b30

````text
In this section, we flatten and
sharpen the score distribution.
````

### PDF page 133 · printed page 108 · b31

````text
Figure 4.8  In this section, we’ll implement the core part of temperature scaling (step 3.2), which adjusts the 
next-token scores. This lets us control how confidently the model selects its next token in later steps.
````

### PDF page 133 · printed page 108 · b32

````text
lower than 1.0 makes the distribution sharper, which makes the model more confident 
when it selects the next token. Temperatures higher than 1.0 flatten the logit distribu­
tion, which can make sampling (step 3.4 in figure 4.8) more diverse. In other words, 
higher temperatures reduce the probability gap between the top token and lower-­
ranked tokens, increasing the chance that sampling will pick a non-maximum token.
````

### PDF page 133 · printed page 108 · b33

````text
Let’s see this scale_logits_by_temperature function in action. We’ll try it out with 
relatively extreme temperature values of 0.5 and 5.0 for a stronger effect.
````

### PDF page 133 · printed page 108 · b34

````text
Listing 4.5  Plotting the temperature-rescaled logits
````

### PDF page 133 · printed page 108 · b35

````text
Apply 
temperature 
````

### PDF page 133 · printed page 108 · b36

````text
scaling.
````

### PDF page 133 · printed page 108 · b37

````text
Plot the logits 
(scores) within the 
selected range.
````

### PDF page 133 · printed page 108 · b38

````text
def plot_logits_with_temperature(
    next_token_logits, start=19_800, end=19_900,
    temps=(0.5, 5.0),
):
    x = torch.arange(start, end)
    logits_orig = next_token_logits[0, start:end].float().cpu()
 
    logits_scaled = [   
        scale_logits_by_temperature(logits_orig, T) for T in temps 
    ]  
 
    plt.plot(x, logits_orig, label="Original logits", lw=2)  
    plt.plot(                                                
        x, logits_scaled[0],                                 
````

### PDF page 133 · printed page 108 · visual evidence

Page inventory records 0 embedded image placements and 72 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=133|View original page]]

### PDF page 134 · printed page 109 · b01

````text
	
109
Controlling output diversity with temperature scaling
````

### PDF page 134 · printed page 109 · b02

````text
Plot the logits 
(scores) within the 
selected range.
````

### PDF page 134 · printed page 109 · b03

````text
Draw an arrow to highlight 
the largest score.
````

### PDF page 134 · printed page 109 · b04

````text
Run the rescaling and plotting 
with temperatures 0.5 and 5.
````

### PDF page 134 · printed page 109 · b05

````text
        label=f"T={temps[0]} (sharper)", ls="--", lw=1       
    )                                                        
    plt.plot(                                                
        x, logits_scaled[1],                                 
        label=f"T={temps[1]} (flatter)", ls=":", lw=3        
    )                                                        
 
    # Highlight max logit
    max_idx = torch.argmax(logits_orig)                     
    plt.annotate(                                           
        "Berlin",
        xy=(x[max_idx], logits_orig[max_idx]),
        xytext=(x[max_idx] - 25, logits_orig[max_idx] + 2),
        arrowprops={"facecolor": "black", "arrowstyle": "->", "lw": 1.5},
        fontsize=12,
    )
 
    plt.xlabel("Vocabulary index")
    plt.ylabel("Logit value")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()
 
plot_logits_with_temperature(
    next_token_logits,
    temps=(0.5, 5.0)                                        
)
````

### PDF page 134 · printed page 109 · b06

````text
As shown in figure 4.9, the larger temperature (5.0) yields a much flatter score distri­
bution, while the smaller temperature (0.5) yields a much sharper one.
````

### PDF page 134 · printed page 109 · b07

````text
Figure 4.9  The 
effect of temperature 
scaling on logits. 
Lower temperatures 
make the distribution 
sharper, while higher 
temperatures flatten 
it. (Note that this 
visualization is shown 
as a line plot for 
readability; a bar plot 
would more accurately 
represent the 
individual vocabulary 
scores.)
````

### PDF page 134 · printed page 109 · visual evidence

Page inventory records 0 embedded image placements and 224 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=134|View original page]]

### PDF page 135 · printed page 110 · b01

````text
110
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 135 · printed page 110 · b02

````text
The plotting code in listing 4.5 is very similar to the plotting code in listing 4.3. In addi­
tion to applying temperature scaling, we are now using a line plot (plt.plot) instead 
of a bar plot (plt.bar). Although a bar plot is technically a better choice for the dis­
crete vocabulary indices on the x-axis, a line plot makes it easier to visualize and com­
pare the rescaled logits in this case.
````

### PDF page 135 · printed page 110 · b03

````text
The important point is not the absolute height of a logit by itself, but how the differ­
ences between logits change. If a token such as "Berlin" stands out more strongly than 
the alternatives, it is more likely to be selected later. If the differences shrink, lower-­
ranked tokens become more likely to be selected. The next section will illustrate this by 
converting the logits into probabilities.
````

### PDF page 135 · printed page 110 · b04

````text
Why temperature?
````

### PDF page 135 · printed page 110 · b05

````text
The term temperature comes from physics, where temperature controls how much 
randomness or movement there is in a system. In LLMs, we use the same idea to 
control how confidently or creatively the model chooses its next token, as you’ll see in 
the following sections.
````

### PDF page 135 · printed page 110 · b06

````text
4.4.3	
Sampling the next token from a probability distribution
````

### PDF page 135 · printed page 110 · b07

````text
In the previous section, we rescaled the logit values with different temperature val­
ues. This lets us influence how the model selects the next token. Before we get to 
the next-token sampling portion in the next section, we’ll add one more intermediate 
step: converting the rescaled logits into probability scores, as shown in figure 4.10.
````

### PDF page 135 · printed page 110 · b08

````text
To demonstrate how rescaled logits are converted into probability scores (step 3.3 
of figure 4.10), we’ll use a temperature of 5.0, which will make it easier to visualize the 
resulting probabilities in a plot. The " Berlin" token, for example, has such a high logit 
value that it would otherwise dominate the scale, making it difficult to see the probabil­
ities of the surrounding tokens.
````

### PDF page 135 · printed page 110 · b09

````text
The conversion from rescaled logits to probability scores can be done with a single 
function call, torch.softmax, as shown in the following listing.
````

### PDF page 135 · printed page 110 · b10

````text
Listing 4.6  Sampling the next token from a probability distribution
````

### PDF page 135 · printed page 110 · b11

````text
Step 3.2: Rescale next-token scores
````

### PDF page 135 · printed page 110 · b12

````text
Step 3.3: Convert rescaled logits 
into probability scores
````

### PDF page 135 · printed page 110 · b13

````text
rescaled_logits = scale_logits_by_temperature(next_token_logits, 5.0)  
 
next_token_probas = torch.softmax(  
    rescaled_logits, dim=-1
)
````

### PDF page 135 · printed page 110 · b14

````text
This torch.softmax function normalizes the logit values to the range from 0 to 1, such 
that they sum to 1. We can confirm that with the following code:
````

### PDF page 135 · printed page 110 · b15

````text
print("Probability sum:", torch.sum(next_token_probas))
````

### PDF page 135 · printed page 110 · visual evidence

Page inventory records 0 embedded image placements and 10 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=135|View original page]]

### PDF page 136 · printed page 111 · b01

````text
	
111
Controlling output diversity with temperature scaling
````

### PDF page 136 · printed page 111 · b02

````text
1
````

### PDF page 136 · printed page 111 · b03

````text
Load pretrained LLM
````

### PDF page 136 · printed page 111 · b04

````text
 
Chain-of-thought
````

### PDF page 136 · printed page 111 · b05

````text
2
````

### PDF page 136 · printed page 111 · b06

````text
Temperature scaling
````

### PDF page 136 · printed page 111 · b07

````text
3
````

### PDF page 136 · printed page 111 · b08

````text
prompting
````

### PDF page 136 · printed page 111 · b09

````text
Get next-token scores
````

### PDF page 136 · printed page 111 · b10

````text
3.1
````

### PDF page 136 · printed page 111 · b11

````text
1st inference-scaling
method
````

### PDF page 136 · printed page 111 · b12

````text
4
````

### PDF page 136 · printed page 111 · b13

````text
Top-p filtering
````

### PDF page 136 · printed page 111 · b14

````text
User prompt
````

### PDF page 136 · printed page 111 · b15

````text
Rescale next-token scores
````

### PDF page 136 · printed page 111 · b16

````text
3.2
````

### PDF page 136 · printed page 111 · b17

````text
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 136 · printed page 111 · b18

````text
5
````

### PDF page 136 · printed page 111 · b19

````text
Self-consistency sampling
 
````

### PDF page 136 · printed page 111 · b20

````text
LLM responses
````

### PDF page 136 · printed page 111 · b21

````text
18 
83 
````

### PDF page 136 · printed page 111 · b22

````text
3.3
````

### PDF page 136 · printed page 111 · b23

````text
2nd inference-scaling
method
````

### PDF page 136 · printed page 111 · b24

````text
Convert next-token scores
into a probability distribution
````

### PDF page 136 · printed page 111 · b25

````text
83 
````

### PDF page 136 · printed page 111 · b26

````text
54 
22 
````

### PDF page 136 · printed page 111 · b27

````text
Most frequent answer: 83
````

### PDF page 136 · printed page 111 · b28

````text
Sample the next token
````

### PDF page 136 · printed page 111 · b29

````text
3.4
````

### PDF page 136 · printed page 111 · b30

````text
In this section, we cover steps 3.3 and
3.4, where we sample the next token
from a probability distribution.
````

### PDF page 136 · printed page 111 · b31

````text
Figure 4.10  Overview of the sampling process for generating tokens. Here, we focus on steps 3.3 and 3.4, where 
the next-token scores are converted into a probability distribution. The next token will be sampled based on that 
distribution.
````

### PDF page 136 · printed page 111 · b32

````text
Additionally, let’s visualize the converted scores by reusing the plot_scores_bar func­
tion from listing 4.3:
````

### PDF page 136 · printed page 111 · b33

````text
plot_scores_bar(
    next_token_probas, arrow=False, ylabel="Probability value"
)
````

### PDF page 136 · printed page 111 · b34

````text
The resulting plot, now with the probability values on the y-axis, is shown in figure 
4.11, where we can see that token ID 19,846 (" Berlin") has the highest value in this 
selected vocabulary range. The probability is 0.0003, which we can confirm with the 
following code:
````

### PDF page 136 · printed page 111 · b35

````text
print("Token ID 19,846 probability:", next_token_probas[:, 19846])
````

### PDF page 136 · printed page 111 · b36

````text
Note that while this 0.0003 value is relatively small, there is no larger value outside the 
selected vocabulary range in this plot. For instance, using the following code, we can 
confirm that 0.0003 is indeed the largest value:
````

### PDF page 136 · printed page 111 · b37

````text
print("Highest probability:", max(next_token_probas.squeeze(0)))
````

### PDF page 136 · printed page 111 · visual evidence

Page inventory records 0 embedded image placements and 69 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=136|View original page]]

### PDF page 137 · printed page 112 · b01

````text
112
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 137 · printed page 112 · b02

````text
Figure 4.11  Token 
probabilities obtained 
by applying the 
softmax function to 
the rescaled logits. 
The token with the 
highest probability 
(corresponding to 
" Berlin", but with 
the label omitted for 
code simplicity) is 
selected as the next 
output.
````

### PDF page 137 · printed page 112 · b03

````text
We can interpret this score as the model’s confidence. This means that the model is 
more confident in choosing " Berlin" (19,846) as the next token than any other token.
````

### PDF page 137 · printed page 112 · b04

````text
The reason the value is so small is that we are using a high temperature, which makes 
it easier to plot this value next to the other token values. If we change the temperature 
from 5 to 0.5, the probability score increases from 0.0003 to 0.3398, and the probability 
scores of the other tokens become even closer to 0.
````

### PDF page 137 · printed page 112 · b05

````text
The softmax function under the hood
````

### PDF page 137 · printed page 112 · b06

````text
The softmax function converts a vector of raw scores (logits) into a probability distri­
bution where each value lies between 0 and 1 and all values sum to 1. This conver­
sion makes the values easier to interpret and to sample from later.
````

### PDF page 137 · printed page 112 · b07

````text
If you are familiar with mathematical notation, the formula behind the softmax func­
tion is
````

### PDF page 137 · printed page 112 · b08

````text
Here, z is a vector of real-valued inputs
````

### PDF page 137 · printed page 112 · b09

````text
softmax(zᵢ) = exp(zᵢ) / Σⱼ exp(zⱼ) 
````

### PDF page 137 · printed page 112 · b10

````text
z = [z₁, z₂, …, zₙ], 
````

### PDF page 137 · printed page 112 · b11

````text
where
````

### PDF page 137 · printed page 112 · b12

````text
¡ n is the number of elements in the vector.
````

### PDF page 137 · printed page 112 · b13

````text
¡ i is the index of the current element (1 ≤ i ≤ n).
````

### PDF page 137 · printed page 112 · b14

````text
¡ j is the index used to sum over all elements (1 ≤ j ≤ n).
````

### PDF page 137 · printed page 112 · visual evidence

Page inventory records 0 embedded image placements and 432 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=137|View original page]]

### PDF page 138 · printed page 113 · b01

````text
	
113
Controlling output diversity with temperature scaling
````

### PDF page 138 · printed page 113 · b02

````text
This produces a normalized probability for each element zᵢ, such that
````

### PDF page 138 · printed page 113 · b03

````text
In code, the softmax function can be implemented in three lines:
````

### PDF page 138 · printed page 113 · b04

````text
Σᵢ softmax(zᵢ) = 1 
````

### PDF page 138 · printed page 113 · b05

````text
def softmax_with_temperature(logits, temperature):
    scaled_logits = logits / temperature
    return torch.softmax(scaled_logits, dim=0)
````

### PDF page 138 · printed page 113 · b06

````text
In practice, I prefer to use the torch.softmax function because it has some addi­
tional numerical stability improvements to handle very small and very large values 
more reliably.
````

### PDF page 138 · printed page 113 · b07

````text
The purpose of converting the logits into these probability scores is that they are some­
what more interpretable, and we can now sample from them using a torch.multinomial 
function. For instance, if we draw a sample from this probability distribution, we have a 
0.03% chance of getting " Berlin" with our temperature setting of 5.0 (and a 33.98% 
chance of getting " Berlin" with a temperature of 0.5).
````

### PDF page 138 · printed page 113 · b08

````text
The sampling process, corresponding to step 3.4 in figure 4.10, can be implemented 
as follows:
````

### PDF page 138 · printed page 113 · b09

````text
torch.manual_seed(123)
print(
    "Sampled token:",
    torch.multinomial(next_token_probas.cpu(), num_samples=1)
)
````

### PDF page 138 · printed page 113 · b10

````text
This code returns token ID 65,094, which corresponds to the word " mistress". Note 
that the word doesn’t make sense in our context, "The capital of Germany is". In this 
case, it was selected randomly because of the high-temperature setting, which encour­
ages sampling tokens other than " Berlin".
````

### PDF page 138 · printed page 113 · b11

````text
The torch.multinomial function samples vocabulary indices in proportion to their 
probabilities. In other words, vocabulary indices with higher probabilities are more 
likely to be sampled. If we repeated the sampling a very large number of times, we would 
sample the vocabulary index corresponding to the token " Berlin" with a probability of 
0.03%, given a temperature of 5.
Before we look at some additional examples, note that we specified a random seed 
to make the code in this chapter reproducible. The torch.multinomial() function may 
still yield different results on CUDA and MPS devices and may even crash when drawing 
larger numbers of samples (I observed this issue in PyTorch 2.9 on both CUDA and 
MPS devices), which is why we are running the sampling on the CPU via .cpu().
````

### PDF page 138 · printed page 113 · b12

````text
Let’s now sample some more next-token candidates to get a more representative 
sample.
````

### PDF page 138 · printed page 113 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=138|View original page]]

### PDF page 139 · printed page 114 · b01

````text
114
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 139 · printed page 114 · b02

````text
Listing 4.7  Sampling multiple next-token candidates
````

### PDF page 139 · printed page 114 · b03

````text
Draw samples according to probabilities.
````

### PDF page 139 · printed page 114 · b04

````text
Print frequently sampled 
vocabulary indices (entries).
````

### PDF page 139 · printed page 114 · b05

````text
Count how 
often each index 
````

### PDF page 139 · printed page 114 · b06

````text
was selected.
````

### PDF page 139 · printed page 114 · b07

````text
def count_samples(probas, num_samples=1000, threshold=1, tokenizer=None):
    samples = torch.multinomial(  
        probas.cpu(), num_samples=num_samples, replacement=True
    )
    counts = torch.bincount(samples.squeeze(0), minlength=1)  
    
    for i, c in enumerate(counts):
        if c > threshold:   
            if tokenizer is None:
                print(f"Vocab index {i}: {c.item()}x")
            else:
                print(f"'{tokenizer.decode([i])}': {c.item()}x")
````

### PDF page 139 · printed page 114 · b08

````text
This count_samples function in listing 4.7 samples token indices from a probability 
distribution and counts how often each token is drawn. It uses torch.multinomial 
to randomly select num_samples indices in proportion to their probabilities. The 
````

### PDF page 139 · printed page 114 · b09

````text
replacement=True setting allows us to draw the same token multiple times.
````

### PDF page 139 · printed page 114 · b10

````text
Then, torch.bincount counts how often each index appears. It prints only tokens 
that occur more than a specified threshold so it doesn’t clutter the output with less fre­
quently drawn tokens.
````

### PDF page 139 · printed page 114 · b11

````text
Multinomial sampling
````

### PDF page 139 · printed page 114 · b12

````text
Multinomial sampling is the procedure used to pick the next token, given a probability 
distribution over the vocabulary, such as the softmax probability scores. In multino­
mial sampling, instead of always selecting the most likely token (known as greedy 
decoding), we draw one token at random, with tokens of higher probability being more 
likely to be selected. This randomness is important for generating diverse responses, 
which we’ll later use in self-consistency sampling.
````

### PDF page 139 · printed page 114 · b13

````text
To illustrate this further, we can think of the probability scores as a set of weighted 
choices. For example, a token with probability 0.40 is four times as likely to appear as 
one with probability 0.10, but both remain possible outcomes.
````

### PDF page 139 · printed page 114 · b14

````text
Suppose the model assigns the following probabilities:
````

### PDF page 139 · printed page 114 · b15

````text
¡ “Berlin”: 0.70
¡ “Munich”: 0.20
¡ “Hamburg”: 0.10
Greedy decoding would always return “Berlin.” Multinomial sampling instead draws 
one token according to these weights. Across a very large number of draws, “Berlin” 
will appear most often (70% of the time), “Munich” sometimes (20% of the time), and 
“Hamburg” only occasionally (10% of the time).
````

### PDF page 139 · printed page 114 · b16

````text
This variability is what allows us to generate multiple candidate answers for self-­
consistency in later sections.
````

### PDF page 139 · printed page 114 · visual evidence

Page inventory records 0 embedded image placements and 16 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=139|View original page]]

### PDF page 140 · printed page 115 · b01

````text
	
115
Controlling output diversity with temperature scaling
````

### PDF page 140 · printed page 115 · b02

````text
NOTE  This count_samples function is meant for illustration only. In real text 
generation, we only draw one token at a time. This function takes a large num­
ber of samples from the distribution to show how often each token is selected, 
making the underlying probabilities easier to visualize and understand.
````

### PDF page 140 · printed page 115 · b03

````text
First, let’s run the count_samples function on the probability scores that we obtained 
by applying a temperature of 5:
````

### PDF page 140 · printed page 115 · b04

````text
torch.manual_seed(123)
count_samples(next_token_probas, tokenizer=tokenizer)
````

### PDF page 140 · printed page 115 · b05

````text
The output is as follows:
````

### PDF page 140 · printed page 115 · b06

````text
'}': 2x
' </': 2x
' represent': 2x
' Inf': 2x
'()*': 2x
' beside': 2x
' Kob': 2x
'\u0000': 2x
````

### PDF page 140 · printed page 115 · b07

````text
As you can see, even though the default sample size is 1,000, none of the sampled 
tokens appear more than twice. Also, all of these are nonsense tokens in the context of 
the "The capital of Germany is" query. The reason for these nonsensical results is that 
we used a temperature value that is much too high.
````

### PDF page 140 · printed page 115 · b08

````text
Let’s try a lower temperature value of 0.35, which sharpens the score distribution 
and makes it more likely to select a meaningful next token:
````

### PDF page 140 · printed page 115 · b09

````text
torch.manual_seed(123)
probas_lowT = torch.softmax(
    scale_logits_by_temperature(next_token_logits, 0.35), dim=-1
)
````

### PDF page 140 · printed page 115 · b10

````text
In this case, we see the following output:
````

### PDF page 140 · printed page 115 · b11

````text
' __': 158x
' Berlin': 435x
' ____': 169x
' ______': 209x
' Munich': 3x
' Hamburg': 3x
' _____': 18x
````

### PDF page 140 · printed page 115 · b12

````text
This output makes much more sense as a set of next-token candidates for our "The 
````

### PDF page 140 · printed page 115 · b13

````text
capital of Germany is" query. Out of the 1,000 samples, the " Berlin" token was drawn 
435 times. You can check via print(probas_lowT[0, 19_846]) that the probability of 
drawing this token is approximately 42% at the temperature value 0.35. To make it even 
more likely that " Berlin" will be sampled, we could further reduce the temperature.
````

### PDF page 141 · printed page 116 · b01

````text
116
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 141 · printed page 116 · b02

````text
Notice that some of the other, rarer candidates also make sense. For example, both 
````

### PDF page 141 · printed page 116 · b03

````text
" Munich" and " Hamburg" are big cities in Germany, so they are not completely unre­
lated to the query. The underscore responses (" ____") are likely due to the model 
having seen text in the form of a quiz with a placeholder; e.g., "The capital of Germany 
````

### PDF page 141 · printed page 116 · b04

````text
is ____".
````

### PDF page 141 · printed page 116 · b05

````text
You may wonder, if " Berlin" is the correct answer, what’s the point of making the 
model occasionally give the wrong answer by adding this temperature rescaling and 
multinomial sampling? For different kinds of queries, introducing randomness during 
sampling helps the model explore alternative responses instead of always choosing the 
single most likely token. This variability can be useful for creative or open-ended tasks, 
where there may be multiple valid completions.
````

### PDF page 141 · printed page 116 · b06

````text
Specifically, in reasoning tasks, we can use this sampling diversity through techniques 
such as self-consistency (discussed in section 4.6), which generate multiple candidate 
answers and compare them to improve answer accuracy.
````

### PDF page 141 · printed page 116 · b07

````text
4.4.4	
Adding temperature scaling to the text generation function
````

### PDF page 141 · printed page 116 · b08

````text
Before we introduce another improvement to the text generation process by adding 
a token-probability selection filter, let’s add the temperature-scaling modification to 
the text generation function so we can more readily generate new tokens with the 
model.
````

### PDF page 141 · printed page 116 · b09

````text
Listing 4.8  Text generation with temperature scaling
````

### PDF page 141 · printed page 116 · b10

````text
Step 3.1: Get logits
````

### PDF page 141 · printed page 116 · b11

````text
Step 3.2: Apply temperature 
````

### PDF page 141 · printed page 116 · b12

````text
scaling on logits
````

### PDF page 141 · printed page 116 · b13

````text
from reasoning_from_scratch.qwen3 import KVCache
 
@torch.inference_mode()
def generate_text_temp_stream_cache(
    model,
    token_ids,
    max_new_tokens,
    eos_token_id=None,
    temperature=0.
):
    model.eval()
    cache = KVCache(n_layers=model.cfg["n_layers"])
    model.reset_kv_cache()
 
    out = model(token_ids, cache=cache)[:, -1]  
    for _ in range(max_new_tokens):
 
        ########################################
        # NEW:
        orig_device = token_ids.device
 
        if temperature is None or temperature == 0.0:
            next_token = torch.argmax(out, dim=-1, keepdim=True)
 
        else: 
            logits = scale_logits_by_temperature(out, temperature)  
````

### PDF page 141 · printed page 116 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=141|View original page]]

### PDF page 142 · printed page 117 · b01

````text
	
117
Controlling output diversity with temperature scaling
````

### PDF page 142 · printed page 117 · b02

````text
Step 3.3: Convert to 
````

### PDF page 142 · printed page 117 · b03

````text
probabilities
````

### PDF page 142 · printed page 117 · b04

````text
Step 3.4: Sample 
token according to 
````

### PDF page 142 · printed page 117 · b05

````text
probabilities
````

### PDF page 142 · printed page 117 · b06

````text
            probas = torch.softmax(logits, dim=-1)  
            next_token = torch.multinomial(probas.cpu(), num_samples=1)  
            next_token = next_token.to(orig_device)
            
        #########################################
        if (eos_token_id is not None
                and torch.all(next_token == eos_token_id)):
            break
 
        yield next_token
        out = model(next_token, cache=cache)[:, -1]
````

### PDF page 142 · printed page 117 · b07

````text
The generate_text_temp_stream_cache in listing 4.8 is similar to the generate_text_
````

### PDF page 142 · printed page 117 · b08

````text
stream_cache from chapter 2. What’s new is that it now includes temperature rescaling 
and sampling (below the # New comment indicator in the code).
````

### PDF page 142 · printed page 117 · b09

````text
The following code shows how temperature scaling and sampling are integrated into 
the token-generation loop itself. This function can be passed into the more flexible 
````

### PDF page 142 · printed page 117 · b10

````text
generate_text_stream_concat_flex wrapper introduced in listing 4.2, which keeps the 
outer prompt-handling code unchanged while letting us swap in different decoding 
strategies:
````

### PDF page 142 · printed page 117 · b11

````text
Use the new temperature 
scaling-based text 
generation function.
````

### PDF page 142 · printed page 117 · b12

````text
torch.manual_seed(123)
response = generate_text_stream_concat_flex(
    model, tokenizer, prompt, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_temp_stream_cache,  
    temperature=1.1
)
````

### PDF page 142 · printed page 117 · b13

````text
The output is \boxed{$x = \frac{90}{7}$}. The correct answer is 83, so the model is 
still wrong, but this was meant as a demonstration to show that we can tweak the answer 
by using temperature scaling and sampling.
````

### PDF page 142 · printed page 117 · b14

````text
Choosing temperature settings
````

### PDF page 142 · printed page 117 · b15

````text
In practice, temperature selection depends on the goal. A temperature of 0.0 cor­
responds to greedy decoding, where we always pick the highest-probability token. 
Small nonzero values such as 0.3–0.8 are often useful when we want a bit more 
diversity without making the output too erratic. Much higher values make the 
model explore more broadly, which can be useful for creative generation or broad 
search, but often hurts reliability on tasks where we want the single most likely 
answer.
````

### PDF page 142 · printed page 117 · b16

````text
In the next section, we’ll improve the sampling process.
````

### PDF page 142 · printed page 117 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=142|View original page]]

### PDF page 143 · printed page 118 · b01

````text
118
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 143 · printed page 118 · b02

````text
4.5	
Balancing diversity and coherence with top-p sampling
````

### PDF page 143 · printed page 118 · b03

````text
You’ve seen how temperature scaling and sampling (via torch.multinomial) can 
increase the diversity of the LLM responses, for better or for worse. Specifically, you saw 
that this approach may end up sampling tokens that are unrelated to the user query.
````

### PDF page 143 · printed page 118 · b04

````text
We’ll now improve the sampling process by adding a top-p filter (figure 4.12) so that 
very low-confidence tokens are not sampled by accident. The top-p sampling process 
described in this section is also known as nucleus sampling.
````

### PDF page 143 · printed page 118 · b05

````text
1
````

### PDF page 143 · printed page 118 · b06

````text
Load pretrained LLM
````

### PDF page 143 · printed page 118 · b07

````text
Chain-of-thought
````

### PDF page 143 · printed page 118 · b08

````text
Logprob scoring
````

### PDF page 143 · printed page 118 · b09

````text
Temperature scaling
````

### PDF page 143 · printed page 118 · b10

````text
3
````

### PDF page 143 · printed page 118 · b11

````text
2
````

### PDF page 143 · printed page 118 · b12

````text
6
````

### PDF page 143 · printed page 118 · b13

````text
prompting
````

### PDF page 143 · printed page 118 · b14

````text
1st inference-scaling
method
````

### PDF page 143 · printed page 118 · b15

````text
Self-refinement
````

### PDF page 143 · printed page 118 · b16

````text
7
````

### PDF page 143 · printed page 118 · b17

````text
4
````

### PDF page 143 · printed page 118 · b18

````text
Top-p filtering
````

### PDF page 143 · printed page 118 · b19

````text
Sort in descending order
````

### PDF page 143 · printed page 118 · b20

````text
4.1
````

### PDF page 143 · printed page 118 · b21

````text
5
````

### PDF page 143 · printed page 118 · b22

````text
Self-consistency sampling
````

### PDF page 143 · printed page 118 · b23

````text
Compute cumulative sum
````

### PDF page 143 · printed page 118 · b24

````text
4.2
````

### PDF page 143 · printed page 118 · b25

````text
2nd inference-scaling
method
````

### PDF page 143 · printed page 118 · b26

````text
Apply top-p threshold
````

### PDF page 143 · printed page 118 · b27

````text
4.3
````

### PDF page 143 · printed page 118 · b28

````text
In this section, we implement top-
filtering, which selects a subset of the
highest probability tokens for sampling.
````

### PDF page 143 · printed page 118 · b29

````text
Renormalize
````

### PDF page 143 · printed page 118 · b30

````text
4.4
````

### PDF page 143 · printed page 118 · b31

````text
Figure 4.12  Overview of the top-p filtering process. The filter keeps only the highest-probability tokens by sorting 
them, applying a cumulative cutoff, selecting the top-p subset, and renormalizing the result.
````

### PDF page 143 · printed page 118 · b32

````text
Figure 4.12 summarizes the four steps that make up the top-p filter: sorting the token 
probabilities, computing their cumulative sum, selecting the subset that satisfies the 
top-p cutoff, and renormalizing the remaining probabilities so that they again form a 
valid distribution. The renormalization step is necessary, because once we remove all 
low-probability tokens, the remaining probabilities no longer sum to one. To sample 
correctly, we need to rescale the remaining values so that they represent a proper prob­
ability distribution.
````

### PDF page 143 · printed page 118 · b33

````text
We’ll now walk through steps 4.1 through 4.4 from figure 4.12 in detail. 
````

### PDF page 143 · printed page 118 · visual evidence

Page inventory records 0 embedded image placements and 62 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=143|View original page]]

### PDF page 144 · printed page 119 · b01

````text
	
119
Balancing diversity and coherence with top-p sampling
````

### PDF page 144 · printed page 119 · b02

````text
4.5.1	
Selecting a subset of top-p tokens
````

### PDF page 144 · printed page 119 · b03

````text
Before we implement the top-p filter, let’s introduce a simple toy dataset that will make 
the temperature-scaling and -sampling process easier to illustrate. To start, let’s assume 
the model’s and tokenizer’s vocabularies have only 10 entries, rather than 151,936.
````

### PDF page 144 · printed page 119 · b04

````text
Listing 4.9  Temperature scaling and sampling with toy data
````

### PDF page 144 · printed page 119 · b05

````text
Step 3.1: Get logits 
(here: use toy logits 
for 10 tokens)
````

### PDF page 144 · printed page 119 · b06

````text
Step 3.2: Apply 
temperature scaling 
````

### PDF page 144 · printed page 119 · b07

````text
(we’ll use 1.0 as a 
````

### PDF page 144 · printed page 119 · b08

````text
placeholder)
````

### PDF page 144 · printed page 119 · b09

````text
Plot probabilities 
````

### PDF page 144 · printed page 119 · b10

````text
in a bar plot
````

### PDF page 144 · printed page 119 · b11

````text
Step 3.3: Convert to 
probabilities
````

### PDF page 144 · printed page 119 · b12

````text
toy_logits = torch.tensor(  
    [-0.7, -3.0, 0.1, -1.2, 2.0, -1.0, -0.5, -2.0, 0.3, 1.5]
)
 
toy_logits_scaled = scale_logits_by_temperature(toy_logits, 1.0)  
toy_probas = torch.softmax(toy_logits_scaled, dim=-1)   
 
plt.bar(  
    torch.arange(len(toy_probas)), toy_probas,
    alpha=0.5
)
 
plt.ylim([0, 1])
plt.xlabel("Vocabulary index")
plt.ylabel("Probability")
plt.show()
````

### PDF page 144 · printed page 119 · b13

````text
Note that the toy_logits variable holds example values for the next-token logit scores 
from the model(token_ids, cache=cache)[:, -1] call in listing 4.8, assuming that the 
vocabulary size is 10. 
````

### PDF page 144 · printed page 119 · b14

````text
The resulting bar plot in figure 4.13 shows the next-token logit scores after they are 
rescaled to probabilities.
````

### PDF page 144 · printed page 119 · b15

````text
Figure 4.13  Example 
of token probabilities 
before top-p filtering. The 
distribution includes many 
low-probability tokens, 
which will later be truncated 
by applying a cumulative 
probability threshold.
````

### PDF page 144 · printed page 119 · visual evidence

Page inventory records 0 embedded image placements and 95 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=144|View original page]]

### PDF page 145 · printed page 120 · b01

````text
120
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 145 · printed page 120 · b02

````text
So far, this is basically a recap of the previous section. Now we’ll add the first two top-p 
filtering steps (steps 4.1 and 4.2) illustrated in figure 4.12. This involves sorting the 
probability scores in descending order and computing the cumulative sum.
````

### PDF page 145 · printed page 120 · b03

````text
Listing 4.10  Computing the cumulative probability sum
````

### PDF page 145 · printed page 120 · b04

````text
Step 4.1: Sort 
by descending 
````

### PDF page 145 · printed page 120 · b05

````text
probability
````

### PDF page 145 · printed page 120 · b06

````text
Step 4.2: Compute 
cumulative sum
````

### PDF page 145 · printed page 120 · b07

````text
sorted_probas, sorted_idx = torch.sort(toy_probas, descending=True)  
cumsum = torch.cumsum(sorted_probas, dim=-1)  
 
plt.bar(
    torch.arange(len(sorted_probas)), sorted_probas, 
        alpha=0.5
)
plt.step(
    torch.arange(len(cumsum)), cumsum, 
    where="mid", color="C1", label="Cumulative sum"
)
 
plt.ylim([0, 1])
plt.xlabel("Token rank (sorted by probability)")
plt.ylabel("Probability")
plt.show()
````

### PDF page 145 · printed page 120 · b08

````text
The torch.cumsum function used in listing 4.10 computes the cumulative sum of ele­
ments along a given dimension. In this example, it takes the sorted token probabilities 
and adds them up step by step, so that each position in the result represents the total 
probability accumulated up to that token.
````

### PDF page 145 · printed page 120 · b09

````text
For instance, the first element equals the highest probability, the second equals the sum 
of the top two, and so on, until the final value reaches 1. This is best explained by looking 
at the cumulative step plot produced by the code in listing 4.10 and shown in figure 4.14.
````

### PDF page 145 · printed page 120 · b10

````text
Figure 4.14  Visualization 
of sorted token probabilities 
and their cumulative sum. 
This step prepares for top-p 
filtering by showing how 
probabilities accumulate 
when ordered from highest 
to lowest, which helps 
determine where to set the 
cutoff threshold.
````

### PDF page 145 · printed page 120 · visual evidence

Page inventory records 0 embedded image placements and 107 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=145|View original page]]

### PDF page 146 · printed page 121 · b01

````text
	
121
Balancing diversity and coherence with top-p sampling
````

### PDF page 146 · printed page 121 · b02

````text
Now that we have the cumulative probability sum, we can implement the core top-p 
filtering step. The p in top-p stands for probability, and top-p can be translated as “keep 
the smallest set of tokens whose cumulative probability stays below or equal to p.” The 
following listing shows a simple implementation of top-p filtering.
````

### PDF page 146 · printed page 121 · b03

````text
Listing 4.11  A simple-top-p filtering rule
````

### PDF page 146 · printed page 121 · b04

````text
top_p = 0.8
keep_mask = cumsum <= top_p
n_kept = torch.sum(keep_mask).item()
print("Cumulative sum:", cumsum)
print("Tokens kept:", n_kept)
````

### PDF page 146 · printed page 121 · b05

````text
In code, this is implemented as keep_mask = cumsum <= top_p, which marks all tokens 
whose cumulative probability mass does not yet exceed the threshold p (here defined 
as top_p=0.8). The number of retained tokens is then computed and assigned to the 
variable n_kept. The output follows:
````

### PDF page 146 · printed page 121 · b06

````text
Cumulative sum: tensor([0.4538, 0.7290, 0.8119, 0.8798,
0.9170, 0.9475, 0.9701, 0.9886, 0.9969, 1.0000])
Tokens kept: 2
````

### PDF page 146 · printed page 121 · b07

````text
Looking at the returned cumulative probabilities, the second entry (0.7290) is just 
below the top-p threshold of 0.8, and the third entry (0.8119) exceeds it, which is why 
only the first two tokens are kept.
````

### PDF page 146 · printed page 121 · b08

````text
A more common variant of top-p filtering includes the token that exceeds the thresh­
old, as shown in the next listing.
````

### PDF page 146 · printed page 121 · b09

````text
Listing 4.12  A common top-p filtering variant
````

### PDF page 146 · printed page 121 · b10

````text
keep_mask = (cumsum - sorted_probas) < top_p
n_kept = keep_mask.sum().item()
print("Tokens kept:", n_kept)
````

### PDF page 146 · printed page 121 · b11

````text
This code returns 3 as the number of tokens kept. This follows the definition of top-p 
filtering: the smallest set of tokens is kept such that the cumulative probability mass is 
at least p.
````

### PDF page 146 · printed page 121 · b12

````text
Let’s illustrate this top filtering with a plot.
````

### PDF page 146 · printed page 121 · b13

````text
Listing 4.13  Visualizing top-p filtering
````

### PDF page 146 · printed page 121 · b14

````text
plt.bar(
    torch.arange(len(sorted_probas)), sorted_probas, 
    alpha=0.5, label="Sorted probabilities"
)
plt.step(
    torch.arange(len(cumsum)), cumsum, where="mid",
````

### PDF page 146 · printed page 121 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=146|View original page]]

### PDF page 147 · printed page 122 · b01

````text
122
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 147 · printed page 122 · b02

````text
Highlight cutoff
````

### PDF page 147 · printed page 122 · b03

````text
    color="darkorange", label="Cumulative sum"
)
 
plt.axhline(
    top_p, color="red", linestyle="--",
    label=f"top_p = {top_p}"
)
plt.axvline(
    n_kept - 0.5, color="gray", linestyle=":",
    label=f"Top-p cutoff at {n_kept} tokens"
)
 
plt.xlabel("Token rank (sorted by probability)")
plt.ylabel("Probability")
plt.legend()
plt.grid(alpha=0.3)
plt.ylim(0, 1.05)
plt.show()
````

### PDF page 147 · printed page 122 · b04

````text
The plot produced by executing the code in listing 4.13 is shown in figure 4.15. This plot 
shows the top_p = 0.8 threshold value (the dashed horizontal line) that defines which 
tokens are kept. In this case, the cumulative sum of the first two tokens is below the thresh­
old, so we exclude all other tokens to the right of the cutoff (the vertical dotted line).
````

### PDF page 147 · printed page 122 · b05

````text
Figure 4.15  Top-p 
(nucleus) filtering. 
Tokens are sorted 
by probability, and 
the smallest subset 
whose cumulative 
probability exceeds 
the threshold 
(p = 0.8) is kept for 
sampling.
````

### PDF page 147 · printed page 122 · b06

````text
To implement this threshold cutoff, we can use the following code, which first zeroes 
out all values to the right of the cutoff (the vertical dashed line in figure 4.15) and then 
restores the original sorting order.
````

### PDF page 147 · printed page 122 · visual evidence

Page inventory records 0 embedded image placements and 271 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=147|View original page]]

### PDF page 148 · printed page 123 · b01

````text
	
123
Balancing diversity and coherence with top-p sampling
````

### PDF page 148 · printed page 123 · b02

````text
Listing 4.14  Applying top-p filtering
````

### PDF page 148 · printed page 123 · b03

````text
kept_sorted = torch.where(
    keep_mask, sorted_probas,
    torch.zeros_like(sorted_probas)
)
filtered = torch.zeros_like(toy_probas).scatter(0, sorted_idx, kept_sorted)
print(filtered)
````

### PDF page 148 · printed page 123 · b04

````text
The resulting tensor follows:
````

### PDF page 148 · printed page 123 · b05

````text
tensor([0.0000, 0.0000, 0.0000, 0.0000, 0.4538, 0.0000, 0.0000, 0.0000, 
0.0829, 0.2752])
````

### PDF page 148 · printed page 123 · b06

````text
You can see that all values except the ones at index positions 4, 8, and 9 are zeroed out. 
This means that if we now use the multinomial function, only those three tokens will 
be considered. 
````

### PDF page 148 · printed page 123 · b07

````text
Finally, we renormalize these values so that they sum to one again:
````

### PDF page 148 · printed page 123 · b08

````text
denom = torch.sum(filtered).clamp_min(1e-12)
renormalized = filtered / denom
print(renormalized)
````

### PDF page 148 · printed page 123 · b09

````text
The resulting normalized tensor is as follows:
````

### PDF page 148 · printed page 123 · b10

````text
tensor([0.0000, 0.0000, 0.0000, 0.0000, 0.5589, 0.0000, 0.0000, 0.0000,
0.1021, 0.3390])
````

### PDF page 148 · printed page 123 · b11

````text
The goal of this top-p filtering is to remove tokens with low probabilities so they aren’t 
sampled later. This helps reduce nonsensical token responses in a given context.
````

### PDF page 148 · printed page 123 · b12

````text
4.5.2	
Adding a top-p filter to the text generation function
````

### PDF page 148 · printed page 123 · b13

````text
We’ve walked through the top-p filtering steps using a toy example. Now let’s add the 
four top-p filtering steps (steps 4.1–4.4 in figure 4.16) to our existing text generation 
function between the probability conversion and the sampling.
````

### PDF page 148 · printed page 123 · b14

````text
We’ll first assemble the top-p filtering steps from the previous section into a single, 
convenient function we can call.
````

### PDF page 148 · printed page 123 · b15

````text
Listing 4.15  Top-p filtering function
````

### PDF page 148 · printed page 123 · b16

````text
Step 4.1: Sort by 
descending probability
````

### PDF page 148 · printed page 123 · b17

````text
def top_p_filter(probas, top_p):
    if top_p is None or top_p >= 1.0:
        return probas
 
    sorted_probas, sorted_idx = torch.sort(probas, dim=1, descending=True) 
    cumprobas = torch.cumsum(sorted_probas, dim=1)  
 
````

### PDF page 148 · printed page 123 · b18

````text
Step 4.2: Cumulative sum
````

### PDF page 148 · printed page 123 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=148|View original page]]

### PDF page 149 · printed page 124 · b01

````text
124
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 149 · printed page 124 · b02

````text
Step 4.3.1: Keep tokens where prefix cumulative 
mass (before each token) is &lt; top_p
````

### PDF page 149 · printed page 124 · b03

````text
Step 4.3.2: Zero out 
beyond cutoff
````

### PDF page 149 · printed page 124 · b04

````text
Step 4.3.3: Map back 
````

### PDF page 149 · printed page 124 · b05

````text
to original order
````

### PDF page 149 · printed page 124 · b06

````text
    prefix = cumprobas - sorted_probas  
    keep = prefix < top_p               
    keep[:, 0] = True          
 
    kept_sorted = torch.where(          
        keep, sorted_probas,            
        torch.zeros_like(sorted_probas) 
    )
    
    filtered = torch.zeros_like(probas).scatter(1, sorted_idx, kept_sorted)
 
    denom = torch.sum(filtered, dim=1, keepdim=True).clamp_min(1e-12)
    return filtered / denom
````

### PDF page 149 · printed page 124 · b07

````text
Step 4.4: Renormalize to sum to 1
````

### PDF page 149 · printed page 124 · b08

````text
For top_p <= 0, only the highest-probability 
token is guaranteed to be kept as a fallback.
````

### PDF page 149 · printed page 124 · b09

````text
1
````

### PDF page 149 · printed page 124 · b10

````text
Load pretrained LLM
````

### PDF page 149 · printed page 124 · b11

````text
Chain-of-thought
````

### PDF page 149 · printed page 124 · b12

````text
Temperature scaling
````

### PDF page 149 · printed page 124 · b13

````text
3
````

### PDF page 149 · printed page 124 · b14

````text
2
````

### PDF page 149 · printed page 124 · b15

````text
prompting
````

### PDF page 149 · printed page 124 · b16

````text
1st inference-scaling
method
````

### PDF page 149 · printed page 124 · b17

````text
4
````

### PDF page 149 · printed page 124 · b18

````text
Top-p filtering
````

### PDF page 149 · printed page 124 · b19

````text
4.1
````

### PDF page 149 · printed page 124 · b20

````text
Sort in descending order
````

### PDF page 149 · printed page 124 · b21

````text
Get next-token scores
````

### PDF page 149 · printed page 124 · b22

````text
3.1
````

### PDF page 149 · printed page 124 · b23

````text
5
````

### PDF page 149 · printed page 124 · b24

````text
Self-consistency sampling
````

### PDF page 149 · printed page 124 · b25

````text
4.2
````

### PDF page 149 · printed page 124 · b26

````text
Compute cumulative sum
````

### PDF page 149 · printed page 124 · b27

````text
Rescale next-token scores
````

### PDF page 149 · printed page 124 · b28

````text
3.2
````

### PDF page 149 · printed page 124 · b29

````text
2nd inference-scaling
method
````

### PDF page 149 · printed page 124 · b30

````text
4.3
````

### PDF page 149 · printed page 124 · b31

````text
Apply top-p threshold
````

### PDF page 149 · printed page 124 · b32

````text
3.3
````

### PDF page 149 · printed page 124 · b33

````text
Convert next-token scores
into a probability distribution
````

### PDF page 149 · printed page 124 · b34

````text
4.4
````

### PDF page 149 · printed page 124 · b35

````text
Renormalize
````

### PDF page 149 · printed page 124 · b36

````text
Sample the next token
````

### PDF page 149 · printed page 124 · b37

````text
3.4
````

### PDF page 149 · printed page 124 · b38

````text
We combine top-p filtering with
temperature scaling; top-p filtering
is inserted between steps 3.3 and 3.4.
````

### PDF page 149 · printed page 124 · b39

````text
Figure 4.16  Integrating top-p filtering with temperature scaling. After rescaling the next-token scores, top-p 
filtering is applied between steps 3.3 and 3.4 to limit sampling to the most probable tokens.
````

### PDF page 149 · printed page 124 · b40

````text
The top_p_filter function in listing 4.15 first sorts token probabilities and com­
putes their cumulative sum. It then keeps tokens whose prefix cumulative mass (the 
````

### PDF page 149 · printed page 124 · visual evidence

Page inventory records 0 embedded image placements and 98 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=149|View original page]]

### PDF page 150 · printed page 125 · b01

````text
	
125
Balancing diversity and coherence with top-p sampling
````

### PDF page 150 · printed page 125 · b02

````text
cumulative probability before each token) is below the top_p threshold, which includes 
the token that first crosses the threshold. It zeroes out the rest, maps the kept values 
back to their original order, and renormalizes the remaining probabilities so they sum 
to 1 again.
````

### PDF page 150 · printed page 125 · b03

````text
Before we add this top_p_filter function to our text generation functions, let’s give 
it a try and see how it works with the previous temperature-scaling approach. First, we 
get the logits:
````

### PDF page 150 · printed page 125 · b04

````text
with torch.inference_mode():
    next_token_logits = model(input_token_ids)[:, -1]
print(next_token_logits.shape)
````

### PDF page 150 · printed page 125 · b05

````text
The preceding code prints the dimensions [1, 151936] for the next_token_logits 
tensor. We are now working with the real data and full vocabulary, which has 151,936 
entries.
````

### PDF page 150 · printed page 125 · b06

````text
Next, we rescale the logits into probability scores and apply temperature scaling with 
a temperature of 0.35, as before:
````

### PDF page 150 · printed page 125 · b07

````text
torch.manual_seed(123)
probas_lowT = torch.softmax(
    scale_logits_by_temperature(next_token_logits, 0.35), dim=-1
)
count_samples(probas_lowT, threshold=1, tokenizer=tokenizer)
````

### PDF page 150 · printed page 125 · b08

````text
This code is similar to what we used in the previous temperature-scaling examples, and 
it prints the following sampled outputs:
````

### PDF page 150 · printed page 125 · b09

````text
' __': 158x
' Berlin': 435x
' ____': 169x
' ______': 209x
' Munich': 3x
' Hamburg': 3x
' _____': 18x
````

### PDF page 150 · printed page 125 · b10

````text
Now, let’s add the top-p filter and see how it changes the results:
````

### PDF page 150 · printed page 125 · b11

````text
torch.manual_seed(123)
probas_lowT = torch.softmax(
    scale_logits_by_temperature(next_token_logits, 0.35), dim=-1
)
probas_lowT_filtered = top_p_filter(probas_lowT, top_p=0.8)
count_samples(probas_lowT_filtered, threshold=1, tokenizer=tokenizer)
````

### PDF page 150 · printed page 125 · b12

````text
With a top_p threshold of 0.8, which is a typical value, we exclude the lowest-probability 
tokens whose cumulative probability makes up the remaining 20%. The sampled out­
puts are now as follows:
````

### PDF page 151 · printed page 126 · b01

````text
126
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 151 · printed page 126 · b02

````text
' Berlin': 534x 
' ____': 217x 
' ______': 249x 
````

### PDF page 151 · printed page 126 · b03

````text
As you can see, we now either select the correct city (removing " Munich" and 
````

### PDF page 151 · printed page 126 · b04

````text
" Hamburg" as sampled options) or we print the underscore token, which the model 
might use to format the text as a quiz question, with ' ______' as a placeholder.
````

### PDF page 151 · printed page 126 · b05

````text
Now let’s return to our math query and add the top-p filter to the generate_text_
````

### PDF page 151 · printed page 126 · b06

````text
temp_stream_cache function we coded in listing 4.8. The updated function, now called 
````

### PDF page 151 · printed page 126 · b07

````text
generate_text_top_p_stream_cache, is shown next.
````

### PDF page 151 · printed page 126 · b08

````text
Listing 4.16  Text generation with top-p filtering
````

### PDF page 151 · printed page 126 · b09

````text
Step 3.1: Get logits
````

### PDF page 151 · printed page 126 · b10

````text
Step 3.2: Apply temperature 
````

### PDF page 151 · printed page 126 · b11

````text
scaling on logits
````

### PDF page 151 · printed page 126 · b12

````text
Step 3.3: Convert 
to probabilities
````

### PDF page 151 · printed page 126 · b13

````text
Step 3.4: Sample 
````

### PDF page 151 · printed page 126 · b14

````text
token according 
````

### PDF page 151 · printed page 126 · b15

````text
to probabilities
````

### PDF page 151 · printed page 126 · b16

````text
@torch.inference_mode()
def generate_text_top_p_stream_cache(
    model,
    token_ids,
    max_new_tokens,
    eos_token_id=None,
    temperature=0.,
    top_p=None
):
    model.eval()
    cache = KVCache(n_layers=model.cfg["n_layers"])
    model.reset_kv_cache()
 
    out = model(token_ids, cache=cache)[:, -1]  
    for _ in range(max_new_tokens):
 
        orig_device = token_ids.device
 
        if temperature is None or temperature == 0.0:
            next_token = torch.argmax(out, dim=-1, keepdim=True)
 
        else:
            logits = scale_logits_by_temperature(out, temperature)  
            probas = torch.softmax(logits, dim=-1)  
 
            probas = top_p_filter(probas, top_p)  
 
            next_token = torch.multinomial(probas.cpu(), num_samples=1) 
            next_token = next_token.to(orig_device)
 
        if (eos_token_id is not None
                and torch.all(next_token == eos_token_id)):
            break
 
        yield next_token
        out = model(next_token, cache=cache)[:, -1]
````

### PDF page 151 · printed page 126 · b17

````text
(New) Step 4: Apply top-p 
filter to probabilities
````

### PDF page 151 · printed page 126 · visual evidence

Page inventory records 0 embedded image placements and 11 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=151|View original page]]

### PDF page 152 · printed page 127 · b01

````text
	
127
Improving response accuracy with self-consistency
````

### PDF page 152 · printed page 127 · b02

````text
Let’s plug this new text generation function into generate_text_stream_concat_flex, 
as we did before with the temperature-scaling version of the text generation function:
````

### PDF page 152 · printed page 127 · b03

````text
torch.manual_seed(123)
response = generate_text_stream_concat_flex(
    model, tokenizer, prompt, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_top_p_stream_cache,
    temperature=0.5,
    top_p=0.8, 
)
````

### PDF page 152 · printed page 127 · b04

````text
The output is " \boxed{18}", which is still incorrect. Everything we have done so far is 
to let us sample different outputs. In the next section, we’ll use generate_text_stream_
````

### PDF page 152 · printed page 127 · b05

````text
concat_flex with our augmented text generation function (generate_text_top_p_
````

### PDF page 152 · printed page 127 · b06

````text
stream_cache) to sample different outputs when implementing the self-consistency 
inference-time-scaling technique.
````

### PDF page 152 · printed page 127 · b07

````text
Top-k filtering
````

### PDF page 152 · printed page 127 · b08

````text
Top-k filtering is another way to limit the set of candidate next tokens during sampling. 
Instead of keeping all tokens whose cumulative probability stays below a threshold 
(as in top-p), top-k keeps only the k most likely tokens based on the model’s logits.
````

### PDF page 152 · printed page 127 · b09

````text
After sorting the vocabulary by probability, everything past the first k entries is 
removed. The remaining k tokens are then renormalized and sampled from.
````

### PDF page 152 · printed page 127 · b10

````text
In short, top-k keeps a fixed number of the most likely tokens, whereas top-p keeps a 
variable number of tokens depending on their cumulative mass.
````

### PDF page 152 · printed page 127 · b11

````text
Top-k is simpler to implement, and I covered it in my Build a Large Language Model 
(From Scratch) book. Top-p sampling has become more popular recently.
````

### PDF page 152 · printed page 127 · b12

````text
Exercise 4.2: Using temperature scaling and top-p filtering on MATH-500
````

### PDF page 152 · printed page 127 · b13

````text
Modify the evaluate_math500_stream function from listing 3.15 to see whether add­
ing temperature scaling and top-p sampling will change the MATH-500 accuracy of the 
base model. You can use a setting of 0.9 for both temperature scaling and top-p.
````

### PDF page 152 · printed page 127 · b14

````text
4.6	
Improving response accuracy with self-consistency
````

### PDF page 152 · printed page 127 · b15

````text
Now that we’ve coded the temperature scaling and top-p filtering, we are ready to imple­
ment our second inference-time-scaling technique in this chapter: self-­consistency 
sampling.
````

### PDF page 152 · printed page 127 · b16

````text
The idea behind self-consistency sampling was introduced in the Google Research 
paper “Self-Consistency Improves Chain-of-Thought Reasoning in Language Models” 
````

### PDF page 152 · printed page 127 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=152|View original page]]

### PDF page 153 · printed page 128 · b01

````text
128
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 153 · printed page 128 · b02

````text
(https://arxiv.org/abs/2203.1117). Despite the fancy name, self-consistency sampling 
is essentially a form of majority voting: we use temperature scaling and top-p filtering to 
generate multiple answers, and then we select the most frequent one, as shown in figure 
4.17.
````

### PDF page 153 · printed page 128 · b03

````text
Load pretrained LLM
````

### PDF page 153 · printed page 128 · b04

````text
1
````

### PDF page 153 · printed page 128 · b05

````text
Chain-of-thought
````

### PDF page 153 · printed page 128 · b06

````text
Temperature scaling
````

### PDF page 153 · printed page 128 · b07

````text
Logprob scoring
````

### PDF page 153 · printed page 128 · b08

````text
3
````

### PDF page 153 · printed page 128 · b09

````text
6
````

### PDF page 153 · printed page 128 · b10

````text
2
````

### PDF page 153 · printed page 128 · b11

````text
prompting
````

### PDF page 153 · printed page 128 · b12

````text
1st inference-scaling
method
````

### PDF page 153 · printed page 128 · b13

````text
Top-p filtering
````

### PDF page 153 · printed page 128 · b14

````text
Self-refinement
````

### PDF page 153 · printed page 128 · b15

````text
4
````

### PDF page 153 · printed page 128 · b16

````text
7
````

### PDF page 153 · printed page 128 · b17

````text
5
````

### PDF page 153 · printed page 128 · b18

````text
Self-consistency sampling
````

### PDF page 153 · printed page 128 · b19

````text
Sample multiple
answers from
the LLM.
````

### PDF page 153 · printed page 128 · b20

````text
2nd inference-scaling
method
````

### PDF page 153 · printed page 128 · b21

````text
LLM responses
````

### PDF page 153 · printed page 128 · b22

````text
User prompt
````

### PDF page 153 · printed page 128 · b23

````text
83 
18 
83 
54 
22 
````

### PDF page 153 · printed page 128 · b24

````text
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 153 · printed page 128 · b25

````text
Most frequent answer: 83
````

### PDF page 153 · printed page 128 · b26

````text
Figure 4.17  The self-consistency sampling method generates multiple responses from the LLM and selects the 
most frequent answer, improving answer accuracy through majority voting.
````

### PDF page 153 · printed page 128 · b27

````text
The self-consistency sampling technique shown in figure 4.17 counts as an inference-­
time-scaling technique because we don’t update the model itself, and we expend more 
compute resources to improve response accuracy.
````

### PDF page 153 · printed page 128 · b28

````text
To build our voting-based inference-time pipeline, we’ll reuse the generation code 
from chapter 2, the answer extraction logic from chapter 3, and the sampling controls 
from this chapter. Thanks to the generate_text_stream_concat_flex function, the 
self-consistency code implementation is relatively straightforward. The main proce­
dure can be summarized in three steps, as illustrated in figure 4.18.
````

### PDF page 153 · printed page 128 · b29

````text
To implement the three steps illustrated in figure 4.18, we simply call generate_­
````

### PDF page 153 · printed page 128 · b30

````text
text_stream_concat_flex repeatedly to generate multiple answers and reuse the 
````

### PDF page 153 · printed page 128 · b31

````text
extract_final_candidate function from chapter 3. The only new code is to implement 
the majority voting based on answer frequency.
````

### PDF page 153 · printed page 128 · visual evidence

Page inventory records 0 embedded image placements and 70 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=153|View original page]]

### PDF page 154 · printed page 129 · b01

````text
	
129
Improving response accuracy with self-consistency
````

### PDF page 154 · printed page 129 · b02

````text
Input
````

### PDF page 154 · printed page 129 · b03

````text
Step 1: Sample multiple answers with
temperature greater than 0 and top-
````

### PDF page 154 · printed page 129 · b04

````text
LLM
Half the value of 3x-9 is
x+37. What is the value of x?
````

### PDF page 154 · printed page 129 · b05

````text
...
````

### PDF page 154 · printed page 129 · b06

````text
...
````

### PDF page 154 · printed page 129 · b07

````text
Step 6: Simplify:
````

### PDF page 154 · printed page 129 · b08

````text
Finally, we add 9 to both sides
of the equation to solve for
$x$:
````

### PDF page 154 · printed page 129 · b09

````text
\boxed{26}
````

### PDF page 154 · printed page 129 · b10

````text
$$x = 83$$
````

### PDF page 154 · printed page 129 · b11

````text
\[
x = 83
\]
````

### PDF page 154 · printed page 129 · b12

````text
Therefore, the value of $x$ is $
\boxed{83}$.
````

### PDF page 154 · printed page 129 · b13

````text
,
\boxed{83}$.
````

### PDF page 154 · printed page 129 · b14

````text
Therefore, the value of x is
\boxed{83}.
````

### PDF page 154 · printed page 129 · b15

````text
Output 1
````

### PDF page 154 · printed page 129 · b16

````text
Output 2
Output 5
````

### PDF page 154 · printed page 129 · b17

````text
83
83
5
````

### PDF page 154 · printed page 129 · b18

````text
Step 2: Extract the final boxed
answer from each output
````

### PDF page 154 · printed page 129 · b19

````text
Step 3: Choose the most frequent final answer
````

### PDF page 154 · printed page 129 · b20

````text
83
````

### PDF page 154 · printed page 129 · b21

````text
Figure 4.18  The three main steps for implementing self-consistency sampling. First, we generate multiple 
answers for the same prompt using a temperature greater than zero and top-p filtering. Second, we extract the final 
boxed answer from each generated solution. Third, we select the most frequently extracted answer as the final 
prediction.
````

### PDF page 154 · printed page 129 · b22

````text
Listing 4.17  Text generation with top-p filtering
````

### PDF page 154 · printed page 129 · b23

````text
1) Sample multiple answers
````

### PDF page 154 · printed page 129 · b24

````text
from reasoning_from_scratch.ch03 import extract_final_candidate
from collections import Counter
 
def self_consistency_vote(
    model, tokenizer, prompt, device,
    num_samples=10, temperature=0.8, top_p=0.9, max_new_tokens=2048,
    show_progress=True, show_long_answer=False, seed=None,
):
    full_answers, short_answers = [], []
 
    for i in range(num_samples):  
        if seed is not None:
            torch.manual_seed(seed + i + 1)
 
        answer = generate_text_stream_concat_flex(
            model=model, tokenizer=tokenizer, prompt=prompt, device=device,
            max_new_tokens=max_new_tokens, verbose=show_long_answer,
            generate_func=generate_text_top_p_stream_cache,
            temperature=temperature, top_p=top_p,
        )
 
````

### PDF page 154 · printed page 129 · visual evidence

Page inventory records 0 embedded image placements and 63 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=154|View original page]]

### PDF page 155 · printed page 130 · b01

````text
130
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 155 · printed page 130 · b02

````text
2) Extract the final (short) 
answer from each answer
````

### PDF page 155 · printed page 130 · b03

````text
3) Choose the most frequent final 
answer (self-consistency vote)
````

### PDF page 155 · printed page 130 · b04

````text
        short = extract_final_candidate(           
            answer, fallback="number_then_full"    
        )                                          
        full_answers.append(answer)
        short_answers.append(short)
        if show_progress:
            print(f"[Sample {i+1}/{num_samples}] → {short!r}")
 
    counts = Counter(short_answers)
    groups = {s: [] for s in counts}
    for idx, s in enumerate(short_answers):
        groups[s].append(idx)
 
    mc = counts.most_common()  
    if not mc:
        majority_winners, final_answer = [], None
    else:
        top_freq = mc[0][1]
        majority_winners = [s for s, f in mc if f == top_freq]
        final_answer = mc[0][0] if len(majority_winners) == 1 else None
 
    return {
        "full_answers": full_answers,
        "short_answers": short_answers,
        "counts": dict(counts),
        "groups": groups,
        "majority_winners": majority_winners,
        "final_answer": final_answer,
    }
````

### PDF page 155 · printed page 130 · b05

````text
In short, the self-consistency method in listing 4.17 does the following:
````

### PDF page 155 · printed page 130 · b06

````text
1	 Samples multiple answers with temperature greater than 0 and top-p
````

### PDF page 155 · printed page 130 · b07

````text
2	 Extracts the final boxed answer from each response
````

### PDF page 155 · printed page 130 · b08

````text
3	 Chooses the most frequent final answer
````

### PDF page 155 · printed page 130 · b09

````text
Note that in our implementation, we use a for loop to generate these answers sequen­
tially. In practice, it’s also common to generate the answers on different devices so the 
sampling can be parallelized.
````

### PDF page 155 · printed page 130 · b10

````text
Furthermore, in the preceding code, we set the random seed for each round 
individually:
````

### PDF page 155 · printed page 130 · b11

````text
        if seed is not None:
            torch.manual_seed(seed + i + 1)
````

### PDF page 155 · printed page 130 · b12

````text
Technically, this is not necessary; setting the random seed once should be sufficient to 
generate diverse samples. This explicit seeding is useful if we want to rerun some of the 
rounds individually.
````

### PDF page 155 · printed page 130 · b13

````text
Let’s try this function and see what we get:
````

### PDF page 155 · printed page 130 · b14

````text
results = self_consistency_vote(
    model,
````

### PDF page 155 · printed page 130 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=155|View original page]]

### PDF page 156 · printed page 131 · b01

````text
	
131
Improving response accuracy with self-consistency
````

### PDF page 156 · printed page 131 · b02

````text
    tokenizer,
    prompt,
    device=device,
    num_samples=5,
    temperature=0.8,
    top_p=0.9,
    max_new_tokens=2048,
    seed=123,
    show_progress=True,
)
````

### PDF page 156 · printed page 131 · b03

````text
The printed results are as follows:
````

### PDF page 156 · printed page 131 · b04

````text
[Sample 1/5] → '83'
[Sample 2/5] → '22'
[Sample 3/5] → '54'
[Sample 4/5] → '83'
[Sample 5/5] → '61'
````

### PDF page 156 · printed page 131 · b05

````text
Since 83 is the most frequent answer, the final answer is 83 (we can access this number 
programmatically via results["final_answer"]). If you want to read the explanation 
and full answer, you can access one of the correct solutions returning 83; for example, 
````

### PDF page 156 · printed page 131 · b06

````text
print(results["full_answers"][0]) prints the following:
````

### PDF page 156 · printed page 131 · b07

````text
To find the value of x, let's solve the equation step by step. 
 
1. **Given Equation:** 
   \[ 
   \frac{1}{2} \times (3x - 9) = x + 37 
   \] 
 
# ...
 
**Final Answer:** 
\[ 
\boxed{83} 
\] 
````

### PDF page 156 · printed page 131 · b08

````text
With this self-consistency approach, we were finally able to generate the correct answer. 
(Note that the results may vary when running the code on an "mps" or "cuda" device.)
````

### PDF page 156 · printed page 131 · b09

````text
The self_consistency_vote function does not currently handle ties, so if multiple 
samples have the same frequency, it returns None as the final answer. In the next chapter, 
we’ll implement a scoring method to calculate the confidence of a given answer, which 
can be used as a tiebreaker.
````

### PDF page 156 · printed page 131 · b10

````text
Exercise 4.3: Using self-consistency sampling on MATH-500
````

### PDF page 156 · printed page 131 · b11

````text
Modify the evaluate_math500_stream function from listing 3.15 to evaluate whether 
self-consistency sampling improves the MATH-500 accuracy of the base model. Use a 
sample size of 3 and set both temperature and top-p to 0.9.
````

### PDF page 156 · printed page 131 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=156|View original page]]

### PDF page 157 · printed page 132 · b01

````text
132
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 157 · printed page 132 · b02

````text
(continued)
````

### PDF page 157 · printed page 132 · b03

````text
As part of this exercise, implement tiebreaking so that ties are resolved by the first 
answer appearing in the sample list. For example, if the sample answers are 13, 15, 
13, 15, 16, the selected answer should be 13.
````

### PDF page 157 · printed page 132 · b04

````text
Note that you don’t have to modify self_consistency_vote itself to implement this 
tiebreaking rule; you can work with the results dictionary returned by the function 
instead.
````

### PDF page 157 · printed page 132 · b05

````text
Exercise 4.4: Early stopping in self-consistency sampling
````

### PDF page 157 · printed page 132 · b06

````text
To improve computational efficiency, implement an early-stopping version of self­-
consistency that ends the sampling once more than half of the answers agree.
````

### PDF page 157 · printed page 132 · b07

````text
Choosing temperature and top-p settings
````

### PDF page 157 · printed page 132 · b08

````text
We’ve already discussed temperature, but the practical question is how much ran­
domness we should introduce for self-consistency sampling. Our goal is not to make 
the model as random as possible, but to generate answers that are diverse enough 
for majority voting to help, while still keeping most samples sensible. In practice, tem­
perature values around 0.5 to 0.9 and top-p values around 0.7 to 0.9 are reasonable 
starting points.
````

### PDF page 157 · printed page 132 · b09

````text
As a rule of thumb, if all long answers look nearly identical, it’s a good idea to gently 
increase the temperature or the top-p value to encourage more diversity. If the long 
answers start to look off or nonsensical, the settings are likely too aggressive and 
should be reduced, usually by lowering the temperature first. Here, a “long” answer 
refers to the full answer before extracting the final boxed result. You can inspect the 
long answers in the results dictionary returned by the self_consistency_vote func­
tion or run the function with the show_long_answer=True setting.
````

### PDF page 157 · printed page 132 · b10

````text
You may recall that the paper describing this technique was titled “Self-Consistency 
Improves Chain-of-Thought Reasoning in Language Models.” How does the “chain-
of-thought reasoning” aspect factor into this? Chain-of-thought reasoning here simply 
refers to the chain-of-thought prompting we introduced earlier in this chapter, when 
we modified the prompt via "\n\n Explain step by step." so that the LLM generates 
longer responses.
````

### PDF page 157 · printed page 132 · b11

````text
Let’s combine chain-of-thought prompting with self-consistency sampling:
````

### PDF page 157 · printed page 132 · b12

````text
results = self_consistency_vote(
    model,
    tokenizer,
    prompt + "\n\nExplain step by step.",
````

### PDF page 157 · printed page 132 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=157|View original page]]

### PDF page 158 · printed page 133 · b01

````text
	
133
Improving response accuracy with self-consistency
````

### PDF page 158 · printed page 133 · b02

````text
    device=device,
    num_samples=5,
    temperature=0.8,
    top_p=0.9,
    max_new_tokens=2048,
    seed=123,
    show_progress=True,
)
````

### PDF page 158 · printed page 133 · b03

````text
In this case, all five answers are 83 (correct), likely because the question is relatively 
simple for the LLM when using chains of thought. It would be more interesting to see 
how well the model performs on the entire MATH-500 dataset. The results from vari­
ous experiments are shown in table 4.1.
````

### PDF page 158 · printed page 133 · b04

````text
Table 4.1  MATH-500 task accuracy for different methods
````

### PDF page 158 · printed page 133 · b05

````text
Method
Model
Accuracy
Time
````

### PDF page 158 · printed page 133 · b06

````text
1
Baseline (chapter 3), greedy decoding
Base
15.2%
10.1 min
````

### PDF page 158 · printed page 133 · b07

````text
2
Baseline (chapter 3), greedy decoding
Reasoning
48.2%
182.1 min
````

### PDF page 158 · printed page 133 · b08

````text
3
Chain-of-thought prompting (CoT)
Base
40.6%
84.5 min
````

### PDF page 158 · printed page 133 · b09

````text
4
Temperature and top-p (Top-p)
Base
17.8%
30.7 min
````

### PDF page 158 · printed page 133 · b10

````text
5
Top-p + self-consistency (n=3)
Base
29.6%
97.6 min
````

### PDF page 158 · printed page 133 · b11

````text
6
Top-p + self-consistency (n=5)
Base
27.8%
116.8 min
````

### PDF page 158 · printed page 133 · b12

````text
7
Top-p + self-consistency (n=10)
Base
31.6%
300.4 min
````

### PDF page 158 · printed page 133 · b13

````text
8
Top-p + CoT
Base
33.4%
129.2 min
````

### PDF page 158 · printed page 133 · b14

````text
9
Self-consistency (n=3) + Top-p + CoT
Base
42.2%
211.6 min
````

### PDF page 158 · printed page 133 · b15

````text
10
Self-consistency (n=5) + Top-p + CoT
Base
48.0%
452.9 min
````

### PDF page 158 · printed page 133 · b16

````text
11
Self-consistency (n=10) + Top-p + CoT
Base
52.0%
862.6 min
````

### PDF page 158 · printed page 133 · b17

````text
12
Self-consistency (n=3) + Top-p + CoT
Reasoning
55.2%
544.4 min
````

### PDF page 158 · printed page 133 · b18

````text
For brevity, methods labeled “Top-p” in table 4.1 use both temperature scaling and 
top-p sampling. The accuracy values shown in the table were computed on all 500 sam­
ples in the MATH-500 test set using a "cuda" GPU (DGX Spark). 
````

### PDF page 158 · printed page 133 · b19

````text
Let’s go through the results one by one. The n = 3 abbreviation means that we used a 
sample size of 3 for self-consistency sampling. Rows 1 and 2 show the results of the base 
and reasoning variants using the code from chapter 3; that is, we used the text genera­
tion function without temperature scaling or top-p filtering. This text generation func­
tion simply selects the token with the highest score at each step (greedy decoding). We 
````

### PDF page 158 · printed page 133 · visual evidence

Page inventory records 0 embedded image placements and 76 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=158|View original page]]

### PDF page 159 · printed page 134 · b01

````text
134
Chapter 4  Improving reasoning with inference-time scaling
````

### PDF page 159 · printed page 134 · b02

````text
can see that the reasoning variant has approximately three times the accuracy but also a 
substantially longer running time, since it generates more tokens.
````

### PDF page 159 · printed page 134 · b03

````text
In row 3, we see the results for the chain-of-thought prompting approach using the 
````

### PDF page 159 · printed page 134 · b04

````text
"\n\nExplain step by step." prompt modification. As you can see, this boosts the base 
model’s accuracy from approximately 15% to 40%.
````

### PDF page 159 · printed page 134 · b05

````text
Row 4 shows what happens when we add temperature scaling and top-p sampling to 
the base model. (All experiments involving temperature scaling and top-p sampling 
in table 4.1 used a setting of 0.9 for both.) The accuracy over the base model in row 1 
improves only moderately, from 15.2% to 17.8%. This is expected because tempera­
ture scaling and top-p sampling merely help us control sampling diversity but are not 
inference-time-scaling techniques themselves. We can also see that the running time 
increased from 10.1 min to 30.7 min. This is not due to sampling code overhead, but 
rather because the model now generates longer responses in some cases.
````

### PDF page 159 · printed page 134 · b06

````text
Rows 5–7 show the self-consistency scaling results. Increasing the number of samples 
from 3 to 10 further improves accuracy to 31.6%, but it also significantly increases the 
running time. In this case, there is almost no accuracy advantage to using 10 instead of 
3 samples.
Row 8 shows temperature scaling and top-p sampling combined with chain-of-
thought prompting. In this case, sampling makes the chain-of-thought results worse 
(33.4% compared to 40.6% in row 3). Combining chain-of-thought prompting with 
self-consistency improves accuracy to 52% with a sample size of 10, but it also substan­
tially increases the running time to a staggering 862.6 minutes.
````

### PDF page 159 · printed page 134 · b07

````text
In practice, if you have access to multiple GPUs, the different samples in self-­
consistency sampling can be computed in parallel rather than sequentially. This would 
still use the same amount of compute, but it could be spread across GPUs to generate 
the results faster.
````

### PDF page 159 · printed page 134 · b08

````text
Lastly, in row 12, we can see that the reasoning variant also benefits from self-­
consistency sampling, increasing its accuracy from 48.2% in row 2 to 55.2%. Again, this 
comes with increased running time.
````

### PDF page 159 · printed page 134 · b09

````text
The takeaway is that the results in table 4.1 highlight the tradeoff in inference-time 
scaling: better accuracy for more compute.
````

### PDF page 159 · printed page 134 · b10

````text
One major downside of the self-consistency sampling approach in this chapter is that 
it relies on a final boxed answer that we can extract for majority voting. This method is 
trickier to apply to problems that don’t have numeric or short final answers.
````

### PDF page 159 · printed page 134 · b11

````text
In the next chapter, as illustrated in figure 4.19, we will implement a different and 
more versatile inference-time-scaling method called self-refinement, in which the model 
iteratively improves its own answers.
````

### PDF page 160 · printed page 135 · b01

````text
	
135
Summary
````

### PDF page 160 · printed page 135 · b02

````text
Stage 4: Reasoning
````

### PDF page 160 · printed page 135 · b03

````text
Stage 2: Measuring
````

### PDF page 160 · printed page 135 · b04

````text
performance
````

### PDF page 160 · printed page 135 · b05

````text
with training
(chapters 6 to 8)
````

### PDF page 160 · printed page 135 · b06

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 160 · printed page 135 · b07

````text
Stage 1: LLM basics
````

### PDF page 160 · printed page 135 · b08

````text
4
````

### PDF page 160 · printed page 135 · b09

````text
2
````

### PDF page 160 · printed page 135 · b10

````text
without training
(chapters 4 and 5)
````

### PDF page 160 · printed page 135 · b11

````text
(chapter 2)
````

### PDF page 160 · printed page 135 · b12

````text
Evaluation
````

### PDF page 160 · printed page 135 · b13

````text
Training
techniques
````

### PDF page 160 · printed page 135 · b14

````text
3
````

### PDF page 160 · printed page 135 · b15

````text
1
````

### PDF page 160 · printed page 135 · b16

````text
Conventional
````

### PDF page 160 · printed page 135 · b17

````text
LLM
````

### PDF page 160 · printed page 135 · b18

````text
Inference
techniques
````

### PDF page 160 · printed page 135 · b19

````text
Reinforcement
````

### PDF page 160 · printed page 135 · b20

````text
Benchmark-based
````

### PDF page 160 · printed page 135 · b21

````text
learning
````

### PDF page 160 · printed page 135 · b22

````text
evaluation
````

### PDF page 160 · printed page 135 · b23

````text
Loading pretrained
````

### PDF page 160 · printed page 135 · b24

````text
Advanced text
generation and voting
````

### PDF page 160 · printed page 135 · b25

````text
weights
````

### PDF page 160 · printed page 135 · b26

````text
Judgment-based
````

### PDF page 160 · printed page 135 · b27

````text
Distillation
````

### PDF page 160 · printed page 135 · b28

````text
evaluation
````

### PDF page 160 · printed page 135 · b29

````text
Text generation
````

### PDF page 160 · printed page 135 · b30

````text
Self-refinement
````

### PDF page 160 · printed page 135 · b31

````text
In this chapter, we extended the text
generation function and implemented
a voting-based technique to improve
answer accuracy.
````

### PDF page 160 · printed page 135 · b32

````text
The next chapter introduces an
inference-time-scaling technique
where the model iteratively
improves its own answers.
````

### PDF page 160 · printed page 135 · b33

````text
Figure 4.19  Summary of this chapter’s focus on inference-time techniques. Here, the text generation function was 
extended with a voting-based method to improve answer accuracy. The next chapter introduces self-refinement, in 
which the model iteratively improves its responses.
````

### PDF page 160 · printed page 135 · b34

````text
Summary
````

### PDF page 160 · printed page 135 · b35

````text
¡ Reasoning abilities and answer accuracy can be improved without retraining the 
````

### PDF page 160 · printed page 135 · b36

````text
model by increasing compute at inference time (inference-time scaling).
````

### PDF page 160 · printed page 135 · b37

````text
¡ A flexible text generation wrapper (generate_text_stream_concat_flex) allows 
````

### PDF page 160 · printed page 135 · b38

````text
different sampling strategies to be plugged in without changing the surrounding 
code.
````

### PDF page 160 · printed page 135 · b39

````text
¡ Next tokens are produced from logits via softmax.
````

### PDF page 160 · printed page 135 · b40

````text
¡ Temperature scaling changes logits to control the diversity of the generated text.
````

### PDF page 160 · printed page 135 · b41

````text
¡ Top-p (nucleus) sampling filters out low-probability tokens to reduce the chance 
````

### PDF page 160 · printed page 135 · b42

````text
of generating nonsensical answers.
````

### PDF page 160 · printed page 135 · b43

````text
¡ Chain-of-thought prompting (such as “Explain step by step.”) often yields more 
````

### PDF page 160 · printed page 135 · b44

````text
accurate answers by encouraging the model to write out its intermediate reasoning, 
though it increases the number of generated tokens and, in turn, the runtime cost.
````

### PDF page 160 · printed page 135 · b45

````text
¡ Self-consistency sampling generates multiple answers, extracts the final boxed 
````

### PDF page 160 · printed page 135 · b46

````text
result from each, and selects the most frequent answer via majority vote to 
improve answer accuracy.
````

### PDF page 160 · printed page 135 · b47

````text
¡ Experiments on the MATH-500 dataset show that combining chain-of-thought 
````

### PDF page 160 · printed page 135 · b48

````text
prompting with self-consistency can substantially boost accuracy compared to 
the baseline without sampling, at the cost of much longer running times.
````

### PDF page 160 · printed page 135 · b49

````text
¡ The central tradeoff of inference-time scaling is higher accuracy in exchange for 
````

### PDF page 160 · printed page 135 · b50

````text
more compute.
````

### PDF page 160 · printed page 135 · visual evidence

Page inventory records 0 embedded image placements and 40 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=160|View original page]]
