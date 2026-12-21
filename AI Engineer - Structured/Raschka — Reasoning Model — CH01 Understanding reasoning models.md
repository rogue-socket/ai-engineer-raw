# Understanding reasoning models

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=26|Original PDF pages 26–42]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Understanding reasoning models

### PDF page 26 · printed page 1 · b01

````text
Understanding 
reasoning models
````

### PDF page 26 · printed page 1 · b02

````text
1
````

### PDF page 26 · printed page 1 · b03

````text
This chapter covers
````

### PDF page 26 · printed page 1 · b04

````text
¡ What “reasoning” means for a large language 
````

### PDF page 26 · printed page 1 · b05

````text
model
````

### PDF page 26 · printed page 1 · b06

````text
¡ Reviewing the conventional pretraining and 
````

### PDF page 26 · printed page 1 · b07

````text
post-training stages of LLMs
````

### PDF page 26 · printed page 1 · b08

````text
¡ Introducing key approaches to improving 
````

### PDF page 26 · printed page 1 · b09

````text
reasoning abilities in LLMs
````

### PDF page 26 · printed page 1 · b10

````text
¡ How reasoning differs from pattern matching
````

### PDF page 26 · printed page 1 · b11

````text
¡ Why we should build reasoning models from 
````

### PDF page 26 · printed page 1 · b12

````text
scratch
````

### PDF page 26 · printed page 1 · b13

````text
Welcome to the next stage of large language models (LLMs): reasoning. LLMs have 
transformed how we process and generate text, but their success has been largely 
driven by statistical pattern recognition. New advances in reasoning methods now 
enable LLMs to tackle more complex tasks, such as solving logical puzzles and mul­
tistep math problems.
````

### PDF page 26 · printed page 1 · b14

````text
1
````

### PDF page 26 · printed page 1 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=26|View original page]]

### PDF page 27 · printed page 2 · b01

````text
2
Chapter 1  Understanding reasoning models
````

### PDF page 27 · printed page 2 · b02

````text
Moreover, reasoning is an essential technique for making AI agents practical, such as 
when an agent has to break a task into steps, use tools, and recover from mistakes. Rea­
soning LLMs are already used in agent applications such as OpenClaw.
````

### PDF page 27 · printed page 2 · b03

````text
In this book, you’ll learn the inner workings of LLM reasoning methods through 
a hands-on, code-first approach. We’ll start with a pretrained LLM and extend it step 
by step with reasoning capabilities. We’ll implement these reasoning components our­
selves, from scratch, to see how these methods work in practice.
````

### PDF page 27 · printed page 2 · b04

````text
If you are curious about how LLMs themselves are built and trained, my earlier book, 
Build a Large Language Model (From Scratch), also published by Manning (http://mng
.bz/orYv), covers these foundations in detail, but it’s not required to follow along here.
````

### PDF page 27 · printed page 2 · b05

````text
Even if you just have a cursory knowledge of how LLMs are built, by the end of this 
book, you will understand how reasoning models work and be equipped to design, pro­
totype, and evaluate the main methods for improving reasoning in LLMs.
````

### PDF page 27 · printed page 2 · b06

````text
When working with reasoning models, it’s crucial to know how to automatically 
check whether answers are correct on tasks such as math and how to turn a general-­
purpose model into a smaller reasoning model. We will use math examples throughout 
the book because they are easy to check automatically, but you do not need advanced 
math knowledge to follow along. Understanding reasoning methods is the central 
focus of this book.
````

### PDF page 27 · printed page 2 · b07

````text
With its focus on practical applications and explanations, this book is intended for 
LLM engineers, machine learning researchers, applied scientists, and software develop­
ers. Understanding how reasoning models are set up will help us judge when a standard 
LLM is sufficient and when extra reasoning machinery is worth the added complexity, 
cost, and latency. It will also help us design better evaluations, debug failures on mul­
tistep tasks, and adapt reasoning techniques to real products and research workflows.
````

### PDF page 27 · printed page 2 · b08

````text
1.1	
Defining reasoning in the context of LLMs
````

### PDF page 27 · printed page 2 · b09

````text
In this book, I use the term reasoning in a practical engineering sense rather than a 
philosophical one. In the context of LLMs, reasoning refers to a model generating 
intermediate steps before producing its final answer.
````

### PDF page 27 · printed page 2 · b10

````text
These intermediate steps may appear as visible step-by-step explanations, or they may 
be enclosed in special tags such as <think>...</think> and be hidden from the user. In 
either case, the core idea remains the same. The model is encouraged or trained to 
use tokens for intermediate problem-solving steps rather than jumping directly to the 
conclusion.
````

### PDF page 27 · printed page 2 · b11

````text
Correspondingly, I use reasoning model to mean an LLM that has been improved, 
either through training or prompting techniques, to produce such intermediate steps, 
which often increases accuracy on complex tasks such as coding, logical puzzles, and 
math problems.
````

### PDF page 27 · printed page 2 · b12

````text
Before we get to the coding portions of this book, I will briefly discuss the main tech­
niques that improve these reasoning behaviors and how they relate to pattern matching 
and logical reasoning. This will lay the groundwork for later discussions of how LLMs 
````

### PDF page 28 · printed page 3 · b01

````text
	
3
Defining reasoning in the context of LLMs
````

### PDF page 28 · printed page 3 · b02

````text
are currently built, how they handle reasoning tasks, and what they are and are not so 
good at.
````

### PDF page 28 · printed page 3 · b03

````text
Chain-of-thought (CoT)
````

### PDF page 28 · printed page 3 · b04

````text
This style of generating intermediate steps is often referred to as chain of thought 
(CoT). Researchers and engineers often say that the model “thinks” through the prob­
lem step by step, meaning that it makes its intermediate reasoning process explicit 
and easier to follow. In this book, I use the terms reasoning and thinking in that com­
mon engineering sense. This does not imply that LLMs actually reason or think in the 
same way humans do.
````

### PDF page 28 · printed page 3 · b05

````text
Figure 1.1 illustrates how a conventional LLM generates the answer to a user’s ques­
tion. A conventional LLM might not show how it came up with its answer, and while 
the answer might be correct, it doesn’t help the user understand the process behind it.
````

### PDF page 28 · printed page 3 · b06

````text
The question or task
provided by the user
````

### PDF page 28 · printed page 3 · b07

````text
Prompt: Alice has 3 apples and Bob has 5 apples.
Alice gives 1 apple to Bob.
How many apples do they have together?
````

### PDF page 28 · printed page 3 · b08

````text
User
````

### PDF page 28 · printed page 3 · b09

````text
Conventional LLM
Answer: 8 apples
````

### PDF page 28 · printed page 3 · b10

````text
The output that the LLM
generates to answer the
user’s question
````

### PDF page 28 · printed page 3 · b11

````text
Figure 1.1  A simplified illustration of how a conventional, nonreasoning LLM might respond to a 
question with a short answer
````

### PDF page 28 · printed page 3 · b12

````text
Figure 1.2 illustrates a simple example of multistep (CoT) reasoning in an LLM. The 
LLM-produced intermediate reasoning steps look very much like a person articulat­
ing internal thoughts aloud. How closely these methods (and the resulting reasoning 
processes) mirror human reasoning remains an open research question, one this book 
does not attempt to answer.
````

### PDF page 28 · printed page 3 · b13

````text
While figure 1.2 is a typical example of chain-of-thought reasoning, it’s important to 
emphasize that LLM reasoning differs from traditional, deterministic reasoning. For 
instance, a symbolic logic engine or theorem prover follows strict, rule-based steps that 
guarantee consistency and correctness. It works like following a recipe in which every 
step is fixed and must produce the same result each time. If you follow the steps exactly, 
you will always end up with the same dish.
````

### PDF page 28 · printed page 3 · visual evidence

Page inventory records 0 embedded image placements and 20 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=28|View original page]]

### PDF page 29 · printed page 4 · b01

````text
4
Chapter 1  Understanding reasoning models
````

### PDF page 29 · printed page 4 · b02

````text
The question or task
provided by the user
````

### PDF page 29 · printed page 4 · b03

````text
Prompt: Alice has 3 apples and Bob has 5 apples.
Alice gives 1 apple to Bob.
How many apples do they have together?
````

### PDF page 29 · printed page 4 · b04

````text
User
````

### PDF page 29 · printed page 4 · b05

````text
Reasoning LLM
````

### PDF page 29 · printed page 4 · b06

````text
Step 1: Identify initial counts
(Alice = 3, Bob = 5)
````

### PDF page 29 · printed page 4 · b07

````text
Step 2: Update counts after transfer
(Alice = 2, Bob = 6)
````

### PDF page 29 · printed page 4 · b08

````text
Step 3: Calculate total: 2 + 6 = 8
````

### PDF page 29 · printed page 4 · b09

````text
Intermediate reasoning
steps (chain of thought)
````

### PDF page 29 · printed page 4 · b10

````text
Answer: 8 apples
````

### PDF page 29 · printed page 4 · b11

````text
Figure 1.2  A simplified illustration of how a reasoning LLM might tackle a multistep reasoning task 
using a chain of thought. Rather than just recalling a fact, the model combines several intermediate 
reasoning steps to arrive at the correct conclusion. The intermediate reasoning steps may or may not be 
shown to the user, depending on the implementation.
````

### PDF page 29 · printed page 4 · b12

````text
In contrast to a symbolic logic engine, an LLM generates reasoning autoregressively, 
which means it predicts one token at a time based on statistical patterns in its training 
data. As a result, the LLM’s “reasoning steps” are not guaranteed to be logically sound, 
even if they look convincing.
````

### PDF page 29 · printed page 4 · b13

````text
This book focuses on explaining and implementing the fundamental techniques 
that improve LLM-based reasoning and make LLMs better at handling complex tasks. 
My hope is that by gaining hands-on experience with these methods, you will be bet­
ter prepared to understand and improve the reasoning methods being developed and 
maybe even explore how they compare to human reasoning.
````

### PDF page 29 · printed page 4 · b14

````text
LLM vs. human reasoning
````

### PDF page 29 · printed page 4 · b15

````text
Reasoning processes in LLMs may superficially resemble human thought, particularly 
in how intermediate steps are articulated. But it is important to recognize a key differ­
ence: humans can engage in deterministic reasoning by deliberately applying rules of 
logic or by reasoning over an internal model of the world. Deterministic, here, means 
that if we start with the same facts and follow the same steps, we will always reach 
the same conclusion. In contrast, current LLM reasoning is probabilistic, meaning 
that it generates one token at a time based on statistical patterns in training data, 
without guarantees of logical consistency.
````

### PDF page 29 · printed page 4 · visual evidence

Page inventory records 0 embedded image placements and 27 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=29|View original page]]

### PDF page 30 · printed page 5 · b01

````text
	
5
Understanding the standard LLM training pipeline
````

### PDF page 30 · printed page 5 · b02

````text
Humans often reason by consciously manipulating concepts, intuitively understand­
ing abstract relationships, or generalizing from a few examples. LLMs, by contrast, 
work by picking up patterns from huge amounts of text rather than relying on built-in 
reasoning rules or any kind of conscious thought.
````

### PDF page 30 · printed page 5 · b03

````text
In short, although the outputs of reasoning-enhanced LLMs can appear human-
like, the underlying mechanisms differ substantially and remain an active area of 
exploration.
````

### PDF page 30 · printed page 5 · b04

````text
1.2	
Understanding the standard LLM training pipeline
````

### PDF page 30 · printed page 5 · b05

````text
Let’s briefly look at how conventional (nonreasoning) LLMs are typically trained so 
that we can understand where their limitations lie. This background will also help 
frame our upcoming discussions on the differences between pattern matching and 
logical reasoning.
````

### PDF page 30 · printed page 5 · b06

````text
Before applying any specific reasoning methodology, conventional LLM training is 
usually structured into two stages: pretraining and post-training, which are illustrated in 
figure 1.3. Some recent papers also distinguish a mid-training stage between the other 
two, such as to continue training a model on code, math, or long-context data, but I’ll 
group that stage under pretraining to keep the terminology simple in this book.
````

### PDF page 30 · printed page 5 · b07

````text
Post-training
````

### PDF page 30 · printed page 5 · b08

````text
Initial LLM
Pretraining
````

### PDF page 30 · printed page 5 · b09

````text
Instruction tuning
````

### PDF page 30 · printed page 5 · b10

````text
Preference tuning
````

### PDF page 30 · printed page 5 · b11

````text
The LLM is initialized with
random weights that are
updated in the pretraining
and post-training stages.
````

### PDF page 30 · printed page 5 · b12

````text
The LLM is trained on large
amounts of text, with the
objective of predicting the
next token.
````

### PDF page 30 · printed page 5 · b13

````text
The pretrained LLM is “refined”
or fine-tuned in the post-training
stage to follow human instructions
and adhere to human preferences.
````

### PDF page 30 · printed page 5 · b14

````text
Figure 1.3  Overview of a typical LLM training pipeline. The process begins with a model initialized with 
random weights, followed by pretraining on large-scale text data to learn language patterns by predicting 
the next token. Post-training then refines the model through instruction fine-tuning and preference fine-
tuning, enabling the LLM to better follow human instructions and align with human preferences.
````

### PDF page 30 · printed page 5 · b15

````text
In the pretraining stage of a typical LLM training pipeline, LLMs are trained on mas­
sive amounts of unlabeled text, often many terabytes of data or trillions of tokens, 
including books, websites, research articles, and many other sources. The pretraining 
objective for the LLM is to learn to predict the next word (that is, the next token) in 
these texts.
````

### PDF page 30 · printed page 5 · visual evidence

Page inventory records 0 embedded image placements and 19 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=30|View original page]]

### PDF page 31 · printed page 6 · b01

````text
6
Chapter 1  Understanding reasoning models
````

### PDF page 31 · printed page 6 · b02

````text
Words and tokens
````

### PDF page 31 · printed page 6 · b03

````text
A token is a small unit of text that a language model processes. A token can be a 
full word, part of a word, or even punctuation, depending on how the text is split by a 
tokenizer.
````

### PDF page 31 · printed page 6 · b04

````text
For example, the sentence “An LLM can be useful.” might be broken into tokens like 
“An”, “ L”, “LM”, “ can”, “ be”, “ useful”, and “.” by a common tokenizer. These tokens 
are then converted into numerical IDs that the model can ingest.
````

### PDF page 31 · printed page 6 · b05

````text
A tokenizer is not part of the LLM itself, but it is nonetheless a critical component of 
the LLM text-processing and generation pipeline. We will see how tokenization works 
in the next chapter.
````

### PDF page 31 · printed page 6 · b06

````text
LLMs become highly capable when they’re pretrained on massive datasets, which typ­
ically involve several terabytes of text (equivalent to trillions of tokens). This training 
requires thousands of GPUs running for many months and can cost millions of dollars. 
Here, “capable” means that LLMs begin to generate text that closely resembles human 
writing. To some extent, pretrained LLMs also begin to exhibit so-called emergent prop­
erties, which means they can perform tasks that they were not explicitly trained to do, 
including translation and code generation.
````

### PDF page 31 · printed page 6 · b07

````text
These pretrained models serve as base models for the post-training stage, which uses 
two key techniques: supervised fine-tuning (often abbreviated as SFT in the literature and 
also known as instruction tuning) and preference tuning to teach LLMs to respond to user 
queries.
````

### PDF page 31 · printed page 6 · b08

````text
As shown in figure 1.4, instruction tuning improves an LLM’s capabilities for 
personal-­assistance tasks such as question answering, summarizing, translating text, 
and more. The preference-tuning stage then refines these capabilities. As the term 
implies, preference tuning helps tailor responses to user preferences. Some readers 
may be familiar with the term reinforcement learning with human feedback (RLHF), 
which is a specific technique for implementing preference tuning.
````

### PDF page 31 · printed page 6 · b09

````text
In short, we can think of pretraining as “raw language prediction” (via next-token 
prediction) that gives the LLM some basic properties and capabilities to produce 
coherent texts. The post-training stage then improves the task understanding of LLMs 
via instruction tuning and refines the LLM to create answers with preferred stylistic 
choices via preference tuning.
````

### PDF page 31 · printed page 6 · b10

````text
It is worth noting that even an instruction-tuned model is not yet a “chatbot.” A 
chat interface adds another layer that guides the model’s responses in an interac­
tive, multi-turn setting. This typically involves a system prompt, conversation his­
tory management, and other orchestration (an example of this is implemented in 
appendix G).
````

### PDF page 31 · printed page 6 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=31|View original page]]

### PDF page 32 · printed page 7 · b01

````text
	
7
Improving LLM reasoning with training and inference techniques
````

### PDF page 32 · printed page 7 · b02

````text
Prompt: Summarize the relationship
between sleep and health.
````

### PDF page 32 · printed page 7 · b03

````text
User
````

### PDF page 32 · printed page 7 · b04

````text
Pretrained LLM
````

### PDF page 32 · printed page 7 · b05

````text
Sleep is an essential function that allows your body
and mind to recharge, leaving you refreshed and alert
when you wake up. Healthy sleep also helps the body
remain healthy and stave off diseases. Without enough
sleep, the brain cannot function properly, affecting
concentration and memory.
````

### PDF page 32 · printed page 7 · b06

````text
Factual and coherent,
but not actually a
summary. Feels like an
excerpt from an article.
````

### PDF page 32 · printed page 7 · b07

````text
Instruction-trained LLM
````

### PDF page 32 · printed page 7 · b08

````text
Sleep plays a critical role in maintaining physical and
mental health. Poor sleep is linked to problems like
weakened immunity, weight gain, and impaired brain
function, while good sleep supports memory, mood,
and overall well-being.
````

### PDF page 32 · printed page 7 · b09

````text
Concise and relevant and
actually summarizes the
relationship
````

### PDF page 32 · printed page 7 · b10

````text
Preference-tuned LLM
````

### PDF page 32 · printed page 7 · b11

````text
 
````

### PDF page 32 · printed page 7 · b12

````text
Uses an engaging tone
and helpful framing
````

### PDF page 32 · printed page 7 · b13

````text
Sure!      Getting enough good-quality sleep is super
important for your health. It helps your brain stay
sharp, keeps your mood balanced, and even supports
your immune system. On the flip side, not sleeping well
can lead to stress, low energy, and trouble focusing.
````

### PDF page 32 · printed page 7 · b14

````text
Figure 1.4  Example responses from a language model at different training stages. The prompt asks for a summary 
of the relationship between sleep and health. The pretrained LLM produces a relevant but unfocused answer 
without directly following the instructions. The instruction-tuned LLM generates a concise, accurate summary 
aligned with the prompt. The preference-tuned LLM further improves the response by using a friendly tone and 
engaging language, making the answer more relatable and user centered.
````

### PDF page 32 · printed page 7 · b15

````text
NOTE  These pretraining and post-training stages are covered in my book Build 
a Large Language Model (From Scratch), published by Manning (http://mng.bz/
orYv). The book you are reading now does not require detailed knowledge of 
those stages. Here, we will load a model that has already undergone the expen­
sive pretraining and post-training stages so that we can focus on the methodol­
ogy specific to reasoning models. 
````

### PDF page 32 · printed page 7 · b16

````text
1.3	
Improving LLM reasoning with training and inference techniques
````

### PDF page 32 · printed page 7 · b17

````text
Reasoning, in the context of LLMs, entered the public eye with the announcement 
of OpenAI’s o1 in ChatGPT on September 12, 2024. In the announcement arti­
cle, OpenAI stated, “We’ve developed a new series of AI models designed to spend 
more time thinking before they respond” (https://openai.com/index/introducing
-openai-o1-preview/). Furthermore, OpenAI wrote, “These enhanced reasoning 
````

### PDF page 32 · printed page 7 · visual evidence

Page inventory records 2 embedded image placements and 23 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=32|View original page]]

### PDF page 33 · printed page 8 · b01

````text
8
Chapter 1  Understanding reasoning models
````

### PDF page 33 · printed page 8 · b02

````text
capabilities may be particularly useful if you’re tackling complex problems in science, 
coding, math, and similar fields.”
````

### PDF page 33 · printed page 8 · b03

````text
A few months later, in January 2025, DeepSeek released the DeepSeek-R1 model 
and technical report, which details training methods for developing reasoning mod­
els (https://arxiv.org/abs/2501.12948). This made big waves because the company not 
only made freely and openly available a model that competes with and exceeds the per­
formance of the proprietary o1 model but they also shared a blueprint for training such 
a model. In this book, we’ll look at how the methodologies used to develop reasoning 
models work by implementing similar methods from scratch.
````

### PDF page 33 · printed page 8 · b04

````text
The different approaches to developing and improving an LLM’s reasoning capa­
bilities can be grouped into three broad categories, as illustrated in figure 1.5. These 
methods are typically applied to LLMs that have undergone the conventional pretrain­
ing and post-training phases, including instruction and preference tuning.
````

### PDF page 33 · printed page 8 · b05

````text
The main stages in developing
conventional LLMs
````

### PDF page 33 · printed page 8 · b06

````text
Post-training
````

### PDF page 33 · printed page 8 · b07

````text
Initial LLM
Pretraining
````

### PDF page 33 · printed page 8 · b08

````text
Instruction tuning
````

### PDF page 33 · printed page 8 · b09

````text
Preference tuning
````

### PDF page 33 · printed page 8 · b10

````text
1
Inference-compute scaling
````

### PDF page 33 · printed page 8 · b11

````text
2
Reinforcement learning
````

### PDF page 33 · printed page 8 · b12

````text
Distillation
3
````

### PDF page 33 · printed page 8 · b13

````text
Three different methods
for enhancing reasoning
in LLMs
````

### PDF page 33 · printed page 8 · b14

````text
Figure 1.5  Three approaches are commonly used to improve reasoning capabilities in LLMs: inference-compute 
scaling, reinforcement learning, and distillation. These methods are typically applied after the conventional training 
stages (initial model training, pretraining, and post-training with instruction and preference tuning), but reasoning 
techniques can also be applied to the pretrained base model.
````

### PDF page 33 · printed page 8 · b15

````text
We will examine these common approaches in more detail throughout the book:
````

### PDF page 33 · printed page 8 · b16

````text
¡ Inference-time compute scaling (also often called inference-compute scaling, test-time 
````

### PDF page 33 · printed page 8 · b17

````text
scaling, and other variations) includes methods that improve the model’s rea­
soning capabilities at inference time (when a user prompts the model) without 
````

### PDF page 33 · printed page 8 · visual evidence

Page inventory records 0 embedded image placements and 26 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=33|View original page]]

### PDF page 34 · printed page 9 · b01

````text
	
9
Improving LLM reasoning with training and inference techniques
````

### PDF page 34 · printed page 9 · b02

````text
training or modifying the underlying model weights. The core idea is to trade 
increased computational resources for improved performance, making even 
fixed models more capable through techniques such as chain-of-thought rea­
soning and various sampling procedures. This will be the focus of chapters 4 
and 5.
````

### PDF page 34 · printed page 9 · b03

````text
¡ Reinforcement learning (RL) refers to training methods that improve a model’s rea­
````

### PDF page 34 · printed page 9 · b04

````text
soning capabilities by encouraging it to take actions that lead to high-reward sig­
nals. These rewards can be broad, such as task success or heuristic scores, or they 
can be narrowly defined and verifiable, such as correct answers in math problems 
or coding tasks.
Unlike inference-time compute scaling, which can improve reasoning perfor­
mance without modifying the model, RL updates the model’s weights during 
training. This enables the model to learn and refine reasoning strategies through 
trial and error based on the feedback it receives from the environment. We will 
explore RL in more detail in chapters 6 and 7.
````

### PDF page 34 · printed page 9 · b05

````text
¡ Distillation involves transferring complex reasoning patterns learned by larger, 
````

### PDF page 34 · printed page 9 · b06

````text
more capable models into smaller or more efficient models. In the context 
of LLMs, this typically means performing supervised fine-tuning (SFT) using 
high-quality labeled instruction datasets generated by a larger, more capa­
ble model. This technique is commonly referred to as knowledge distillation 
or simply distillation in LLM literature. It’s important to note that this differs 
slightly from traditional knowledge distillation in deep learning, where a 
smaller (“student”) model typically learns from both the outputs and the log­
its produced by a larger (“teacher”) model. This topic is discussed further in 
chapter 8.
````

### PDF page 34 · printed page 9 · b07

````text
Reinforcement learning for reasoning and preference tuning
````

### PDF page 34 · printed page 9 · b08

````text
In the context of developing reasoning models, it is important to distinguish the rein­
forcement learning (RL) approach from reinforcement learning with human feedback 
(RLHF), which is used during preference tuning when developing a conventional LLM. 
Both settings use the same underlying process (RL), but they differ primarily in how 
the reward is obtained and validated (human judgments for RLHF versus automated 
verifiers or environments for reasoning RL).
````

### PDF page 34 · printed page 9 · b09

````text
RLHF incorporates explicit human evaluations or the rankings of model outputs as 
reward signals, directly guiding the model toward human-preferred behaviors. In con­
trast, RL in the context of reasoning models typically relies on automated or envi­
ronment-based reward signals, which can be more objective but less aligned with 
human preferences. For instance, RL in a reasoning-model development pipeline 
might train a model to excel at mathematical proofs by providing explicit rewards 
for correctness. By contrast, RLHF would involve human evaluators ranking various 
responses to encourage outputs that align closely with human standards and subjec­
tive preferences.
````

### PDF page 34 · printed page 9 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=34|View original page]]

### PDF page 35 · printed page 10 · b01

````text
10
Chapter 1  Understanding reasoning models
````

### PDF page 35 · printed page 10 · b02

````text
1.4	
Pattern matching vs. logical reasoning
````

### PDF page 35 · printed page 10 · b03

````text
During pretraining, LLMs are exposed to vast quantities of text and learn to predict 
the next token by identifying and reproducing statistical associations in that data. This 
process enables them to generate fluent and coherent text, but it is fundamentally 
based on learned statistical regularities rather than explicit rules or guaranteed logical 
inference.
````

### PDF page 35 · printed page 10 · b04

````text
LLMs respond to prompts by generating text continuations that are statistically 
consistent with the patterns seen during training. This includes many premise-to-­
conclusion patterns that can look like logical inference. The key difference is that the 
model does not explicitly represent premises and apply formal rules but instead pre­
dicts likely continuations from similar examples in its training data.
````

### PDF page 35 · printed page 10 · b05

````text
Consider the following example:
````

### PDF page 35 · printed page 10 · b06

````text
	 The capital of Germany is…
````

### PDF page 35 · printed page 10 · b07

````text
	 Berlin.
````

### PDF page 35 · printed page 10 · b08

````text
An LLM producing the answer “Berlin” is not logically deducing the answer. Instead, 
it is recalling a strong statistical association learned from training data. This behavior 
reflects what we refer to as pattern matching, which means that the model completes text 
based on learned correlations and not by applying structured reasoning steps.
````

### PDF page 35 · printed page 10 · b09

````text
But what about tasks that go beyond pattern recognition, tasks where a correct 
answer depends on drawing conclusions from given facts? This brings us to a different 
kind of capability: logical reasoning.
````

### PDF page 35 · printed page 10 · b10

````text
Logical reasoning involves systematically coming up with conclusions using rules. 
Unlike pattern matching, it depends on intermediate reasoning steps and the ability to 
recognize contradictions or draw implications based on formal relationships.
````

### PDF page 35 · printed page 10 · b11

````text
Consider the following prompt as an example:
````

### PDF page 35 · printed page 10 · b12

````text
	 All birds can fly. A penguin is a bird. Can a penguin fly?
````

### PDF page 35 · printed page 10 · b13

````text
There are two ways to evaluate this.
````

### PDF page 35 · printed page 10 · b14

````text
First, in a closed-world (prompt-only) setting, given the two premises (claims or 
assumptions) in the prompt, the valid answer is “Yes, a penguin can fly.”
````

### PDF page 35 · printed page 10 · b15

````text
Second, in an open-world (with background knowledge) setting, if we allow knowledge 
not included in the prompt (such as that penguins cannot fly), this external fact con­
flicts with the conclusion derived from the premises, as shown in figure 1.6. A reasoning 
system should notice the inconsistency and either ask for clarification or weaken the 
first statement (for example, “Most birds can fly, with exceptions such as penguins.”). 
````

### PDF page 35 · printed page 10 · b16

````text
In contrast, a statistical (pattern-matching) LLM does not explicitly track contradic­
tions but instead predicts based on learned text distributions. For instance, if informa­
tion such as “All birds can fly” is strongly reinforced in the training data, the model may 
confidently answer, “Yes, penguins can fly.”
````

### PDF page 35 · printed page 10 · visual evidence

Page inventory records 3 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=35|View original page]]

### PDF page 36 · printed page 11 · b01

````text
	
11
Simulating reasoning without explicit rules
````

### PDF page 36 · printed page 11 · b02

````text
Prompt: “All birds can fly. A penguin is a bird. Can a penguin fly?”
````

### PDF page 36 · printed page 11 · b03

````text
1
2
````

### PDF page 36 · printed page 11 · b04

````text
Premise 1: All birds can fly
Premise 2: A penguin is a bird
````

### PDF page 36 · printed page 11 · b05

````text
This is an established
fact outside the premises.
````

### PDF page 36 · printed page 11 · b06

````text
3
4
````

### PDF page 36 · printed page 11 · b07

````text
Inference: A penguin can fly
Fact: A penguin cannot fly
````

### PDF page 36 · printed page 11 · b08

````text
5
````

### PDF page 36 · printed page 11 · b09

````text
A conclusion reached
from the premises
The known fact contradicts
the conclusion inferred
from the premises.
````

### PDF page 36 · printed page 11 · b10

````text
Result: Contradiction
````

### PDF page 36 · printed page 11 · b11

````text
Figure 1.6  Contradictory premises lead to a logical inconsistency. From “All birds can fly” and “A 
penguin is a bird,” we infer “A penguin can fly.” This conclusion conflicts with the established fact “A 
penguin cannot fly,” which results in a contradiction.
````

### PDF page 36 · printed page 11 · b12

````text
In the next section, we’ll look at an example of how an LLM handles this “All birds can 
fly...” prompt.
````

### PDF page 36 · printed page 11 · b13

````text
Logical reasoning and rule-based systems
````

### PDF page 36 · printed page 11 · b14

````text
Why are explicit rule-based systems not more popular? Rule-based systems were 
widely used in the ’80s and ’90s for medical diagnosis, legal decisions, and engi­
neering. They are still used in critical domains (medicine, law, aerospace), which often 
require explicit inference and transparent decision processes. They are hard to imple­
ment because they largely rely on human-crafted heuristics. (Heuristics are simple 
decision rules that give a good-enough answer quickly without guaranteeing an opti­
mal one.) In contrast, deep neural networks, including LLMs, do not implement hand­
written rules; they learn decision patterns from data and can be highly flexible when 
trained at scale.
````

### PDF page 36 · printed page 11 · b15

````text
1.5	
Simulating reasoning without explicit rules
````

### PDF page 36 · printed page 11 · b16

````text
We saw how contradictory premises can lead to logical inconsistencies. A conventional 
LLM does not explicitly track contradictions but generates responses based on learned 
text distributions.
````

### PDF page 36 · printed page 11 · b17

````text
Figure 1.7 shows how a non-reasoning-enhanced LLM like GPT-4o in OpenAI’s 
ChatGPT responds to the “All birds can fly...” prompt discussed in the previous section. 
As you can see, GPT-4o appears to answer correctly even though it is not considered a 
````

### PDF page 36 · printed page 11 · visual evidence

Page inventory records 0 embedded image placements and 32 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=36|View original page]]

### PDF page 37 · printed page 12 · b01

````text
12
Chapter 1  Understanding reasoning models
````

### PDF page 37 · printed page 12 · b02

````text
reasoning model (unlike OpenAI’s other offerings, such as o1, o3, o4-mini, and the 
more recent GPT-5, which have been explicitly developed with reasoning methodology).
````

### PDF page 37 · printed page 12 · b03

````text
Figure 1.7  An illustrative example of how a language model (GPT-4o in ChatGPT) appears to “reason” 
about a contradictory premise
````

### PDF page 37 · printed page 12 · b04

````text
So how did the 4o model generate its answer? Does this mean GPT-4o explicitly rea­
sons logically? No, not necessarily. At a minimum, GPT-4o is highly effective at simulat­
ing logical reasoning in familiar contexts.
````

### PDF page 37 · printed page 12 · b05

````text
GPT-4o does not implement explicit contradiction checking; it instead generates 
answers based on probability-weighted patterns. This approach works well enough if 
the training data includes many instances that correct the contradiction (for example, 
text like “penguins cannot fly”) so that the model learns a statistical association between 
“penguins” and “not flying.” In other words, the model recognizes the contradiction 
implicitly because it has frequently encountered this exact reasoning scenario during 
training. This effect relies heavily on statistical associations built from extensive expo­
sure to reasoning-like patterns in training data. So, even when a conventional LLM 
seems to perform logical deduction, as shown in figure 1.7, it’s not executing explicit, 
rule-based logic but instead leveraging patterns from its vast training data.
````

### PDF page 37 · printed page 12 · b06

````text
Still, GPT-4o’s success here is a good illustration of how powerful implicit pattern 
matching can become when trained at a massive scale. These pattern-based reasoning 
models usually struggle in a couple of scenarios:
````

### PDF page 37 · printed page 12 · visual evidence

Page inventory records 1 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=37|View original page]]

### PDF page 38 · printed page 13 · b01

````text
	
13
Why build reasoning models from scratch?
````

### PDF page 38 · printed page 13 · b02

````text
¡ When the logical scenario is novel (not previously encountered in training data)
````

### PDF page 38 · printed page 13 · b03

````text
¡ When reasoning complexity is high, involving intricate, multistep logical 
````

### PDF page 38 · printed page 13 · b04

````text
relationships
````

### PDF page 38 · printed page 13 · b05

````text
Logical reasoning vs. reasoning models currently available today
````

### PDF page 38 · printed page 13 · b06

````text
Although GPT-4o is not officially labeled as a reasoning model, OpenAI offers several 
dedicated reasoning models, including o1, o3, o4-mini, and GPT-5. Moreover, other 
companies have been developing LLMs with explicit reasoning capabilities. As of this 
writing, popular examples include Anthropic’s Claude 4, xAI’s Grok 4, Google’s Gemini 
2.5, DeepSeek’s R1, Alibaba’s Qwen3, and many more. The techniques employed by 
these models are the focus of this book. As we’ll see, this happens without imple­
menting a rule-based reasoning pipeline. Instead, the LLM will learn or improve its 
reasoning capabilities through modified inference and training methodologies.
````

### PDF page 38 · printed page 13 · b07

````text
We might say that LLMs simulate logical reasoning through learned patterns. We can 
improve this further with specific reasoning methods, including inference-compute 
scaling and post-training strategies such as reinforcement learning, but the LLMs are 
not explicitly executing any rule-based logic internally.
````

### PDF page 38 · printed page 13 · b08

````text
Moreover, LLMs exist on a spectrum. Even before the advent of dedicated reasoning 
models such as OpenAI’s o1 and DeepSeek-R1, LLMs were capable of simulating rea­
soning behavior. These models exhibited behaviors aligning with the chapter’s earlier 
definition of reasoning in section 1.1, namely, generating intermediate steps before 
producing a final answer. What we now explicitly label a “reasoning model” is essentially 
a more refined version of this capability. These improved reasoning capabilities are 
achieved by using specific inference-compute scaling techniques (discussed in chapters 
4 and 5) and targeted post-training methods, such as reinforcement learning (chapters 
6 and 7), designed to improve and reinforce reasoning-like behavior.
````

### PDF page 38 · printed page 13 · b09

````text
1.6	
Why build reasoning models from scratch?
````

### PDF page 38 · printed page 13 · b10

````text
Following the release of DeepSeek-R1 in January 2025, improving the reasoning abil­
ities of LLMs has become one of the hottest topics in AI, and for good reason. Stron­
ger reasoning skills allow LLMs to tackle more complex problems, making them more 
capable across various tasks that users care about.
````

### PDF page 38 · printed page 13 · b11

````text
This shift is also reflected in a February 12, 2025, statement from OpenAI’s CEO:
````

### PDF page 38 · printed page 13 · b12

````text
We will next ship GPT-4.5, the model we called Orion internally, as our last non-
chain-of-thought model. After that, a top goal for us is to unify o-series models and 
GPT-series models by creating systems that can use all our tools, know when to think 
for a long time or not, and generally be useful for a very wide range of tasks.
````

### PDF page 38 · printed page 13 · b13

````text
The preceding quote underlines the major shift among leading LLM providers toward 
reasoning models. Here, “chain-of-thought” refers to a prompting technique that 
````

### PDF page 38 · printed page 13 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=38|View original page]]

### PDF page 39 · printed page 14 · b01

````text
14
Chapter 1  Understanding reasoning models
````

### PDF page 39 · printed page 14 · b02

````text
guides language models to reason step by step to improve their reasoning capabilities; 
we’ll cover it in more detail in chapters 4 and 5.
````

### PDF page 39 · printed page 14 · b03

````text
Also noteworthy is the mention of knowing “when to think for a long time or not.” 
This hints at an important design consideration: reasoning is not always necessary or 
desirable. For instance, reasoning models are designed for complex tasks such as solv­
ing puzzles, advanced math problems, and challenging coding tasks. They are also 
often useful in agent systems, especially for task decomposition, planning, and choos­
ing which tools to use. They are not necessary for simpler tasks like summarization, 
translation, or knowledge-based question answering. In fact, using reasoning models 
for everything can be inefficient and expensive. For instance, they are typically more 
expensive to use, more verbose, and sometimes more prone to errors due to “overthink­
ing.” Here, the simple rule applies: use the right tool (or type of LLM) for the task.
````

### PDF page 39 · printed page 14 · b04

````text
Reasoning models are often more expensive than non-reasoning models for two 
reasons. First, they tend to produce longer outputs because they include intermediate 
steps that explain how an answer is derived. As figure 1.8 illustrates, LLMs generate text 
one token at a time, and each token requires a full forward pass. If a reasoning model’s 
answer is twice as long, generation involves roughly twice as many forward passes, which 
increases compute costs.
````

### PDF page 39 · printed page 14 · b05

````text
LLMs generate one token at a time; here
the added token is “is”.
````

### PDF page 39 · printed page 14 · b06

````text
4
````

### PDF page 39 · printed page 14 · b07

````text
2
3
4
````

### PDF page 39 · printed page 14 · b08

````text
The capital of
Germany is Berlin.
````

### PDF page 39 · printed page 14 · b09

````text
The capital of
Germany is Berlin
````

### PDF page 39 · printed page 14 · b10

````text
The capital of
Germany is
````

### PDF page 39 · printed page 14 · b11

````text
Output
from LLM
Output
from LLM
````

### PDF page 39 · printed page 14 · b12

````text
Output
from LLM
````

### PDF page 39 · printed page 14 · b13

````text
LLM
LLM
````

### PDF page 39 · printed page 14 · b14

````text
LLM
````

### PDF page 39 · printed page 14 · b15

````text
Input to
````

### PDF page 39 · printed page 14 · b16

````text
Input to
````

### PDF page 39 · printed page 14 · b17

````text
Input to
````

### PDF page 39 · printed page 14 · b18

````text
LLM
````

### PDF page 39 · printed page 14 · b19

````text
LLM
````

### PDF page 39 · printed page 14 · b20

````text
LLM
1
````

### PDF page 39 · printed page 14 · b21

````text
The capital of
Germany
````

### PDF page 39 · printed page 14 · b22

````text
The input prompt
provided to the LLM
````

### PDF page 39 · printed page 14 · b23

````text
The generated output is then passed to the
LLM as input to generate the next token.
````

### PDF page 39 · printed page 14 · b24

````text
Figure 1.8  Token-by-token generation in an LLM. At each step, the LLM takes the full sequence 
generated so far and predicts the next token, which may represent a word, subword, or punctuation 
mark, depending on the tokenizer. The newly generated token is appended to the sequence and used as 
input for the next step. This iterative decoding process is used in both standard language models and 
reasoning-focused models.
````

### PDF page 39 · printed page 14 · visual evidence

Page inventory records 0 embedded image placements and 26 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=39|View original page]]

### PDF page 40 · printed page 15 · b01

````text
	
15
A road map to building reasoning models from scratch
````

### PDF page 40 · printed page 15 · b02

````text
Second, many reasoning workflows require running the model several times for a 
single task, such as to sample multiple candidate solutions, call tools, or run a veri­
fier. These additional calls multiply the total number of tokens processed and further 
increase cost beyond the single-call behavior shown in figure 1.8.
````

### PDF page 40 · printed page 15 · b03

````text
That’s exactly why it helps to implement these models and methods from scratch. It’s 
one of the best ways to understand how they work. And if we understand how LLMs and 
reasoning models work, we can better understand these tradeoffs.
````

### PDF page 40 · printed page 15 · b04

````text
1.7	
A road map to building reasoning models from scratch
````

### PDF page 40 · printed page 15 · b05

````text
Now that we’ve discussed reasoning in LLMs from a bird’s-eye view, the subsequent 
chapters will guide you through coding and applying reasoning methods from 
scratch. At a high level, the road map is simple. We’ll start with a conventional LLM, 
learn how to evaluate its reasoning behavior, and then explore two broad ways to 
improve it: inference techniques and training techniques. Figure 1.9 illustrates the 
main steps.
````

### PDF page 40 · printed page 15 · b06

````text
Stage 3: Implement
reasoning-enhancing
techniques that do not
require training the LLM.
````

### PDF page 40 · printed page 15 · b07

````text
Stage 4: Implement
techniques that improve
reasoning via training.
````

### PDF page 40 · printed page 15 · b08

````text
Stage 1: Load a
pretrained LLM
as a base model.
````

### PDF page 40 · printed page 15 · b09

````text
Stage 2: Implement
techniques to evaluate the
performance of the LLMs
with and without reasoning
techniques.
````

### PDF page 40 · printed page 15 · b10

````text
4
````

### PDF page 40 · printed page 15 · b11

````text
2
````

### PDF page 40 · printed page 15 · b12

````text
Evaluation
````

### PDF page 40 · printed page 15 · b13

````text
Training
techniques
````

### PDF page 40 · printed page 15 · b14

````text
1
````

### PDF page 40 · printed page 15 · b15

````text
3
````

### PDF page 40 · printed page 15 · b16

````text
Conventional
````

### PDF page 40 · printed page 15 · b17

````text
LLM
````

### PDF page 40 · printed page 15 · b18

````text
Inference
techniques
````

### PDF page 40 · printed page 15 · b19

````text
Reasoning
````

### PDF page 40 · printed page 15 · b20

````text
model
LLM with better
reasoning abilities
Apply evaluation methods to
LLMs in later stages as well.
````

### PDF page 40 · printed page 15 · b21

````text
Figure 1.9  A high-level road map of what we’ll build in this book. We’ll start with a conventional LLM, 
add evaluation methods so we can measure its progress, and then explore two broad families of reasoning 
improvements: inference techniques and training techniques.
````

### PDF page 40 · printed page 15 · b22

````text
Stage 1 is an explicit step in figure 1.9 because, in practice, reasoning methods are 
usually applied to an existing base LLM rather than one trained from scratch. We’ll 
begin with a conventional LLM that has already been pretrained, and we’ll treat it as 
the baseline we want to improve.
````

### PDF page 40 · printed page 15 · b23

````text
Stage 2 implements the evaluation tools needed to tell whether a method actually 
helps. That’s why stages 3 and 4 loop back to evaluation: after improving reasoning 
````

### PDF page 40 · printed page 15 · visual evidence

Page inventory records 0 embedded image placements and 42 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=40|View original page]]

### PDF page 41 · printed page 16 · b01

````text
16
Chapter 1  Understanding reasoning models
````

### PDF page 41 · printed page 16 · b02

````text
behavior through inference-time methods or additional training, we return to stage 2 
to measure whether the change helped.
````

### PDF page 41 · printed page 16 · b03

````text
Stage 3 improves reasoning behavior at inference time without changing the model 
weights, while stage 4 improves the model itself through additional training, turning 
the pretrained LLM into a dedicated reasoning model.
````

### PDF page 41 · printed page 16 · b04

````text
Figure 1.10 provides more detail and summarizes the different substeps covered in 
each chapter.
````

### PDF page 41 · printed page 16 · b05

````text
Stage 1: We load the
pretrained LLM and
implement the text
generation functions
(chapter 2).
````

### PDF page 41 · printed page 16 · b06

````text
Stage 2: We implement
evaluation methods that we
will use for evaluating the
models throughout this book
(chapter 3).
````

### PDF page 41 · printed page 16 · b07

````text
Stage 3: We implement and
apply reasoning-enhancing
techniques that do not
require training the LLM
(chapters 4 and 5).
````

### PDF page 41 · printed page 16 · b08

````text
Stage 4: We cover two
main categories of training
techniques to improve the
reasoning capabilities of
LLMs (chapters 6 to 8).
````

### PDF page 41 · printed page 16 · b09

````text
4
````

### PDF page 41 · printed page 16 · b10

````text
2
````

### PDF page 41 · printed page 16 · b11

````text
Evaluation
````

### PDF page 41 · printed page 16 · b12

````text
Training
techniques
````

### PDF page 41 · printed page 16 · b13

````text
1
````

### PDF page 41 · printed page 16 · b14

````text
3
````

### PDF page 41 · printed page 16 · b15

````text
Conventional
````

### PDF page 41 · printed page 16 · b16

````text
LLM
````

### PDF page 41 · printed page 16 · b17

````text
Inference
techniques
````

### PDF page 41 · printed page 16 · b18

````text
Reinforcement
````

### PDF page 41 · printed page 16 · b19

````text
Benchmark-based
````

### PDF page 41 · printed page 16 · b20

````text
learning
````

### PDF page 41 · printed page 16 · b21

````text
evaluation
````

### PDF page 41 · printed page 16 · b22

````text
Loading pretrained
````

### PDF page 41 · printed page 16 · b23

````text
weights
````

### PDF page 41 · printed page 16 · b24

````text
Advanced text
generation and voting
````

### PDF page 41 · printed page 16 · b25

````text
Judgment-based
````

### PDF page 41 · printed page 16 · b26

````text
Distillation
````

### PDF page 41 · printed page 16 · b27

````text
evaluation
````

### PDF page 41 · printed page 16 · b28

````text
Text generation
````

### PDF page 41 · printed page 16 · b29

````text
Self-refinement
````

### PDF page 41 · printed page 16 · b30

````text
Figure 1.10  A detailed road map of the chapter-level substeps. After loading the base model, we’ll cover 
benchmark-based and judgment-based evaluation, then inference-time methods such as advanced text generation, 
voting, and self-refinement, and finally training-time methods based on reinforcement learning and distillation.
````

### PDF page 41 · printed page 16 · b31

````text
I’m looking forward to the journey ahead and hope you are as well.
````

### PDF page 41 · printed page 16 · b32

````text
Summary
````

### PDF page 41 · printed page 16 · b33

````text
¡ Conventional LLM training occurs in several stages:
````

### PDF page 41 · printed page 16 · b34

````text
–	 Pretraining, in which the model learns language patterns from vast amounts 
````

### PDF page 41 · printed page 16 · b35

````text
of text
````

### PDF page 41 · printed page 16 · b36

````text
–	 Instruction fine-tuning, which improves the model’s responses to user 
````

### PDF page 41 · printed page 16 · b37

````text
prompts
````

### PDF page 41 · printed page 16 · b38

````text
–	 Preference tuning, which aligns model outputs with human preferences
````

### PDF page 41 · printed page 16 · b39

````text
¡ Reasoning methods are applied on top of a conventional LLM.
````

### PDF page 41 · printed page 16 · b40

````text
¡ Reasoning in LLMs refers to improving a model so that it explicitly generates 
````

### PDF page 41 · printed page 16 · b41

````text
intermediate steps (chain of thought) before producing a final answer, which 
often increases accuracy on multistep tasks.
````

### PDF page 41 · printed page 16 · visual evidence

Page inventory records 0 embedded image placements and 42 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=41|View original page]]

### PDF page 42 · printed page 17 · b01

````text
	
17
Summary
````

### PDF page 42 · printed page 17 · b02

````text
¡ Reasoning in LLMs is different from rule-based reasoning, and it likely also works 
````

### PDF page 42 · printed page 17 · b03

````text
differently from human reasoning. Currently, the consensus is that reasoning in 
LLMs relies on statistical pattern matching.
````

### PDF page 42 · printed page 17 · b04

````text
¡ Pattern matching in LLMs relies purely on statistical associations learned from 
````

### PDF page 42 · printed page 17 · b05

````text
data, enabling fluent text generation but lacking explicit logical inference.
````

### PDF page 42 · printed page 17 · b06

````text
¡ Improving reasoning in LLMs can be achieved in a few ways:
````

### PDF page 42 · printed page 17 · b07

````text
–	 Inference-time compute scaling improves reasoning without retraining (e.g., 
````

### PDF page 42 · printed page 17 · b08

````text
chain-of-thought prompting).
–	 Reinforcement learning involves training models explicitly with reward 
````

### PDF page 42 · printed page 17 · b09

````text
signals.
–	 Supervised fine-tuning and distillation, using examples from stronger reason­
````

### PDF page 42 · printed page 17 · b10

````text
ing models.
````

### PDF page 42 · printed page 17 · b11

````text
¡ Building reasoning models from scratch provides practical insights into LLM 
````

### PDF page 42 · printed page 17 · b12

````text
capabilities, limitations, and computational tradeoffs.
````
