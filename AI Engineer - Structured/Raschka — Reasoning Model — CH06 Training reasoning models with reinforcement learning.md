# Training reasoning models with reinforcement learning

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=204|Original PDF pages 204–249]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Training reasoning models with reinforcement learning

### PDF page 204 · printed page 179 · b01

````text
Training reasoning 
````

### PDF page 204 · printed page 179 · b02

````text
models with 
reinforcement learning
````

### PDF page 204 · printed page 179 · b03

````text
6
````

### PDF page 204 · printed page 179 · b04

````text
This chapter covers
````

### PDF page 204 · printed page 179 · b05

````text
¡ The difference between reinforcement learning 
````

### PDF page 204 · printed page 179 · b06

````text
with human feedback and reinforcement learning 
with verifiable rewards
````

### PDF page 204 · printed page 179 · b07

````text
¡ Training reasoning LLMs as a reinforcement 
````

### PDF page 204 · printed page 179 · b08

````text
learning problem with task-correctness rewards
````

### PDF page 204 · printed page 179 · b09

````text
¡ Sampling multiple responses per prompt to 
````

### PDF page 204 · printed page 179 · b10

````text
compute group-relative learning signals
````

### PDF page 204 · printed page 179 · b11

````text
¡ Updating the LLM weights using group-based 
````

### PDF page 204 · printed page 179 · b12

````text
policy optimization for improved reasoning
````

### PDF page 204 · printed page 179 · b13

````text
Reasoning performance and answer accuracy can be improved both by increasing 
the inference compute budget and by using specific model-training methods. This 
chapter, as shown in figure 6.1, focuses on reinforcement learning (RL), the most 
commonly used training method for reasoning models.
````

### PDF page 204 · printed page 179 · b14

````text
We’ll first go through a general introduction to RL in the context of LLMs. Then 
we’ll discuss the two most common RL approaches used for LLMs.
````

### PDF page 204 · printed page 179 · b15

````text
179
````

### PDF page 204 · printed page 179 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=204|View original page]]

### PDF page 205 · printed page 180 · b01

````text
180
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 205 · printed page 180 · b02

````text
Stage 2: Measuring
````

### PDF page 205 · printed page 180 · b03

````text
Stage 4: Reasoning
````

### PDF page 205 · printed page 180 · b04

````text
performance
````

### PDF page 205 · printed page 180 · b05

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 205 · printed page 180 · b06

````text
with training
(chapters 6 to 8)
````

### PDF page 205 · printed page 180 · b07

````text
Stage 1: LLM basics
````

### PDF page 205 · printed page 180 · b08

````text
4
````

### PDF page 205 · printed page 180 · b09

````text
2
````

### PDF page 205 · printed page 180 · b10

````text
without training
(chapters 4 and 5)
````

### PDF page 205 · printed page 180 · b11

````text
(chapter 2)
````

### PDF page 205 · printed page 180 · b12

````text
Evaluation
````

### PDF page 205 · printed page 180 · b13

````text
Training
techniques
````

### PDF page 205 · printed page 180 · b14

````text
3
````

### PDF page 205 · printed page 180 · b15

````text
1
````

### PDF page 205 · printed page 180 · b16

````text
Conventional
````

### PDF page 205 · printed page 180 · b17

````text
LLM
````

### PDF page 205 · printed page 180 · b18

````text
Inference
techniques
````

### PDF page 205 · printed page 180 · b19

````text
Reinforcement
````

### PDF page 205 · printed page 180 · b20

````text
Benchmark-based
````

### PDF page 205 · printed page 180 · b21

````text
learning
````

### PDF page 205 · printed page 180 · b22

````text
evaluation
````

### PDF page 205 · printed page 180 · b23

````text
Loading pretrained
````

### PDF page 205 · printed page 180 · b24

````text
weights
````

### PDF page 205 · printed page 180 · b25

````text
Advanced text
generation and voting
````

### PDF page 205 · printed page 180 · b26

````text
Judgment-based
````

### PDF page 205 · printed page 180 · b27

````text
Distillation
````

### PDF page 205 · printed page 180 · b28

````text
evaluation
````

### PDF page 205 · printed page 180 · b29

````text
Text generation
````

### PDF page 205 · printed page 180 · b30

````text
Self-refinement
````

### PDF page 205 · printed page 180 · b31

````text
This chapter focuses on reinforcement learning, a
technique that can be used to improve reasoning
behavior via training (changing the model weights).
````

### PDF page 205 · printed page 180 · b32

````text
Figure 6.1  A model of the topics covered in this book. This chapter focuses on techniques that improve reasoning 
with additional training (stage 4). Specifically, this chapter covers reinforcement learning (RL).
````

### PDF page 205 · printed page 180 · b33

````text
6.1	
Introduction to RL for LLMs
````

### PDF page 205 · printed page 180 · b34

````text
Inference-time scaling and training-time scaling are two distinct approaches for 
improving the reasoning performance of LLMs, as illustrated in figure 6.2. Infer­
ence-time scaling increases accuracy by spending more computation per generated 
answer, whereas training-time scaling improves accuracy by investing additional com­
putation during training. This chapter focuses on training-time scaling.
````

### PDF page 205 · printed page 180 · b35

````text
While figure 6.2 presents inference-time scaling and training-time scaling as sep­
arate concepts, in practice they can be combined. For example, after improving a 
model’s reasoning capabilities through RL, which is the core focus of this chapter, 
inference-time-scaling techniques such as those introduced in chapters 4 and 5 can be 
applied to further boost performance.
````

### PDF page 205 · printed page 180 · b36

````text
RL focuses on how models learn from sequences of actions and their outcomes, 
with classic examples being agents trained to play chess, Go, or video games. While 
RL for LLMs builds on this research, it differs in important ways and often resem­
bles familiar LLM-training techniques. Since this book focuses on language mod­
els, we will not cover RL in general but instead focus on how RL is applied in LLM 
training.
````

### PDF page 205 · printed page 180 · b37

````text
So what does RL mean for LLMs in practice? At a high level, RL is typically applied 
as a post-training stage on top of a pretrained language model, sometimes after instruc­
tion fine-tuning. This setup is illustrated in figure 6.3.
````

### PDF page 205 · printed page 180 · b38

````text
There are two common RL stages for LLMs: reasoning training and preference tuning. 
As shown in figure 6.3, RL is usually applied after instruction fine-tuning, and preference 
tuning often follows reasoning training. 
````

### PDF page 205 · printed page 180 · visual evidence

Page inventory records 0 embedded image placements and 37 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=205|View original page]]

### PDF page 206 · printed page 181 · b01

````text
	
181
Introduction to RL for LLMs
````

### PDF page 206 · printed page 181 · b02

````text
Inference-time scaling (previous chapter)
````

### PDF page 206 · printed page 181 · b03

````text
Training (this chapter)
````

### PDF page 206 · printed page 181 · b04

````text
Spending more
resources during
inference can result
in better accuracy.
````

### PDF page 206 · printed page 181 · b05

````text
Spending more resources
for training can result in
better accuracy.
````

### PDF page 206 · printed page 181 · b06

````text
Less expensive
More expensive
````

### PDF page 206 · printed page 181 · b07

````text
Figure 6.2  Conceptual comparison of inference-time scaling and training-time scaling. Increasing 
compute at inference improves accuracy by spending more resources per-answer generation, while 
increasing compute during training improves accuracy by investing more resources up front.
````

### PDF page 206 · printed page 181 · b08

````text
Train the LLM to follow basic instructions
(e.g., “Summarize this text:…”).
````

### PDF page 206 · printed page 181 · b09

````text
Pretrained LLM
Instruction fine-tuning
Reinforcement learning
````

### PDF page 206 · printed page 181 · b10

````text
(RL)
````

### PDF page 206 · printed page 181 · b11

````text
Reasoning training
````

### PDF page 206 · printed page 181 · b12

````text
Preference tuning
````

### PDF page 206 · printed page 181 · b13

````text
with RL with verifiable
````

### PDF page 206 · printed page 181 · b14

````text
with RL with human
````

### PDF page 206 · printed page 181 · b15

````text
rewards (RLVR)
````

### PDF page 206 · printed page 181 · b16

````text
feedback (RLHF)
````

### PDF page 206 · printed page 181 · b17

````text
Train the LLM on human preferences
to prefer one answer type over 
another (e.g., prefer a clear 
answer over a rambling one).
````

### PDF page 206 · printed page 181 · b18

````text
Train the LLM on answer
correctness for complex
tasks (e.g., solve complex
math or code problems).
````

### PDF page 206 · printed page 181 · b19

````text
Figure 6.3  Common training stages for LLMs. The ordering of the reasoning training and preference- 
tuning stages can vary, and some pipelines interleave reasoning and preference tuning rather than 
strictly sequencing them.
````

### PDF page 206 · printed page 181 · visual evidence

Page inventory records 0 embedded image placements and 212 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=206|View original page]]

### PDF page 207 · printed page 182 · b01

````text
182
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 207 · printed page 182 · b02

````text
As the DeepSeek team demonstrated in its DeepSeek-R1 work, though, reasoning-­
focused RL can also be applied directly to the pretrained base model, skipping both 
instruction fine-tuning and preference tuning. The resulting model is generally weaker 
in reasoning accuracy than one that goes through the full training pipeline, but it still 
exhibits clear, robust reasoning behavior. More importantly, applying reasoning train­
ing directly to the base model avoids mixing the effects of multiple training stages, 
making it easier to attribute any observed improvements specifically to the reasoning 
training itself.
````

### PDF page 207 · printed page 182 · b03

````text
Before getting further into the details of how RL is implemented for LLMs, let’s 
briefly compare RL with pretraining at a conceptual level. During pretraining, an LLM 
is trained to predict the next token in large amounts of text, and many of the model’s 
core abilities and emergent behaviors (such as answering knowledge-based questions 
and following simple instructions) develop at this stage.
````

### PDF page 207 · printed page 182 · b04

````text
NOTE  Pretraining is the main focus of my earlier book, Build a Large Language 
Model (From Scratch), but familiarity with that material is not required to follow 
this chapter or the rest of this book.
````

### PDF page 207 · printed page 182 · b05

````text
Applying RL on top of a pretrained model is attractive because it lets us optimize 
whole outputs, such as answer correctness or preferences, rather than individual 
tokens and next-token prediction. In this sense, pretraining mainly builds knowl­
edge, while RL shapes how the model uses that knowledge, including its reasoning 
behavior.
````

### PDF page 207 · printed page 182 · b06

````text
As outlined in figure 6.4, the next two subsections provide a high-level overview of 
how RL is used in LLM training, and they set the context for the method we’ll use in the 
rest of this chapter.
````

### PDF page 207 · printed page 182 · b07

````text
6.1.1	
The original RL pipeline with human feedback (RLHF)
````

### PDF page 207 · printed page 182 · b08

````text
In 2022, the InstructGPT paper “Training language models to follow instructions with 
human feedback” (https://arxiv.org/abs/2203.02155) introduced reinforcement 
learning with human feedback (RLHF), a training approach that uses human prefer­
ence labels to modify model behavior. In fact, RLHF was a key ingredient in turning 
GPT-3 into the original model used in ChatGPT, which arguably made LLMs broadly 
popular in 2022.
````

### PDF page 207 · printed page 182 · b09

````text
At a high level, RLHF is the most popular method for implementing the prefer­
ence-tuning stage. Before RLHF, LLMs were primarily trained through pretraining 
and, in some cases, supervised fine-tuning, both of which are based on next-token pre­
diction objectives. RLHF moves beyond this token-level optimization and instead opti­
mizes models on whole outputs (in this case, RLHF optimizes for how humans rank and 
evaluate LLM outputs).
````

### PDF page 207 · printed page 182 · b10

````text
To make this more concrete, consider the following prompt: “I am looking to buy a 
laptop for programming and everyday use. What should I consider?”
````

### PDF page 208 · printed page 183 · b01

````text
	
183
Introduction to RL for LLMs
````

### PDF page 208 · printed page 183 · b02

````text
The core part of this chapter is focused on
implementing RLVR using the GRPO algorithm.
````

### PDF page 208 · printed page 183 · b03

````text
4
````

### PDF page 208 · printed page 183 · b04

````text
High-level introduction to
reinforcement learning
````

### PDF page 208 · printed page 183 · b05

````text
RLVR with GRPO
````

### PDF page 208 · printed page 183 · b06

````text
overview
````

### PDF page 208 · printed page 183 · b07

````text
1
````

### PDF page 208 · printed page 183 · b08

````text
Introduction to
````

### PDF page 208 · printed page 183 · b09

````text
reinforcement
````

### PDF page 208 · printed page 183 · b10

````text
5
````

### PDF page 208 · printed page 183 · b11

````text
learning (RL)
````

### PDF page 208 · printed page 183 · b12

````text
Training
techniques
````

### PDF page 208 · printed page 183 · b13

````text
Loading a
pretrained LLM and
````

### PDF page 208 · printed page 183 · b14

````text
training dataset
````

### PDF page 208 · printed page 183 · b15

````text
Reinforcement
````

### PDF page 208 · printed page 183 · b16

````text
learning
````

### PDF page 208 · printed page 183 · b17

````text
6
````

### PDF page 208 · printed page 183 · b18

````text
Reinforcement learning
````

### PDF page 208 · printed page 183 · b19

````text
Reinforcement learning
````

### PDF page 208 · printed page 183 · b20

````text
with human feedback
````

### PDF page 208 · printed page 183 · b21

````text
Distillation
````

### PDF page 208 · printed page 183 · b22

````text
with verifiable rewards
````

### PDF page 208 · printed page 183 · b23

````text
(RLHF)
````

### PDF page 208 · printed page 183 · b24

````text
(RLVR)
````

### PDF page 208 · printed page 183 · b25

````text
Implementing
GRPO stages
````

### PDF page 208 · printed page 183 · b26

````text
2
3
````

### PDF page 208 · printed page 183 · b27

````text
7
````

### PDF page 208 · printed page 183 · b28

````text
Implementing a
````

### PDF page 208 · printed page 183 · b29

````text
GRPO training
````

### PDF page 208 · printed page 183 · b30

````text
loop
````

### PDF page 208 · printed page 183 · b31

````text
A common step in LLM
development that aligns the 
LLM with human preferences
````

### PDF page 208 · printed page 183 · b32

````text
A technique related to
RLHF but focused on
developing reasoning
capabilities
````

### PDF page 208 · printed page 183 · b33

````text
8
````

### PDF page 208 · printed page 183 · b34

````text
Loading and
evaluating the
````

### PDF page 208 · printed page 183 · b35

````text
trained model
````

### PDF page 208 · printed page 183 · b36

````text
Figure 6.4  Road map of this chapter. After this section’s brief introduction to RL for LLMs, we’ll discuss the 
difference between two RL stages, RLHF and RLVR. In the rest of the chapter, we’ll focus on implementing RLVR 
using the GRPO algorithm.
````

### PDF page 208 · printed page 183 · b37

````text
The model might generate two candidate responses:
````

### PDF page 208 · printed page 183 · b38

````text
¡ Response A: “You should consider the CPU, RAM, storage, GPU, screen resolu­
````

### PDF page 208 · printed page 183 · b39

````text
tion, battery life, keyboard quality, port selection, thermal design, and price.”
````

### PDF page 208 · printed page 183 · b40

````text
¡ Response B: “For programming and everyday use, focus on a fast CPU, at least 
````

### PDF page 208 · printed page 183 · b41

````text
16 GB of RAM, and an SSD with at least 256 GB storage. A comfortable keyboard 
and good battery life also matter. A GPU may only matter if you plan to train 
small LLMs locally.”
````

### PDF page 208 · printed page 183 · b42

````text
Both responses mention relevant points, but a human data annotator might pre­
fer response B because it is more concrete and specific to the use case stated in the 
prompt. In RLHF, such pairwise preferences are collected across many prompts and 
used to train the model to favor responses that humans consistently rank higher.
````

### PDF page 208 · printed page 183 · b43

````text
As shown in figure 6.5, RLHF has two main steps: (1) training a reward model (which 
is itself an LLM), and (2) using that reward model to score the target LLM outputs and 
fine-tune it.
````

### PDF page 208 · printed page 183 · visual evidence

Page inventory records 0 embedded image placements and 64 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=208|View original page]]

### PDF page 209 · printed page 184 · b01

````text
184
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 209 · printed page 184 · b02

````text
Use ranked responses to
train a reward model that
outputs a numeric score.
````

### PDF page 209 · printed page 184 · b03

````text
Sample multiple responses
from an input prompt (e.g., using
temperature and top-   sampling
from the previous chapter).
````

### PDF page 209 · printed page 184 · b04

````text
“Explain RLHF in a
````

### PDF page 209 · printed page 184 · b05

````text
Reward model
````

### PDF page 209 · printed page 184 · b06

````text
simple way”
````

### PDF page 209 · printed page 184 · b07

````text
A
B
````

### PDF page 209 · printed page 184 · b08

````text
“RLHF is like giving
````

### PDF page 209 · printed page 184 · b09

````text
“First the model learns
````

### PDF page 209 · printed page 184 · b10

````text
Step 1
````

### PDF page 209 · printed page 184 · b11

````text
an AI a thumbs up
````

### PDF page 209 · printed page 184 · b12

````text
or…”
````

### PDF page 209 · printed page 184 · b13

````text
language from lots of
text, then humans…”
````

### PDF page 209 · printed page 184 · b14

````text
Train a reward
````

### PDF page 209 · printed page 184 · b15

````text
model
````

### PDF page 209 · printed page 184 · b16

````text
LLM
````

### PDF page 209 · printed page 184 · b17

````text
B
>
>
=
D
C
A
B
````

### PDF page 209 · printed page 184 · b18

````text
C
D
````

### PDF page 209 · printed page 184 · b19

````text
“RLHF trains an AI
by rewarding good
````

### PDF page 209 · printed page 184 · b20

````text
“Think of RLHF as
coaching: the AI tries
````

### PDF page 209 · printed page 184 · b21

````text
an answer…”
````

### PDF page 209 · printed page 184 · b22

````text
behavior and 
discouraging…”
````

### PDF page 209 · printed page 184 · b23

````text
Humans rank
the different
responses by
preference.
````

### PDF page 209 · printed page 184 · b24

````text
Sample a response.
````

### PDF page 209 · printed page 184 · b25

````text
Score the response with
the trained reward model.
````

### PDF page 209 · printed page 184 · b26

````text
“Why do we
need sleep?”
````

### PDF page 209 · printed page 184 · b27

````text
Step 2
````

### PDF page 209 · printed page 184 · b28

````text
Use the
reward model
````

### PDF page 209 · printed page 184 · b29

````text
Reward model
````

### PDF page 209 · printed page 184 · b30

````text
Reward score
````

### PDF page 209 · printed page 184 · b31

````text
LLM to train
````

### PDF page 209 · printed page 184 · b32

````text
“Sleep helps the
brain organize…”
````

### PDF page 209 · printed page 184 · b33

````text
to calculate
rewards and
update the LLM
````

### PDF page 209 · printed page 184 · b34

````text
Use a reward score inside an RL objective to
compute a training signal that is used to
update the model you want to train
````

### PDF page 209 · printed page 184 · b35

````text
Figure 6.5  A two-stage overview of reinforcement learning with human feedback (RLHF). First, a reward model is 
trained on human-ranked responses to assign a preference score to each. Second, the LLM is updated using these 
reward scores within an RL objective to encourage preferred responses and discourage less desirable ones.
````

### PDF page 209 · printed page 184 · b36

````text
The first step in RLHF is training a reward model, as illustrated in the top subpanel of 
figure 6.5. Here, we have the LLM generate multiple responses per prompt (for exam­
ple, using the temperature scaling and top-p filtering approach explained in chapter 
4) and ask human annotators to rank the answers from best to worst based on human 
preference.
````

### PDF page 209 · printed page 184 · b37

````text
These human preferences are converted into training targets for the reward model 
using a statistical preference model that maps pairwise comparisons to relative qual­
ity scores. The reward model, which is usually a separate model initialized from a 
pretrained LLM, is trained to output a single-number (scalar) reward score for each 
response that reflects its perceived quality. The idea is that the reward model can auto­
matically score new model outputs, eliminating the need for human annotation at 
every training step.
````

### PDF page 209 · printed page 184 · visual evidence

Page inventory records 0 embedded image placements and 61 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=209|View original page]]

### PDF page 210 · printed page 185 · b01

````text
	
185
Introduction to RL for LLMs
````

### PDF page 210 · printed page 185 · b02

````text
The second step in RLHF trains the LLM on the reward scores the reward model 
assigns to its answers (for example, a bad answer may receive –2, and a good answer may 
receive +2).
````

### PDF page 210 · printed page 185 · b03

````text
We’re discussing RLHF here because it can be viewed as a precursor to reasoning-­
focused RL methods such as reinforcement learning with verifiable rewards (RLVR). 
While the source of the training signals for RLHF and RLVR differs, the underlying 
structure of the pipeline (generating responses, scoring them, and updating the model 
via RL) is closely related.
````

### PDF page 210 · printed page 185 · b04

````text
6.1.2	
From human feedback to verifiable rewards
````

### PDF page 210 · printed page 185 · b05

````text
RLHF can be fairly involved because it requires training an additional reward model, 
which is often a large LLM that is also expensive to train. Reinforcement learning with 
verifiable rewards (RLVR) simplifies this setup by replacing the LLM reward model 
with verifiable rewards, which are computed deterministically and without human 
annotation. For example, the math verifier introduced in chapter 3 is a verifiable 
reward generator for math problems. Given a math problem (and a correct solution), 
a math verifier automatically checks whether a generated solution’s final answer matches 
the ground truth and assigns a corresponding reward: 1 for a correct response and 0 for 
an incorrect one.
````

### PDF page 210 · printed page 185 · b06

````text
In RLVR, the two-step RLHF pipeline shown in figure 6.5 collapses into a single train­
ing loop that resembles step 2 in RLHF: the model generates responses, the verifier 
assigns rewards, and these rewards are used directly to update the model. This simpli­
fied RLVR training procedure is outlined in figure 6.6.
````

### PDF page 210 · printed page 185 · b07

````text
The correct reference answer
````

### PDF page 210 · printed page 185 · b08

````text
Deterministic verifier that
checks answer correctness
(e.g., the math verifier we
developed in chapter 3)
````

### PDF page 210 · printed page 185 · b09

````text
“What is the value of
````

### PDF page 210 · printed page 185 · b10

````text
Samples a response
````

### PDF page 210 · printed page 185 · b11

````text
3 × (4 + 6) − 5?”
“25”
````

### PDF page 210 · printed page 185 · b12

````text
Verifier
“First compute the
````

### PDF page 210 · printed page 185 · b13

````text
LLM to train
Correct /
incorrect
````

### PDF page 210 · printed page 185 · b14

````text
parentheses…
So the answer is 25.”
````

### PDF page 210 · printed page 185 · b15

````text
Use reward (correctness label) inside an RL objective to compute a
training signal that is used to update the model we want to train.
````

### PDF page 210 · printed page 185 · b16

````text
Figure 6.6  Overview of RLVR. The LLM generates a response that is evaluated by a deterministic 
verifier, such as the math verifier from chapter 3, which assigns a correctness label that’s used as a 
reward signal within an RL objective to update the model.
````

### PDF page 210 · printed page 185 · visual evidence

Page inventory records 0 embedded image placements and 31 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=210|View original page]]

### PDF page 211 · printed page 186 · b01

````text
186
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 211 · printed page 186 · b02

````text
The popularity of RLVR can largely be traced to the success of DeepSeek-R1 in 2025 
(https://arxiv.org/abs/2501.12948), which demonstrated that strong reasoning per­
formance can be achieved without relying on human preference data or a learned 
reward model. DeepSeek-R1 trained reasoning behavior by using automatically verifi­
able rewards, including correctness checks for math problems (similar to our verifier 
in chapter 3) and code compilation and execution for code-related tasks.
````

### PDF page 211 · printed page 186 · b03

````text
Code execution is outside the scope of this book because it would require training 
the LLM in a secure execution environment. That would mean compiling and running 
model-generated code inside an isolated sandbox so it cannot access the host system, 
private files, or external services in unsafe ways, making the setup considerably more 
complex than solving math problems. Either way, the idea behind verifying math tasks 
(checking whether an answer is correct as a binary label) and code compilation (check­
ing whether code compiles, also as a binary label) is similar, and the RLVR training 
algorithm would be identical.
````

### PDF page 211 · printed page 186 · b04

````text
To summarize, RLVR offers several practical advantages over RLHF. First, it removes 
the need to train and maintain a separate reward model, which is often comparable in 
size and cost to the base LLM. 
````

### PDF page 211 · printed page 186 · b05

````text
Second, RLVR requires access to reliable verification signals, which restricts it to 
certain domains, such as math and code. But verifiable rewards are deterministic 
and reproducible, meaning they produce the same result every time for the same 
output, which avoids the noise and inconsistency that arise in human preference 
annotations.
````

### PDF page 211 · printed page 186 · b06

````text
Finally, RLVR scales naturally to large training sets because, given a reference solu­
tion, rewards can be computed automatically for any number of model-generated 
answers without additional human labeling effort.
````

### PDF page 211 · printed page 186 · b07

````text
6.2	
RLVR using GRPO
````

### PDF page 211 · printed page 186 · b08

````text
Now that we’ve looked at the big picture and seen how RL fits within the overall devel­
opment cycle of LLMs, we’ll turn to the implementation. Specifically, we’ll implement 
RLVR to train a reasoning model, as illustrated in the chapter road map in figure 6.7. 
This method is similar to DeepSeek-R1-Zero, but we’ll apply it at a much smaller scale, 
using a smaller model and less data, since a comparable full training run would require 
several hundred thousand dollars in GPU compute.
````

### PDF page 211 · printed page 186 · b09

````text
RLVR defines the overall training setup, namely, the use of automatically verifi­
able rewards. In addition, we need a concrete policy optimization algorithm that can 
be used within this RLVR framework to update the model weights and train the 
model. 
````

### PDF page 211 · printed page 186 · b10

````text
The term “policy” is RL-specific jargon and refers, in this context, to the LLM we 
want to train. Specifically, we’ll use the Group Relative Policy Optimization (GRPO) 
algorithm for policy optimization. In short, RLVR determines what learning signal 
is available, and GRPO determines how that signal is used to update the model 
weights.
````

### PDF page 212 · printed page 187 · b01

````text
	
187
RLVR using GRPO
````

### PDF page 212 · printed page 187 · b02

````text
We now get to the core part of this chapter, which is
about implementing RLVR using the GRPO algorithm.
````

### PDF page 212 · printed page 187 · b03

````text
4
````

### PDF page 212 · printed page 187 · b04

````text
RLVR with GRPO
````

### PDF page 212 · printed page 187 · b05

````text
overview
````

### PDF page 212 · printed page 187 · b06

````text
1
````

### PDF page 212 · printed page 187 · b07

````text
Introduction to
````

### PDF page 212 · printed page 187 · b08

````text
reinforcement
````

### PDF page 212 · printed page 187 · b09

````text
5
````

### PDF page 212 · printed page 187 · b10

````text
learning (RL)
````

### PDF page 212 · printed page 187 · b11

````text
Training
techniques
````

### PDF page 212 · printed page 187 · b12

````text
Loading a
pretrained LLM and
````

### PDF page 212 · printed page 187 · b13

````text
training dataset
````

### PDF page 212 · printed page 187 · b14

````text
Reinforcement
````

### PDF page 212 · printed page 187 · b15

````text
learning
````

### PDF page 212 · printed page 187 · b16

````text
6
````

### PDF page 212 · printed page 187 · b17

````text
Reinforcement learning
````

### PDF page 212 · printed page 187 · b18

````text
Reinforcement learning
````

### PDF page 212 · printed page 187 · b19

````text
with human feedback
````

### PDF page 212 · printed page 187 · b20

````text
Distillation
````

### PDF page 212 · printed page 187 · b21

````text
with verifiable rewards
````

### PDF page 212 · printed page 187 · b22

````text
(RLHF)
````

### PDF page 212 · printed page 187 · b23

````text
(RLVR)
````

### PDF page 212 · printed page 187 · b24

````text
Implementing
GRPO stages
````

### PDF page 212 · printed page 187 · b25

````text
2
3
````

### PDF page 212 · printed page 187 · b26

````text
7
````

### PDF page 212 · printed page 187 · b27

````text
Implementing
GRPO training
````

### PDF page 212 · printed page 187 · b28

````text
loop
````

### PDF page 212 · printed page 187 · b29

````text
8
````

### PDF page 212 · printed page 187 · b30

````text
Loading and
evaluating the
````

### PDF page 212 · printed page 187 · b31

````text
trained model
````

### PDF page 212 · printed page 187 · b32

````text
Figure 6.7  We’ve seen the two main RL approaches for LLMs, RLHF and RLVR. The remaining sections of this 
chapter focus on implementing RLVR using the GRPO algorithm, from loading the dataset to implementing the full 
training loop.
````

### PDF page 212 · printed page 187 · b33

````text
Policy gradient algorithms
````

### PDF page 212 · printed page 187 · b34

````text
A widely used policy gradient algorithm for LLMs is Proximal Policy Optimization (PPO), 
which was popularized in RLHF. In principle, the same algorithm could also be applied 
in an RLVR setting.
````

### PDF page 212 · printed page 187 · b35

````text
When training the DeepSeek-R1 reasoning models, the DeepSeek team opted for a 
simpler alternative, GRPO, which was originally introduced in their “DeepSeekMath” 
paper (https://arxiv.org/abs/2402.03300). GRPO is more resource friendly than 
PPO because it doesn’t require a separate value model to estimate the value function. 
Instead, GRPO derives its learning signal from relative comparisons within a group of 
sampled responses, which substantially reduces computational overhead. If you’re 
interested, you can find a more detailed side-by-side comparison of PPO and GRPO in my 
article “The State of Reinforcement Learning for LLM Reasoning” (https://magazine
.sebastianraschka.com/p/the-state-of-llm-reasoning-model-training).
````

### PDF page 212 · printed page 187 · visual evidence

Page inventory records 0 embedded image placements and 64 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=212|View original page]]

### PDF page 213 · printed page 188 · b01

````text
188
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 213 · printed page 188 · b02

````text
(continued)
````

### PDF page 213 · printed page 188 · b03

````text
In this chapter, we’ll focus on implementing RLVR using GRPO, much like what Deep­
Seek-R1 and other popular reasoning models use. In the next chapter, we’ll build 
on this foundation and introduce several practical extensions to GRPO that further 
improve training stability and reasoning performance.
````

### PDF page 213 · printed page 188 · b04

````text
6.2.1	
High-level GRPO intuition via a chef analogy
````

### PDF page 213 · printed page 188 · b05

````text
The technical details of the GRPO algorithm for RLVR can initially be a bit overwhelm­
ing because it has many moving parts and a lot of domain-specific RL terminology. So 
before we start with a technical overview and implementation, take a look at figure 6.8, 
which introduces the technical terms and approach of GRPO through the analogy of a 
chef preparing a meal.
````

### PDF page 213 · printed page 188 · b06

````text
Content in boxes illustrates the GRPO algorithm
for RLVR via a chef (cooking) analogy.
````

### PDF page 213 · printed page 188 · b07

````text
1
````

### PDF page 213 · printed page 188 · b08

````text
11
````

### PDF page 213 · printed page 188 · b09

````text
Customer request (e.g., lasagna)
Prompt
````

### PDF page 213 · printed page 188 · b10

````text
Update cooking style
````

### PDF page 213 · printed page 188 · b11

````text
Gradient-based model weight update
````

### PDF page 213 · printed page 188 · b12

````text
2
````

### PDF page 213 · printed page 188 · b13

````text
Generate multiple recipes
Rollouts
````

### PDF page 213 · printed page 188 · b14

````text
Logprobs
Reference logprobs
````

### PDF page 213 · printed page 188 · b15

````text
3
````

### PDF page 213 · printed page 188 · b16

````text
8
````

### PDF page 213 · printed page 188 · b17

````text
6
````

### PDF page 213 · printed page 188 · b18

````text
Measure cooking style
````

### PDF page 213 · printed page 188 · b19

````text
Serve multiple dishes
Completions
````

### PDF page 213 · printed page 188 · b20

````text
likelihood
Check original cookbook
````

### PDF page 213 · printed page 188 · b21

````text
4
````

### PDF page 213 · printed page 188 · b22

````text
Get customer feedback
````

### PDF page 213 · printed page 188 · b23

````text
Reward
````

### PDF page 213 · printed page 188 · b24

````text
5
````

### PDF page 213 · printed page 188 · b25

````text
Relative performance among
````

### PDF page 213 · printed page 188 · b26

````text
dishes
Advantages
````

### PDF page 213 · printed page 188 · b27

````text
7
````

### PDF page 213 · printed page 188 · b28

````text
9
````

### PDF page 213 · printed page 188 · b29

````text
Preference-based cooking
````

### PDF page 213 · printed page 188 · b30

````text
Style-preservation penalty
````

### PDF page 213 · printed page 188 · b31

````text
adjustment
Policy gradient loss
````

### PDF page 213 · printed page 188 · b32

````text
Kullback-Leibler (KL)
````

### PDF page 213 · printed page 188 · b33

````text
loss term
````

### PDF page 213 · printed page 188 · b34

````text
The term next to each box represents the
technical term used when implementing
reinforcement learning algorithms like GRPO.
````

### PDF page 213 · printed page 188 · b35

````text
10
````

### PDF page 213 · printed page 188 · b36

````text
Overall cooking adjustment
````

### PDF page 213 · printed page 188 · b37

````text
Total loss
````

### PDF page 213 · printed page 188 · b38

````text
Figure 6.8  Overview of the GRPO algorithm for RLVR using a chef analogy. Multiple rollouts are generated and 
scored, relative advantages are computed, and a policy gradient objective with a KL-based regularization loss term 
is used to update the model parameters.
````

### PDF page 213 · printed page 188 · visual evidence

Page inventory records 0 embedded image placements and 73 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=213|View original page]]

### PDF page 214 · printed page 189 · b01

````text
	
189
RLVR using GRPO
````

### PDF page 214 · printed page 189 · b02

````text
Walking through the flowchart in figure 6.8, imagine we’re running a small food deliv­
ery service:
````

### PDF page 214 · printed page 189 · b03

````text
1	 Each day, we receive a single customer request (the prompt) asking us to prepare 
a certain dish (for example, lasagna).
````

### PDF page 214 · printed page 189 · b04

````text
2	 For that request, we cook our famous lasagna dish, but while doing so, we try out 
several different recipe variations (the rollouts).
````

### PDF page 214 · printed page 189 · b05

````text
3	 After preparing the recipes, we create multiple dishes (completions). Note that in 
the LLM setting, a rollout refers to the entire generation process for a prompt, 
while a completion is the resulting output text. In practice, the two terms are 
often used interchangeably.
````

### PDF page 214 · printed page 189 · b06

````text
4	 Customers only give us feedback (the reward) after tasting the entire dish, not 
while it is being prepared. This means we judge the final result as a whole rather 
than judging the individual cooking steps.
````

### PDF page 214 · printed page 189 · b07

````text
5	 We compare how the dishes performed relative to each other based on the cus­
tomer feedback from stage 4. This helps us identify which recipe variations received 
higher rewards and which received lower rewards for this particular request.
````

### PDF page 214 · printed page 189 · b08

````text
6	 For each completed dish, we also keep track of how typical it was of our current 
cooking style, that is, how closely it followed our usual techniques and ingredient 
choices (logprobs).
````

### PDF page 214 · printed page 189 · b09

````text
7	 Using relative feedback from stage 5 and how characteristic each dish was of our 
current cooking style from stage 6, we determine how to tweak the cooking style 
(policy gradient loss). Here, we want to reinforce choices that led to better dishes 
and reduce those that led to worse ones.
````

### PDF page 214 · printed page 189 · b10

````text
8	 At the same time, we consult our original cookbook.
````

### PDF page 214 · printed page 189 · b11

````text
9	 We then apply a style-preservation penalty that encourages trying new recipe vari­
ations but prevents overly drastic changes to our cooking style that could scare 
away existing customers.
````

### PDF page 214 · printed page 189 · b12

````text
10	 The preference-based adjustment and the cooking style-preservation penalty are 
combined into a single overall measure, or overall loss, that determines how the 
cooking style should change. The goal is to balance customer satisfaction with 
consistency.
````

### PDF page 214 · printed page 189 · b13

````text
11	 Finally, we update the cooking style (gradient-based model weight update) so 
that future dishes are more likely to satisfy customer preferences while remaining 
close to the original cookbook.
````

### PDF page 214 · printed page 189 · b14

````text
Even in this relatively basic analogy, GRPO still has lots of components and moving parts.
````

### PDF page 214 · printed page 189 · b15

````text
6.2.2	
The high-level GRPO procedure
````

### PDF page 214 · printed page 189 · b16

````text
Following the chef analogy from the previous section, the flowchart in figure 6.9 pro­
vides a technical overview of the GRPO algorithm for RLVR, with concrete values that 
we will compute as we implement GRPO step by step.
````

### PDF page 215 · printed page 190 · b01

````text
190
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 215 · printed page 190 · b02

````text
Using temperature scaling and top-
filtering from chapter 4, we let the
LLM generate different responses
(rollouts) from a given prompt.
````

### PDF page 215 · printed page 190 · b03

````text
We compute a correctness
and format reward using
the math verifier from
chapter 3.
````

### PDF page 215 · printed page 190 · b04

````text
We will compute the KL
term in the next chapter.
````

### PDF page 215 · printed page 190 · b05

````text
We compute
the advantages
from the list of
reward values.
````

### PDF page 215 · printed page 190 · b06

````text
Prompt
````

### PDF page 215 · printed page 190 · b07

````text
“Half the value of 3x - 9
````

### PDF page 215 · printed page 190 · b08

````text
We compute the
log probability
(logprob) of each
answer (rollout)
as in the previous
chapter.
````

### PDF page 215 · printed page 190 · b09

````text
1
````

### PDF page 215 · printed page 190 · b10

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 215 · printed page 190 · b11

````text
result in \boxed{}”
````

### PDF page 215 · printed page 190 · b12

````text
LLM to train
````

### PDF page 215 · printed page 190 · b13

````text
Reference LLM
````

### PDF page 215 · printed page 190 · b14

````text
LLM to train
````

### PDF page 215 · printed page 190 · b15

````text
2
3
4
````

### PDF page 215 · printed page 190 · b16

````text
4
````

### PDF page 215 · printed page 190 · b17

````text
Reference logprobs
````

### PDF page 215 · printed page 190 · b18

````text
Logprobs
````

### PDF page 215 · printed page 190 · b19

````text
Logprobs
````

### PDF page 215 · printed page 190 · b20

````text
Advantages
````

### PDF page 215 · printed page 190 · b21

````text
Rewards
````

### PDF page 215 · printed page 190 · b22

````text
1.0
````

### PDF page 215 · printed page 190 · b23

````text
0.8659
````

### PDF page 215 · printed page 190 · b24

````text
-7.9243
````

### PDF page 215 · printed page 190 · b25

````text
-7.9243
````

### PDF page 215 · printed page 190 · b26

````text
-7.6128
````

### PDF page 215 · printed page 190 · b27

````text
“\boxed{83}”
````

### PDF page 215 · printed page 190 · b28

````text
0.8659
````

### PDF page 215 · printed page 190 · b29

````text
1.0
````

### PDF page 215 · printed page 190 · b30

````text
-20.1546
````

### PDF page 215 · printed page 190 · b31

````text
-20.1546
````

### PDF page 215 · printed page 190 · b32

````text
-20.6031
````

### PDF page 215 · printed page 190 · b33

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 215 · printed page 190 · b34

````text
“…The final answer
````

### PDF page 215 · printed page 190 · b35

````text
-0.8659
````

### PDF page 215 · printed page 190 · b36

````text
0.0
````

### PDF page 215 · printed page 190 · b37

````text
-16.6130
````

### PDF page 215 · printed page 190 · b38

````text
-16.6130
````

### PDF page 215 · printed page 190 · b39

````text
-16.2687
````

### PDF page 215 · printed page 190 · b40

````text
is 83”
````

### PDF page 215 · printed page 190 · b41

````text
-23.6049
````

### PDF page 215 · printed page 190 · b42

````text
-0.8659
````

### PDF page 215 · printed page 190 · b43

````text
0.0
````

### PDF page 215 · printed page 190 · b44

````text
-23.3677
````

### PDF page 215 · printed page 190 · b45

````text
-23.3677
````

### PDF page 215 · printed page 190 · b46

````text
“…We get
\boxed{38}”
````

### PDF page 215 · printed page 190 · b47

````text
Rollouts
````

### PDF page 215 · printed page 190 · b48

````text
-0.0075
KL loss term
````

### PDF page 215 · printed page 190 · b49

````text
-2.5764
````

### PDF page 215 · printed page 190 · b50

````text
Policy gradient loss
````

### PDF page 215 · printed page 190 · b51

````text
5
````

### PDF page 215 · printed page 190 · b52

````text
-2.5839 
Total loss
````

### PDF page 215 · printed page 190 · b53

````text
6
````

### PDF page 215 · printed page 190 · b54

````text
We calculate loss gradient 
and update model weights.
````

### PDF page 215 · printed page 190 · b55

````text
We elementwise-multiply
advantages and logprobs and
average the resulting values to
calculate the loss.
````

### PDF page 215 · printed page 190 · b56

````text
Figure 6.9  Step-by-step GRPO update for RLVR. (1) A prompt is sampled and multiple rollouts are generated. (2) 
Each rollout is scored using a verifiable reward. (3) Group-relative advantages are computed from these rewards. 
(4) The log probability of each rollout under the current model is calculated. (5) Advantages and log probabilities 
are combined to form the policy gradient loss. (6) A KL regularization term against a reference model is added, and 
the resulting total loss is used to update the model parameters.
````

### PDF page 215 · printed page 190 · visual evidence

Page inventory records 0 embedded image placements and 103 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=215|View original page]]

### PDF page 216 · printed page 191 · b01

````text
	
191
Loading a pretrained model
````

### PDF page 216 · printed page 191 · b02

````text
The GRPO outline in figure 6.9 contains many technical components. We’ll start by 
implementing a simplified version of GRPO that omits the KL loss term shown on the 
right side of the figure. In chapter 7, we’ll add this missing KL loss term for complete­
ness. The KL loss is part of the original GRPO formulation, but it is not strictly essential. 
Many LLM developers omit it in practice because doing so simplifies implementation 
and can sometimes improve modeling performance.
````

### PDF page 216 · printed page 191 · b03

````text
NOTE  Readers experienced with GRPO or other policy gradient methods may 
wonder about the use of clipped policy ratios; we’ll cover them in the next 
chapter.
````

### PDF page 216 · printed page 191 · b04

````text
If the overview shown in figure 6.9 looks complicated, don’t worry. We will build up the 
algorithm step by step. For now, it’s best to treat figure 6.9 as a high-level road map that 
will help orient us as we work through the individual pieces.
````

### PDF page 216 · printed page 191 · b05

````text
6.3	
Loading a pretrained model
````

### PDF page 216 · printed page 191 · b06

````text
As in previous chapters, we’ll begin by loading the pretrained model (see stage 5 in fig­
ure 6.10), which we’ll then use to generate the rollouts (answers to a prompt) needed 
for GRPO.
````

### PDF page 216 · printed page 191 · b07

````text
As usual, we start with
a pretrained model.
````

### PDF page 216 · printed page 191 · b08

````text
4
````

### PDF page 216 · printed page 191 · b09

````text
RLVR with GRPO
````

### PDF page 216 · printed page 191 · b10

````text
overview
````

### PDF page 216 · printed page 191 · b11

````text
1
````

### PDF page 216 · printed page 191 · b12

````text
Introduction to
````

### PDF page 216 · printed page 191 · b13

````text
reinforcement
````

### PDF page 216 · printed page 191 · b14

````text
5
````

### PDF page 216 · printed page 191 · b15

````text
learning (RL)
````

### PDF page 216 · printed page 191 · b16

````text
Training
techniques
````

### PDF page 216 · printed page 191 · b17

````text
Loading a
pretrained LLM and
````

### PDF page 216 · printed page 191 · b18

````text
training dataset
````

### PDF page 216 · printed page 191 · b19

````text
Reinforcement
````

### PDF page 216 · printed page 191 · b20

````text
learning
````

### PDF page 216 · printed page 191 · b21

````text
6
````

### PDF page 216 · printed page 191 · b22

````text
Reinforcement learning
````

### PDF page 216 · printed page 191 · b23

````text
Reinforcement learning
````

### PDF page 216 · printed page 191 · b24

````text
with verifiable rewards
````

### PDF page 216 · printed page 191 · b25

````text
Distillation
````

### PDF page 216 · printed page 191 · b26

````text
with human feedback
````

### PDF page 216 · printed page 191 · b27

````text
(RLVR)
````

### PDF page 216 · printed page 191 · b28

````text
(RLHF)
````

### PDF page 216 · printed page 191 · b29

````text
Implementing
GRPO stages
````

### PDF page 216 · printed page 191 · b30

````text
2
3
````

### PDF page 216 · printed page 191 · b31

````text
7
````

### PDF page 216 · printed page 191 · b32

````text
Implementing
GRPO training
````

### PDF page 216 · printed page 191 · b33

````text
loop
````

### PDF page 216 · printed page 191 · b34

````text
8
````

### PDF page 216 · printed page 191 · b35

````text
Loading and
evaluating the
````

### PDF page 216 · printed page 191 · b36

````text
trained model
````

### PDF page 216 · printed page 191 · b37

````text
Figure 6.10  In stage 5, we load the pretrained model (this section) and dataset (next section) that we will use for 
the model training.
````

### PDF page 216 · printed page 191 · visual evidence

Page inventory records 0 embedded image placements and 62 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=216|View original page]]

### PDF page 217 · printed page 192 · b01

````text
192
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 217 · printed page 192 · b02

````text
The following listing shows the same code we’ve used previously for loading the 
tokenizer and base model.
````

### PDF page 217 · printed page 192 · b03

````text
Listing 6.1  Loading the tokenizer and base model
````

### PDF page 217 · printed page 192 · b04

````text
Delete this line to run the code on a 
GPU (if supported by your machine).
````

### PDF page 217 · printed page 192 · b05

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

### PDF page 217 · printed page 192 · b06

````text
Note that the preceding code runs on the CPU by default, to ensure you get results that 
are more consistent with those shown in this chapter. Once you have gone through this 
chapter in full, I recommend deleting the line device = torch.device("cpu") and run­
ning the chapter code on a GPU.
````

### PDF page 217 · printed page 192 · b07

````text
Next, to ensure that the model is loaded correctly, we’ll check it with the tempera­
ture and top-p sampler code from chapter 4 on a simple math prompt.
````

### PDF page 217 · printed page 192 · b08

````text
Listing 6.2  Generating text with temperature scaling and top-p sampling
````

### PDF page 217 · printed page 192 · b09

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
 
torch.manual_seed(0)
response = generate_text_stream_concat_flex(
    model, tokenizer, prompt, device,
    max_new_tokens=2048, verbose=True,
    generate_func=generate_text_top_p_stream_cache,
    temperature=0.9,
    top_p=0.9
)
print(response)
````

### PDF page 217 · printed page 192 · b10

````text
The model prints " \boxed{58}", which is an incorrect answer (83 is correct), but that’s 
okay because the goal here was merely to make sure that the code runs without issue.
````

### PDF page 217 · printed page 192 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=217|View original page]]

### PDF page 218 · printed page 193 · b01

````text
	
193
Loading a MATH training subset
````

### PDF page 218 · printed page 193 · b02

````text
6.4	
Loading a MATH training subset
````

### PDF page 218 · printed page 193 · b03

````text
Next, we’ll load the dataset that we’ll use to train the model with GRPO. We’ll use 
a non-overlapping training subset derived from the original MATH dataset, which 
means that all MATH-500 evaluation problems are explicitly excluded from the train­
ing data. This prevents data leakage and ensures a clean separation between training 
and evaluation, as illustrated in figure 6.11.
````

### PDF page 218 · printed page 193 · b04

````text
NOTE  For details on how this dataset was constructed, see https://github
.com/rasbt/math_full_minus_math500.
````

### PDF page 218 · printed page 193 · b05

````text
Mathematics Aptitude Test of Heuristics
````

### PDF page 218 · printed page 193 · b06

````text
(MATH) dataset
````

### PDF page 218 · printed page 193 · b07

````text
12,500 math problems
````

### PDF page 218 · printed page 193 · b08

````text
500 math problems
12,000 math problems
````

### PDF page 218 · printed page 193 · b09

````text
Example problems in MATH
to illustrate the structure
of the dataset
MATH test set
````

### PDF page 218 · printed page 193 · b10

````text
MATH training set
````

### PDF page 218 · printed page 193 · b11

````text
(“MATH-500”)
````

### PDF page 218 · printed page 193 · b12

````text
In chapter 3, we used the
MATH-500 dataset for
model evaluation.
````

### PDF page 218 · printed page 193 · b13

````text
In this chapter, we use 12,000 math
problems, which don’t overlap with
MATH-500, for model training.
````

### PDF page 218 · printed page 193 · b14

````text
Figure 6.11  Structure and split of the MATH dataset. The full dataset contains about 12,500 problems divided 
into a 500-problem test set (MATH-500), which we used for model evaluation in chapter 3. A non-overlapping set of 
12,000 problems is used for training in this chapter.
````

### PDF page 218 · printed page 193 · b15

````text
To load the 12,000 math problems from the MATH training set shown in figure 6.11, 
we’ll define the following load_math_train function. It is similar to the load_math500_
````

### PDF page 218 · printed page 193 · b16

````text
test function in chapter 3 except that we specify a different file path.
````

### PDF page 218 · printed page 193 · b17

````text
Listing 6.3  Loading the MATH training set
````

### PDF page 218 · printed page 193 · b18

````text
import json
import requests
from pathlib import Path
 
def load_math_train(local_path="math_train.json", save_copy=True):
    local_path = Path(local_path)
 
````

### PDF page 218 · printed page 193 · visual evidence

Page inventory records 1 embedded image placements and 36 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=218|View original page]]

### PDF page 219 · printed page 194 · b01

````text
194
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 219 · printed page 194 · b02

````text
Alternative URL in case 
the GitHub-hosted file 
is unavailable
````

### PDF page 219 · printed page 194 · b03

````text
Load from a local file if it’s 
already downloaded.
````

### PDF page 219 · printed page 194 · b04

````text
Optionally cache a local 
copy for future runs. 
````

### PDF page 219 · printed page 194 · b05

````text
    url = (
        "https://raw.githubusercontent.com/rasbt/"
        "math_full_minus_math500/refs/heads/main/"
        "math_full_minus_math500.json"
    )
    backup_url = (  
        "https://f001.backblazeb2.com/file/reasoning-from-scratch/"
        "MATH/math_full_minus_math500.json"
    )
 
    if local_path.exists():   
        with local_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        try:
            r = requests.get(url, timeout=30)
            r.raise_for_status()
        except requests.RequestException:
            print("Using backup URL.")
            r = requests.get(backup_url, timeout=30)
            r.raise_for_status()
 
        data = r.json()
 
        if save_copy:  
            with local_path.open("w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
 
    return data
````

### PDF page 219 · printed page 194 · b06

````text
math_train = load_math_train()
print("Dataset size:", len(math_train))
````

### PDF page 219 · printed page 194 · b07

````text
The preceding code should print "Dataset size: 12000" to indicate that the dataset 
was loaded correctly.
````

### PDF page 219 · printed page 194 · b08

````text
Next, we can print one of the 12,000 entries to get an idea of the dataset structure. 
For this, we’ll use the pprint function from the pprint standard library because it pro­
vides nicer formatting for dictionary entries than the regular print function:
````

### PDF page 219 · printed page 194 · b09

````text
from pprint import pprint
pprint(math_train[4])
````

### PDF page 219 · printed page 194 · b10

````text
This is the resulting entry (index 4 corresponds to the fifth entry in the dataset):
````

### PDF page 219 · printed page 194 · b11

````text
{
    "answer": "6",
    "level": "Level 3",
    "problem": (
        "Sam is hired for a 20-day period. On days that he "
        "works, he earns $\\$60. For each day that he does "
        "not work, $\\$30 is subtracted from his earnings. "
        "At the end of the 20-day period, he received "
        "$\\$660. How many days did he not work?"
    ),
    "solution": (
````

### PDF page 219 · printed page 194 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=219|View original page]]

### PDF page 220 · printed page 195 · b01

````text
	
195
Sampling rollouts
````

### PDF page 220 · printed page 195 · b02

````text
        "Call $x$ the number of days Sam works and $y$ the "
        "number of days he does not... Thus, Sam did not "
        "work for $\\boxed{6}$ days."
    ),
    "type": "Algebra",
    "unique_id": 4,
}
````

### PDF page 220 · printed page 195 · b03

````text
As you can see, each dataset example is stored as a dictionary with several fields. For 
training, the relevant fields are "problem", which serves as the prompt, and "answer", 
which is the target against which we verify the model’s output using the math verifier.
````

### PDF page 220 · printed page 195 · b04

````text
The dataset also includes a full worked solution in the "solution" field. While such 
step-by-step solutions could in principle be used to evaluate intermediate reasoning 
steps, doing so would unnecessarily constrain the model and risk overfitting to a spe­
cific solution and style. Instead, we want to allow the model to explore the solution 
space more freely.
````

### PDF page 220 · printed page 195 · b05

````text
6.5	
Sampling rollouts
````

### PDF page 220 · printed page 195 · b06

````text
Now that we’ve set up the pretrained base model and loaded the dataset, we are ready 
to implement the GRPO stages, as illustrated in figure 6.12.
````

### PDF page 220 · printed page 195 · b07

````text
4
````

### PDF page 220 · printed page 195 · b08

````text
RLVR with GRPO
````

### PDF page 220 · printed page 195 · b09

````text
overview
````

### PDF page 220 · printed page 195 · b10

````text
1
````

### PDF page 220 · printed page 195 · b11

````text
Introduction to
````

### PDF page 220 · printed page 195 · b12

````text
reinforcement
````

### PDF page 220 · printed page 195 · b13

````text
5
````

### PDF page 220 · printed page 195 · b14

````text
learning (RL)
````

### PDF page 220 · printed page 195 · b15

````text
Training
techniques
````

### PDF page 220 · printed page 195 · b16

````text
Loading a
pretrained LLM and
````

### PDF page 220 · printed page 195 · b17

````text
training dataset
````

### PDF page 220 · printed page 195 · b18

````text
Reinforcement
````

### PDF page 220 · printed page 195 · b19

````text
learning
````

### PDF page 220 · printed page 195 · b20

````text
6
````

### PDF page 220 · printed page 195 · b21

````text
Reinforcement learning
````

### PDF page 220 · printed page 195 · b22

````text
Reinforcement learning
````

### PDF page 220 · printed page 195 · b23

````text
Distillation
````

### PDF page 220 · printed page 195 · b24

````text
with human feedback
````

### PDF page 220 · printed page 195 · b25

````text
with verifiable rewards
````

### PDF page 220 · printed page 195 · b26

````text
(RLHF)
````

### PDF page 220 · printed page 195 · b27

````text
(RLVR)
````

### PDF page 220 · printed page 195 · b28

````text
Implementing
GRPO stages
````

### PDF page 220 · printed page 195 · b29

````text
2
3
````

### PDF page 220 · printed page 195 · b30

````text
7
````

### PDF page 220 · printed page 195 · b31

````text
Implementing
GRPO training
````

### PDF page 220 · printed page 195 · b32

````text
loop
````

### PDF page 220 · printed page 195 · b33

````text
In this section, we begin implementing the
individual stages of the GRPO algorithm.
````

### PDF page 220 · printed page 195 · b34

````text
8
````

### PDF page 220 · printed page 195 · b35

````text
Loading and
evaluating the
````

### PDF page 220 · printed page 195 · b36

````text
trained model
````

### PDF page 220 · printed page 195 · b37

````text
Figure 6.12  This and the following sections implement the GRPO stages needed to train the LLM via verifiable 
rewards on the MATH dataset.
````

### PDF page 220 · printed page 195 · visual evidence

Page inventory records 0 embedded image placements and 63 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=220|View original page]]

### PDF page 221 · printed page 196 · b01

````text
196
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 221 · printed page 196 · b02

````text
Figure 6.13 revisits the GRPO overview we introduced earlier in a simplified form that 
omits the KL loss term, short for Kullback-Leibler divergence loss. We’ll add it in the 
next chapter. We can think of the KL loss as a penalty term that discourages the updated 
model from drifting too far from a reference model. Figure 6.13 will serve as a simpli­
fied road map that we can refer to as we step through the algorithm’s components.
````

### PDF page 221 · printed page 196 · b03

````text
Prompt
````

### PDF page 221 · printed page 196 · b04

````text
“Half the value of 3x - 9
````

### PDF page 221 · printed page 196 · b05

````text
1
````

### PDF page 221 · printed page 196 · b06

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 221 · printed page 196 · b07

````text
In this first GRPO stage, we
pass the prompt to the LLM
and let it generate different
rollouts (answers).
````

### PDF page 221 · printed page 196 · b08

````text
result in \boxed{}”
````

### PDF page 221 · printed page 196 · b09

````text
LLM to train
````

### PDF page 221 · printed page 196 · b10

````text
2
3
4
````

### PDF page 221 · printed page 196 · b11

````text
4
````

### PDF page 221 · printed page 196 · b12

````text
Logprobs
````

### PDF page 221 · printed page 196 · b13

````text
Advantages
````

### PDF page 221 · printed page 196 · b14

````text
Rewards
````

### PDF page 221 · printed page 196 · b15

````text
“\boxed{83}”
````

### PDF page 221 · printed page 196 · b16

````text
-7.9243
````

### PDF page 221 · printed page 196 · b17

````text
0.8659
````

### PDF page 221 · printed page 196 · b18

````text
1.0
````

### PDF page 221 · printed page 196 · b19

````text
0.8659
````

### PDF page 221 · printed page 196 · b20

````text
1.0
````

### PDF page 221 · printed page 196 · b21

````text
-20.1546
````

### PDF page 221 · printed page 196 · b22

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 221 · printed page 196 · b23

````text
“…The final answer
````

### PDF page 221 · printed page 196 · b24

````text
-0.8659
````

### PDF page 221 · printed page 196 · b25

````text
0.0
````

### PDF page 221 · printed page 196 · b26

````text
-16.6130
````

### PDF page 221 · printed page 196 · b27

````text
is 83”
````

### PDF page 221 · printed page 196 · b28

````text
-0.8659
````

### PDF page 221 · printed page 196 · b29

````text
0.0
````

### PDF page 221 · printed page 196 · b30

````text
-23.3677
````

### PDF page 221 · printed page 196 · b31

````text
“…We get
\boxed{38}”
````

### PDF page 221 · printed page 196 · b32

````text
Rollouts
````

### PDF page 221 · printed page 196 · b33

````text
6
````

### PDF page 221 · printed page 196 · b34

````text
-2.5764
````

### PDF page 221 · printed page 196 · b35

````text
Policy gradient loss
````

### PDF page 221 · printed page 196 · b36

````text
5
````

### PDF page 221 · printed page 196 · b37

````text
Calculate the loss
gradient and update
the model weights.
````

### PDF page 221 · printed page 196 · b38

````text
Figure 6.13  Step-by-step GRPO update for RLVR (without the KL loss term). We’ll begin by prompting 
the LLM to generate different rollouts.
````

### PDF page 221 · printed page 196 · b39

````text
As shown in figure 6.13, we’ll first use the LLM to generate multiple rollouts. Here, 
rollout is an RL term that simply refers to a complete answer generated by the model for 
a given prompt.
````

### PDF page 221 · printed page 196 · b40

````text
We could reuse the generate_text_stream_concat_flex function from listing 6.2 to 
generate the rollouts. When we defined that function earlier, though, we decorated 
````

### PDF page 221 · printed page 196 · visual evidence

Page inventory records 0 embedded image placements and 67 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=221|View original page]]

### PDF page 222 · printed page 197 · b01

````text
	
197
Sampling rollouts
````

### PDF page 222 · printed page 197 · b02

````text
it with @inference_mode, which disables several PyTorch features for efficiency. Since 
we will later perform a backward pass, @inference_mode makes the function incompat­
ible with our training setup. (Here, “backward pass” refers to the step where PyTorch 
computes gradients from the loss so that the optimizer can update the model weights.) 
Instead, we need the @torch.no_grad decorator, which disables gradient tracking 
during the forward pass without switching PyTorch into inference-only mode.
````

### PDF page 222 · printed page 197 · b03

````text
Let’s rewrite the function in a more compact form and call it sample_response. 
This function will generate the same text as generate_text_stream_concat_flex(..., 
````

### PDF page 222 · printed page 197 · b04

````text
­generate_func=generate_text_top_p_stream_cache). We can verify this by observing 
that, with the same random_seed, temperature, and top_p settings, both functions pro­
duce identical responses.
````

### PDF page 222 · printed page 197 · b05

````text
Listing 6.4  Defining the rollout generation function
````

### PDF page 222 · printed page 197 · b06

````text
Cache past keys and values 
for efficient generation as 
introduced in chapter 2.
````

### PDF page 222 · printed page 197 · b07

````text
Apply temperature 
scaling from chapter 4.
````

### PDF page 222 · printed page 197 · b08

````text
Apply top-p filter 
from chapter 4.
````

### PDF page 222 · printed page 197 · b09

````text
from reasoning_from_scratch.qwen3 import KVCache
from reasoning_from_scratch.ch04 import top_p_filter
 
 
@torch.no_grad()
def sample_response(
    model,
    tokenizer,
    prompt,
    device,
    max_new_tokens=512,
    temperature=0.8,
    top_p=0.9,
):
    input_ids = torch.tensor(
        tokenizer.encode(prompt),
        device=device
        )
 
    cache = KVCache(n_layers=model.cfg["n_layers"])  
    model.reset_kv_cache()
    logits = model(input_ids.unsqueeze(0), cache=cache)[:, -1]
 
    generated = []
    for _ in range(max_new_tokens):
        if temperature and temperature != 1.0:  
            logits = logits / temperature
 
        probas = torch.softmax(logits, dim=-1)
        probas = top_p_filter(probas, top_p)  
        next_token = torch.multinomial(
            probas.cpu(), num_samples=1
        ).to(device)
 
        token_id = next_token.item()
        generated.append(token_id)
 
        if (
            tokenizer.eos_token_id is not None
            and token_id == tokenizer.eos_token_id
````

### PDF page 222 · printed page 197 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=222|View original page]]

### PDF page 223 · printed page 198 · b01

````text
198
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 223 · printed page 198 · b02

````text
        ):
            break
 
        logits = model(next_token, cache=cache)[:, -1]
 
    full_token_ids = torch.cat(
        [input_ids,
         torch.tensor(generated, device=device, dtype=input_ids.dtype),]
    )
    return full_token_ids, input_ids.numel(), tokenizer.decode(generated)
````

### PDF page 223 · printed page 198 · b03

````text
Note that the function now also returns the token IDs of the prompt plus answer 
tokens, the number of tokens (input_ids.numel()), and the answer text (tokenizer
````

### PDF page 223 · printed page 198 · b04

````text
.decode(generated)). Returning these will allow us to simplify several downstream 
functions later on.
````

### PDF page 223 · printed page 198 · b05

````text
Otherwise, there is nothing new here. The code is simply a leaner version of what 
we developed previously; it combines the generate_text_basic_stream_cache function 
from chapter 2 directly with temperature and top-p sampling from chapter 4.
````

### PDF page 223 · printed page 198 · b06

````text
Next, we’ll call the function on an example prompt, similar to listing 6.2.
````

### PDF page 223 · printed page 198 · b07

````text
Listing 6.5  Generating rollouts with temperature scaling and top-p sampling
````

### PDF page 223 · printed page 198 · b08

````text
torch.manual_seed(0)
 
raw_prompt = (
    "Half the value of $3x-9$ is $x+37$. "
    "What is the value of $x$?"
)
prompt = render_prompt(raw_prompt)
 
token_ids, prompt_len, answer_text = sample_response(
            model=model,
            tokenizer=tokenizer,
            prompt=prompt,
            device=device,
            max_new_tokens=512,
            temperature=0.9,
            top_p=0.9,
        )
 
print(answer_text)
````

### PDF page 223 · printed page 198 · b09

````text
Previously, the generate_text_stream_concat_flex sampling function returned 
````

### PDF page 223 · printed page 198 · b10

````text
" \boxed{58}". Now the sample_response function explicitly includes the end-of-­
sequence token in its response: " \boxed{58}<|endoftext|>". Including this <|end­
````

### PDF page 223 · printed page 198 · b11

````text
oftext|> token is not strictly necessary, but it prevents the model from unlearning how 
to generate end-of-sequence tokens during very long training runs.
````

### PDF page 223 · printed page 198 · b12

````text
We could call sample_response multiple times to generate different rollouts, and we 
will do this later when implementing the full training loop. To keep this GRPO walk-
through example simple and make it easier to follow the step-by-step GRPO outline 
````

### PDF page 223 · printed page 198 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=223|View original page]]

### PDF page 224 · printed page 199 · b01

````text
	
199
Calculating rewards
````

### PDF page 224 · printed page 199 · b02

````text
in figure 6.13, we’ll instead assume that the model produced the following four short 
responses:
````

### PDF page 224 · printed page 199 · b03

````text
rollouts = [
    r"\boxed{83}",
    r"The correct answer is \boxed{83}",
    r"The final answer is 83",
    r"We get \boxed{38}",
]
````

### PDF page 224 · printed page 199 · b04

````text
6.6	
Calculating rewards
````

### PDF page 224 · printed page 199 · b05

````text
The second stage of the GRPO procedure involves computing rewards for each roll­
out, as shown in figure 6.14.
````

### PDF page 224 · printed page 199 · b06

````text
Prompt
````

### PDF page 224 · printed page 199 · b07

````text
“Half the value of 3x - 9
````

### PDF page 224 · printed page 199 · b08

````text
1
````

### PDF page 224 · printed page 199 · b09

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 224 · printed page 199 · b10

````text
In this second GRPO stage, we
calculate the rewards based on the
answer correctness and \boxed{}
format requirements.
````

### PDF page 224 · printed page 199 · b11

````text
result in \boxed{}”
````

### PDF page 224 · printed page 199 · b12

````text
LLM to train
````

### PDF page 224 · printed page 199 · b13

````text
2
3
4
````

### PDF page 224 · printed page 199 · b14

````text
4
````

### PDF page 224 · printed page 199 · b15

````text
Logprobs
````

### PDF page 224 · printed page 199 · b16

````text
Advantages
````

### PDF page 224 · printed page 199 · b17

````text
Rewards
````

### PDF page 224 · printed page 199 · b18

````text
0.8659
````

### PDF page 224 · printed page 199 · b19

````text
1.0
````

### PDF page 224 · printed page 199 · b20

````text
-7.9243
````

### PDF page 224 · printed page 199 · b21

````text
“\boxed{83}”
````

### PDF page 224 · printed page 199 · b22

````text
0.8659
````

### PDF page 224 · printed page 199 · b23

````text
1.0
````

### PDF page 224 · printed page 199 · b24

````text
-20.1546
````

### PDF page 224 · printed page 199 · b25

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 224 · printed page 199 · b26

````text
“…The final answer
````

### PDF page 224 · printed page 199 · b27

````text
-0.8659
````

### PDF page 224 · printed page 199 · b28

````text
0.0
````

### PDF page 224 · printed page 199 · b29

````text
-16.6130
````

### PDF page 224 · printed page 199 · b30

````text
is 83”
````

### PDF page 224 · printed page 199 · b31

````text
-0.8659
````

### PDF page 224 · printed page 199 · b32

````text
0.0
````

### PDF page 224 · printed page 199 · b33

````text
-23.3677
````

### PDF page 224 · printed page 199 · b34

````text
“…We get
\boxed{38}”
````

### PDF page 224 · printed page 199 · b35

````text
Rollouts
````

### PDF page 224 · printed page 199 · b36

````text
6
````

### PDF page 224 · printed page 199 · b37

````text
-2.5764
````

### PDF page 224 · printed page 199 · b38

````text
Policy gradient loss
````

### PDF page 224 · printed page 199 · b39

````text
5
````

### PDF page 224 · printed page 199 · b40

````text
Calculate the loss
gradient and update
the model weights.
````

### PDF page 224 · printed page 199 · b41

````text
Figure 6.14  The second stage in the GRPO pipeline computes the rewards for each rollout that the LLM 
generated in the first stage.
````

### PDF page 224 · printed page 199 · visual evidence

Page inventory records 0 embedded image placements and 77 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=224|View original page]]

### PDF page 225 · printed page 200 · b01

````text
200
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 225 · printed page 200 · b02

````text
The rewards are computed using the math verifier from chapter 3, and they’re primar­
ily based on answer correctness. By setting fallback=None in the reward_rlvr function 
in the following listing, we also include an implicit format constraint. For instance, an 
answer only receives a reward of 1.0 if it is both correct and expressed in the required 
````

### PDF page 225 · printed page 200 · b03

````text
\boxed{} format.
````

### PDF page 225 · printed page 200 · b04

````text
Listing 6.6  Implementing the reward function
````

### PDF page 225 · printed page 200 · b05

````text
fallback=None requires 
\boxed{} format to return 
an extracted answer.
````

### PDF page 225 · printed page 200 · b06

````text
from reasoning_from_scratch.ch03 import (
    extract_final_candidate, grade_answer
)
 
def reward_rlvr(answer_text, ground_truth):
    extracted = extract_final_candidate(
        answer_text, fallback=None  
    )
    if not extracted:
        return 0.0
    correct = grade_answer(extracted, ground_truth)
    return float(correct)
````

### PDF page 225 · printed page 200 · b07

````text
Since the model receives a nonzero reward only if it answers correctly and writes the 
final answer in the \boxed{} format, we encourage it to learn to produce correct and 
properly formatted answers.
````

### PDF page 225 · printed page 200 · b08

````text
Let’s give the reward_rlvr function a try and apply it to the rollouts.
````

### PDF page 225 · printed page 200 · b09

````text
Listing 6.7  Applying the reward function to all rollouts
````

### PDF page 225 · printed page 200 · b10

````text
rollout_rewards = []
 
for answer in rollouts:
    reward = reward_rlvr(answer_text=answer, ground_truth="83")
    print(f"Answer: {answer!r}")
    print(f"Reward: {reward}\n")
    rollout_rewards.append(reward)
````

### PDF page 225 · printed page 200 · b11

````text
The resulting outputs are as follows:
````

### PDF page 225 · printed page 200 · b12

````text
Answer: '\\boxed{83}'
Reward: 1.0
 
Answer: 'The correct answer is \\boxed{83}'
Reward: 1.0
 
Answer: 'The final answer is 83'
Reward: 0.0
 
Answer: 'We get \\boxed{38}'
Reward: 0.0
````

### PDF page 225 · printed page 200 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=225|View original page]]

### PDF page 226 · printed page 201 · b01

````text
	
201
Preparing learning signals from rollouts via advantages
````

### PDF page 226 · printed page 201 · b02

````text
As you can see, the reward function works as intended and only provides a reward of 
````

### PDF page 226 · printed page 201 · b03

````text
1.0 if the answer contains the correct result (83) and uses the \boxed{} format.
Note that the DeepSeek-R1 team also tried to use process reward models to score 
intermediate solution steps during training. These attempts were unsuccessful, and the 
researchers concluded that it is better to train only on final-answer correctness rewards, 
without intermediate rewards.
````

### PDF page 226 · printed page 201 · b04

````text
Exercise 6.1: Adding format-aware reward shaping
````

### PDF page 226 · printed page 201 · b05

````text
Extend the reward_rlvr function from this chapter so that it assigns partial credit 
based on output format. Specifically, modify the reward function so that it returns 1.0 
if the model produces the correct answer in the required \boxed{} format, 0.5 if the 
answer is correct but not boxed, and 0.0 otherwise.
````

### PDF page 226 · printed page 201 · b06

````text
6.7	
Preparing learning signals from rollouts via advantages
````

### PDF page 226 · printed page 201 · b07

````text
We’ll now move on from rewards to the so-called advantages, as shown in figure 6.15. 
While rewards tell us how well each individual rollout performed, advantages capture 
how a rollout performed relative to other rollouts generated for the same prompt.
````

### PDF page 226 · printed page 201 · b08

````text
The advantage values shown in figure 6.15 are computed by a simple formula:
````

### PDF page 226 · printed page 201 · b09

````text
Here
````

### PDF page 226 · printed page 201 · b10

````text
¡ 𝑟𝑖 denotes the reward of the i-th rollout.
````

### PDF page 226 · printed page 201 · b11

````text
¡ 𝜇𝑟 is the mean reward across the group of rollouts.
````

### PDF page 226 · printed page 201 · b12

````text
¡ σ𝑟 is the corresponding standard deviation.
````

### PDF page 226 · printed page 201 · b13

````text
In code, we can implement the advantage calculation as follows.
````

### PDF page 226 · printed page 201 · b14

````text
¡ ϵ is a small constant added for numerical stability to avoid division-by-zero errors.
````

### PDF page 226 · printed page 201 · b15

````text
Listing 6.8  Calculating advantages
````

### PDF page 226 · printed page 201 · b16

````text
rewards = torch.tensor(rollout_rewards, device=device)
advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-4)
print(rewards)
print(advantages)
````

### PDF page 226 · printed page 201 · b17

````text
The rewards, which we computed in the previous section, are [1., 1., 0., 0.], and 
the corresponding advantages are [0.8659, 0.8659, -0.8659, -0.8659]. These advan­
tage values capture which responses performed better than average and which per­
formed worse than average within the group.
````

### PDF page 226 · printed page 201 · visual evidence

Page inventory records 0 embedded image placements and 25 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=226|View original page]]

### PDF page 227 · printed page 202 · b01

````text
202
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 227 · printed page 202 · b02

````text
Prompt
````

### PDF page 227 · printed page 202 · b03

````text
“Half the value of 3x - 9
````

### PDF page 227 · printed page 202 · b04

````text
1
````

### PDF page 227 · printed page 202 · b05

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 227 · printed page 202 · b06

````text
In this third GRPO stage,
we calculate the advantages
based on the rewards.
````

### PDF page 227 · printed page 202 · b07

````text
result in \boxed{}”
````

### PDF page 227 · printed page 202 · b08

````text
LLM to train
````

### PDF page 227 · printed page 202 · b09

````text
2
3
4
````

### PDF page 227 · printed page 202 · b10

````text
4
````

### PDF page 227 · printed page 202 · b11

````text
Logprobs
````

### PDF page 227 · printed page 202 · b12

````text
Advantages
````

### PDF page 227 · printed page 202 · b13

````text
Rewards
````

### PDF page 227 · printed page 202 · b14

````text
1.0
````

### PDF page 227 · printed page 202 · b15

````text
-7.9243
````

### PDF page 227 · printed page 202 · b16

````text
“\boxed{83}”
````

### PDF page 227 · printed page 202 · b17

````text
0.8659
````

### PDF page 227 · printed page 202 · b18

````text
0.8659
````

### PDF page 227 · printed page 202 · b19

````text
1.0
````

### PDF page 227 · printed page 202 · b20

````text
-20.1546
````

### PDF page 227 · printed page 202 · b21

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 227 · printed page 202 · b22

````text
“…The final answer
````

### PDF page 227 · printed page 202 · b23

````text
-0.8659
````

### PDF page 227 · printed page 202 · b24

````text
0.0
````

### PDF page 227 · printed page 202 · b25

````text
-16.6130
````

### PDF page 227 · printed page 202 · b26

````text
is 83”
````

### PDF page 227 · printed page 202 · b27

````text
-0.8659
````

### PDF page 227 · printed page 202 · b28

````text
0.0
````

### PDF page 227 · printed page 202 · b29

````text
-23.3677
````

### PDF page 227 · printed page 202 · b30

````text
“…We get
\boxed{38}”
````

### PDF page 227 · printed page 202 · b31

````text
Rollouts
````

### PDF page 227 · printed page 202 · b32

````text
6
````

### PDF page 227 · printed page 202 · b33

````text
-2.5764
````

### PDF page 227 · printed page 202 · b34

````text
Policy gradient loss
````

### PDF page 227 · printed page 202 · b35

````text
5
````

### PDF page 227 · printed page 202 · b36

````text
Calculate the loss
gradient and update
the model weights.
````

### PDF page 227 · printed page 202 · b37

````text
Figure 6.15  The third GRPO stage computes the advantage values from the correctness rewards for the 
answers (rollouts).
````

### PDF page 227 · printed page 202 · b38

````text
NOTE  The “GR” (group relative) in GRPO refers to the fact that GRPO gen­
erates multiple answers (rollouts) per prompt and compares them relative to 
each other to construct a learning signal.
````

### PDF page 227 · printed page 202 · b39

````text
You might still wonder what the point of converting rewards into advantages is. At 
a practical level, the advantage values directly scale the gradients during the policy 
update. If the advantage is positive, the gradient increases the likelihood of the actions 
that produced that rollout. If it is negative, the gradient decreases their likelihood. 
Rollouts with advantages close to zero contribute very little.
````

### PDF page 227 · printed page 202 · visual evidence

Page inventory records 0 embedded image placements and 85 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=227|View original page]]

### PDF page 228 · printed page 203 · b01

````text
	
203
Scoring rollouts with sequence log probabilities
````

### PDF page 228 · printed page 203 · b02

````text
Exercise 6.2: Zero-advantage cases
Modify the rollout rewards so that all rollouts receive the same reward (for example, 
force all rewards to 0.0 or all to 1.0). Run the advantage computation and verify that 
the resulting GRPO loss is zero. Why is this behavior desirable in Group Relative Pol­
icy Optimization?
````

### PDF page 228 · printed page 203 · b03

````text
6.8	
Scoring rollouts with sequence log probabilities
````

### PDF page 228 · printed page 203 · b04

````text
We calculated the rewards and then the advantages from them. Now we’ll take a sepa­
rate branch from the rollouts and compute their log probabilities (logprobs), as shown 
in figure 6.16. Logprobs measure how likely the model considers each generated token 
to be under its current parameters, as discussed in the previous chapter.
````

### PDF page 228 · printed page 203 · b05

````text
Prompt
````

### PDF page 228 · printed page 203 · b06

````text
“Half the value of 3x - 9
````

### PDF page 228 · printed page 203 · b07

````text
1
````

### PDF page 228 · printed page 203 · b08

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 228 · printed page 203 · b09

````text
result in \boxed{}”
````

### PDF page 228 · printed page 203 · b10

````text
In this fourth GRPO stage,
score the rollouts using log
probabilities (logprobs).
````

### PDF page 228 · printed page 203 · b11

````text
LLM to train
````

### PDF page 228 · printed page 203 · b12

````text
2
3
4
````

### PDF page 228 · printed page 203 · b13

````text
4
````

### PDF page 228 · printed page 203 · b14

````text
Logprobs
````

### PDF page 228 · printed page 203 · b15

````text
Advantages
````

### PDF page 228 · printed page 203 · b16

````text
Rewards
````

### PDF page 228 · printed page 203 · b17

````text
0.8659
````

### PDF page 228 · printed page 203 · b18

````text
1.0
````

### PDF page 228 · printed page 203 · b19

````text
“\boxed{83}”
````

### PDF page 228 · printed page 203 · b20

````text
-7.9243
````

### PDF page 228 · printed page 203 · b21

````text
0.8659
````

### PDF page 228 · printed page 203 · b22

````text
1.0
````

### PDF page 228 · printed page 203 · b23

````text
-20.1546
````

### PDF page 228 · printed page 203 · b24

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 228 · printed page 203 · b25

````text
“…The final answer
````

### PDF page 228 · printed page 203 · b26

````text
-0.8659
````

### PDF page 228 · printed page 203 · b27

````text
0.0
````

### PDF page 228 · printed page 203 · b28

````text
-16.6130
````

### PDF page 228 · printed page 203 · b29

````text
is 83”
````

### PDF page 228 · printed page 203 · b30

````text
-0.8659
````

### PDF page 228 · printed page 203 · b31

````text
0.0
````

### PDF page 228 · printed page 203 · b32

````text
-23.3677
````

### PDF page 228 · printed page 203 · b33

````text
“…We get
\boxed{38}”
````

### PDF page 228 · printed page 203 · b34

````text
Rollouts
````

### PDF page 228 · printed page 203 · b35

````text
6
````

### PDF page 228 · printed page 203 · b36

````text
-2.5764
````

### PDF page 228 · printed page 203 · b37

````text
Policy gradient loss
````

### PDF page 228 · printed page 203 · b38

````text
5
````

### PDF page 228 · printed page 203 · b39

````text
Calculate the loss gradient and 
update the model weights.
````

### PDF page 228 · printed page 203 · b40

````text
Figure 6.16  The fourth stage in the GRPO pipeline computes log probabilities for each rollout. It is 
related to the logprob scorer we developed in the previous chapter.
````

### PDF page 228 · printed page 203 · visual evidence

Page inventory records 0 embedded image placements and 95 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=228|View original page]]

### PDF page 229 · printed page 204 · b01

````text
204
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 229 · printed page 204 · b02

````text
As shown in figure 6.16, these logprobs, together with the advantages, form the core 
ingredients of the GRPO policy gradient loss, which we will implement later on.
````

### PDF page 229 · printed page 204 · b03

````text
In the previous chapter (listing 5.8), we implemented an avg_logprob_answer func­
tion that computes per-token logprobs for the model’s answer tokens. These values are 
obtained by evaluating the likelihood the model assigns to each generated token under 
its current parameters.
````

### PDF page 229 · printed page 204 · b04

````text
When averaged across the response, these values are often referred to as token-level 
logprobs and are commonly used for scoring LLM outputs. Averaging is preferred in 
this context because it provides length normalization, which makes the scores compara­
ble across responses of different lengths.
````

### PDF page 229 · printed page 204 · b05

````text
Mathematical definition of token-level log probabilities
````

### PDF page 229 · printed page 204 · b06

````text
Mathematically, the token-level logprobs we computed in the previous chapter can be 
written as
````

### PDF page 229 · printed page 204 · b07

````text
Here
````

### PDF page 229 · printed page 204 · b08

````text
¡ 𝑦1, 𝑦2, ..., 𝑦𝑇 denote the tokens in the generated response of length T.
¡ 𝑦<t represents all previously generated tokens.
¡ x is the input prompt.
¡ W denotes the model’s weight parameters.
````

### PDF page 229 · printed page 204 · b09

````text
This expression is mathematically identical to the one used in the previous chapter; 
we simply switch from x to y to distinguish the generated output tokens from the input 
prompt.
````

### PDF page 229 · printed page 204 · b10

````text
The avg_logprob_answer function from listing 5.8 is repeated and used here to com­
pute the logprobs for the previous prompt and answer_text for illustration.
````

### PDF page 229 · printed page 204 · b11

````text
Listing 6.9  Computing token-level log probabilities (similar to chapter 5)
````

### PDF page 229 · printed page 204 · b12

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

### PDF page 229 · printed page 204 · visual evidence

Page inventory records 0 embedded image placements and 32 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=229|View original page]]

### PDF page 230 · printed page 205 · b01

````text
	
205
Scoring rollouts with sequence log probabilities
````

### PDF page 230 · printed page 205 · b02

````text
    t_idx = torch.arange(start, end, device=device)
    next_tokens = full_ids[start + 1 : end + 1]
    next_token_logps = logprobs[t_idx, next_tokens]
 
    return torch.mean(next_token_logps).item()
 
 
avg_logprob_val = avg_logprob_answer(
                   model, tokenizer, 
                   prompt=prompt,
                   answer=answer_text,
                   device=device) 
print(avg_logprob_val)
````

### PDF page 230 · printed page 205 · b03

````text
This returns -0.061279296875.
````

### PDF page 230 · printed page 205 · b04

````text
In GRPO, we do not use averaged token-level logprobs. Instead, we work with 
sequence-level logprobs. That’s because GRPO assigns a single reward and advantage 
to each rollout, which applies to the entire generated response. Intuitively, logprob 
should reflect how likely the model was to generate the whole sequence, not an average 
per token.
````

### PDF page 230 · printed page 205 · b05

````text
We compute sequence-level logprobs by summing the logprobs of all generated 
tokens. (This sum corresponds to the log likelihood of producing the full response 
under the current model parameters.) In contrast, averaging token-level logprobs nor­
malizes by sequence length. While this normalization is useful for scoring and compar­
ing responses of different lengths, it would unintentionally rescale the learning signal 
in policy optimization and cause longer and shorter responses to contribute unevenly 
to the update. That kind of length-based rescaling is not part of the original GRPO 
formulation, which instead uses sequence-level logprobs for the whole rollout. We will 
revisit token-level logprobs in the next chapter when improving the algorithm. 
````

### PDF page 230 · printed page 205 · b06

````text
We can convert the token-level, length-normalized score into a sequence-level log­
prob by dropping the averaging step and replacing torch.mean(next_token_logps) 
with torch.sum(next_token_logps) in the code in listing 6.9.
````

### PDF page 230 · printed page 205 · b07

````text
The same result can also be obtained by multiplying the averaged logprob by the 
number of answer tokens, as long as the token count matches exactly:
````

### PDF page 230 · printed page 205 · b08

````text
sequence_logprob_val = avg_logprob_val * (
    len(tokenizer.encode(answer_text))
)
print(sequence_logprob_val)
````

### PDF page 230 · printed page 205 · b09

````text
This now returns -16.239013671875.
````

### PDF page 230 · printed page 205 · b10

````text
These sequence-level logprobs scale linearly with the sequence length T, which 
means that longer responses generally receive more negative logprob values. As a 
result, for two equally good answers, the optimization implicitly favors the shorter one, 
since it is cheaper in terms of likelihood. Summed logprobs therefore encourage the 
model to stop earlier unless producing a longer response is justified by a higher reward.
````

### PDF page 231 · printed page 206 · b01

````text
206
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 231 · printed page 206 · b02

````text
So, as mentioned before, we can replace torch.mean with torch.sum in the function 
to obtain sequence-level logprobs. Because we ran the function in inference mode in 
the previous chapter using the @torch.inference_mode() decorator, we need to rede­
fine it without the decorator so that PyTorch can track gradients.
````

### PDF page 231 · printed page 206 · b03

````text
In addition, because sample_response from listing 6.4 already returns the token_ids 
and prompt_len, we can simplify the implementation by dropping the explicit tokeniza­
tion step and the construction of full_ids.
````

### PDF page 231 · printed page 206 · b04

````text
Listing 6.10  Computing sequence-level log probabilities
````

### PDF page 231 · printed page 206 · b05

````text
Positions whose next-token 
probabilities we want to predict
````

### PDF page 231 · printed page 206 · b06

````text
Sum log probabilities 
over the answer tokens.
````

### PDF page 231 · printed page 206 · b07

````text
def sequence_logprob_draft(model, token_ids, prompt_len):
    logits = model(token_ids.unsqueeze(0)).squeeze(0).float()
    logprobs = torch.log_softmax(logits, dim=-1)
 
    start = prompt_len - 1         
    end = token_ids.shape[0] - 1   
 
    t_idx = torch.arange(start, end, device=token_ids.device)
    next_tokens = token_ids[start + 1 : end + 1]
    next_token_logps = logprobs[t_idx, next_tokens]
 
    return torch.sum(next_token_logps) 
 
print(sequence_logprob_draft(model, token_ids, prompt_len))
````

### PDF page 231 · printed page 206 · b08

````text
This produces the following output:
````

### PDF page 231 · printed page 206 · b09

````text
tensor(-16.2998, grad_fn=<SumBackward0>)
````

### PDF page 231 · printed page 206 · b10

````text
The result is similar to the -16.2421875 we got earlier (the difference is due to floating-­
point behavior and rounding).
````

### PDF page 231 · printed page 206 · b11

````text
PyTorch internally builds a computation graph that records each differentiable 
operation applied to a tensor. The SumBackward0 entry shows that the summation of 
token log probabilities is part of this graph, which means gradients can propagate back 
through the sequence-level log probability to the model parameters.
````

### PDF page 231 · printed page 206 · b12

````text
This is exactly what we’ll need for policy optimization later, when we implement 
the training loop to update the model weights via a backward pass. The backward pass 
applies the backpropagation algorithm, which is the standard method used in deep 
learning to compute gradients and update neural network weights.
````

### PDF page 231 · printed page 206 · b13

````text
PyTorch computation graphs, gradients, and backpropagation
````

### PDF page 231 · printed page 206 · b14

````text
As the model produces an output, PyTorch records each mathematical operation that 
leads from the model parameters to that output. This record is called the computa­
tion graph. When we later run the backward pass, PyTorch uses this graph to perform 
backpropagation; that is, it computes gradients that describe how changes to the 
````

### PDF page 231 · printed page 206 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=231|View original page]]

### PDF page 232 · printed page 207 · b01

````text
	
207
Scoring rollouts with sequence log probabilities
````

### PDF page 232 · printed page 207 · b02

````text
model’s parameters would affect the final result. If an operation is part of this graph, 
PyTorch can compute gradients through it during training.
````

### PDF page 232 · printed page 207 · b03

````text
Understanding PyTorch’s computation graphs is not required for this chapter, but you 
can learn more, if you’re interested, in my tutorial at https://sebastianraschka.com/
teaching/pytorch-1h/#3-seeing-models-as-computation-graphs.
````

### PDF page 232 · printed page 207 · b04

````text
This draft implementation works, but we can simplify it a bit and make it more efficient 
for GPUs. In particular, we can avoid explicitly constructing index ranges and instead 
use torch.gather to directly select the logprob corresponding to the generated tokens. 
The following listing shows a more compact, optimized version of the same computa­
tion that produces identical results while being easier to read and faster to execute.
````

### PDF page 232 · printed page 207 · b05

````text
Listing 6.11  Optimized sequence-level log probabilities code
````

### PDF page 232 · printed page 207 · b06

````text
def sequence_logprob(model, token_ids, prompt_len):
    logits = model(token_ids.unsqueeze(0)).squeeze(0).float()
    logprobs = torch.log_softmax(logits, dim=-1)
    selected = logprobs[:-1].gather(
        1, token_ids[1:].unsqueeze(-1)
    ).squeeze(-1)
    return torch.sum(selected[prompt_len - 1:])
 
print(sequence_logprob(model, token_ids, prompt_len))
````

### PDF page 232 · printed page 207 · b07

````text
Like the previous code, this returns tensor(-16.2998, grad_fn=<SumBackward0>).
````

### PDF page 232 · printed page 207 · b08

````text
TIP  We could compute these logprobs directly in the sample_response func­
tion, which would improve efficiency by avoiding calling model(...) twice, in 
both the sample_response and sequence_logprob functions.
````

### PDF page 232 · printed page 207 · b09

````text
Finally, with our robust and efficient sequence-level logprob function in place, we can 
calculate the respective logprobs of the four different rollouts.
````

### PDF page 232 · printed page 207 · b10

````text
Listing 6.12  Computing sequence-level log probabilities of all rollouts
````

### PDF page 232 · printed page 207 · b11

````text
rollouts = [
    r"\boxed{83}",
    r"The correct answer is \boxed{83}",
    r"The final answer is 83",
    r"We get \boxed{38}",
]
 
rollout_logps = []
 
for text in rollouts:
    token_ids = tokenizer.encode(prompt + " " + text)
    logprob = sequence_logprob(
````

### PDF page 232 · printed page 207 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=232|View original page]]

### PDF page 233 · printed page 208 · b01

````text
208
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 233 · printed page 208 · b02

````text
        model=model,
        token_ids=torch.tensor(token_ids, device=device),
        prompt_len=prompt_len,
    )
 
    print(f"Answer:  {text}")
    print(f"Logprob: {logprob.item():.4f}\n")
 
    rollout_logps.append(logprob)
````

### PDF page 233 · printed page 208 · b03

````text
This prints the following:
````

### PDF page 233 · printed page 208 · b04

````text
Answer:  \boxed{83}
Logprob: -7.9243
 
Answer:  The correct answer is \boxed{83}
Logprob: -20.1546
 
Answer:  The final answer is 83
Logprob: -16.6130
 
Answer:  We get \boxed{38}
Logprob: -23.3677
````

### PDF page 233 · printed page 208 · b05

````text
As you can see, shorter and more concise answers receive higher (less negative) 
sequence-level logprobs than longer or more verbose responses. The exception is the 
last answer, which receives the lowest score. Note that this is the only answer that con­
tains the incorrect numerical answer value (38 instead of 83), so this also makes intui­
tive sense.
````

### PDF page 233 · printed page 208 · b06

````text
Overall, this illustrates how summed logprobs naturally favor concise outputs, which 
is consistent with their role in GRPO when rewards and advantages are applied at the 
sequence level.
````

### PDF page 233 · printed page 208 · b07

````text
6.9	
From advantages to policy updates via the GRPO loss
````

### PDF page 233 · printed page 208 · b08

````text
We’ll now implement the fifth stage of the GRPO pipeline, where the previously com­
puted advantages and logprobs are combined into a policy gradient loss. We’ll imple­
ment the subsequent weight update (stage 6) later as part of the training loop, as 
shown in figure 6.17.
````

### PDF page 233 · printed page 208 · b09

````text
First, we’ll convert the list of rollout logprobs from the previous section into a 
PyTorch tensor. Then, we’ll compute the policy gradient loss by multiplying each roll­
out’s sequence-level logprob by its corresponding advantage, taking the mean across 
rollouts, and applying a negative sign. Because PyTorch optimizers are defined to min­
imize a loss, objectives that are naturally written as maximization problems must be 
sign-flipped.
````

### PDF page 233 · printed page 208 · b10

````text
Listing 6.13  Computing the policy gradient loss
````

### PDF page 233 · printed page 208 · b11

````text
logps = torch.stack(rollout_logps)
pg_loss =-(advantages.detach() * logps).mean()
````

### PDF page 233 · printed page 208 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=233|View original page]]

### PDF page 234 · printed page 209 · b01

````text
	
209
From advantages to policy updates via the GRPO loss
````

### PDF page 234 · printed page 209 · b02

````text
print(logps)
print(pg_loss)
````

### PDF page 234 · printed page 209 · b03

````text
Prompt
````

### PDF page 234 · printed page 209 · b04

````text
“Half the value of 3x - 9
````

### PDF page 234 · printed page 209 · b05

````text
1
````

### PDF page 234 · printed page 209 · b06

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 234 · printed page 209 · b07

````text
result in \boxed{}”
````

### PDF page 234 · printed page 209 · b08

````text
LLM to train
````

### PDF page 234 · printed page 209 · b09

````text
2
3
4
````

### PDF page 234 · printed page 209 · b10

````text
4
````

### PDF page 234 · printed page 209 · b11

````text
Logprobs
````

### PDF page 234 · printed page 209 · b12

````text
Advantages
````

### PDF page 234 · printed page 209 · b13

````text
Rewards
````

### PDF page 234 · printed page 209 · b14

````text
1.0
````

### PDF page 234 · printed page 209 · b15

````text
-7.9243
````

### PDF page 234 · printed page 209 · b16

````text
“\boxed{83}”
````

### PDF page 234 · printed page 209 · b17

````text
0.8659
````

### PDF page 234 · printed page 209 · b18

````text
0.8659
````

### PDF page 234 · printed page 209 · b19

````text
1.0
````

### PDF page 234 · printed page 209 · b20

````text
-20.1546
````

### PDF page 234 · printed page 209 · b21

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 234 · printed page 209 · b22

````text
“…The final answer
````

### PDF page 234 · printed page 209 · b23

````text
-0.8659
````

### PDF page 234 · printed page 209 · b24

````text
0.0
````

### PDF page 234 · printed page 209 · b25

````text
-16.6130
````

### PDF page 234 · printed page 209 · b26

````text
is 83”
````

### PDF page 234 · printed page 209 · b27

````text
-0.8659
````

### PDF page 234 · printed page 209 · b28

````text
0.0
````

### PDF page 234 · printed page 209 · b29

````text
-23.3677
````

### PDF page 234 · printed page 209 · b30

````text
“…We get
\boxed{38}”
````

### PDF page 234 · printed page 209 · b31

````text
Rollouts
````

### PDF page 234 · printed page 209 · b32

````text
6
````

### PDF page 234 · printed page 209 · b33

````text
-2.5764
````

### PDF page 234 · printed page 209 · b34

````text
Policy gradient loss
````

### PDF page 234 · printed page 209 · b35

````text
5
````

### PDF page 234 · printed page 209 · b36

````text
In this fifth and last GRPO stage,
we calculate the policy gradient loss
from the advantages and logprobs.
````

### PDF page 234 · printed page 209 · b37

````text
Calculate the loss
gradient and update
the model weights.
````

### PDF page 234 · printed page 209 · b38

````text
Figure 6.17  The fifth stage in the GRPO pipeline computes the policy gradient loss that we’ll use to 
update the model. Stage 6, the model weight update, will be implemented later as part of the training 
loop.
````

### PDF page 234 · printed page 209 · b39

````text
This prints the following for the logprobs:
````

### PDF page 234 · printed page 209 · b40

````text
tensor([
-7.9243, -20.1546, -16.6130, -23.3677],
grad_fn=<StackBackward0>)
````

### PDF page 234 · printed page 209 · visual evidence

Page inventory records 0 embedded image placements and 101 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=234|View original page]]

### PDF page 235 · printed page 210 · b01

````text
210
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 235 · printed page 210 · b02

````text
The resulting policy gradient loss value is as follows:
````

### PDF page 235 · printed page 210 · b03

````text
tensor(-2.5764, grad_fn=<NegBackward0>)
````

### PDF page 235 · printed page 210 · b04

````text
Note that we use .detach() on the advantages because they are treated as fixed learning 
signals during the policy update. This prevents gradients from flowing back through 
the advantage computation, ensuring that only the model parameters influencing the 
logprobs are updated.
````

### PDF page 235 · printed page 210 · b05

````text
In policy gradient methods, we want to maximize the advantage-weighted logprob 
of the rollouts, since higher log probabilities for high-advantage rollouts improve the 
policy. By multiplying this objective by −1, we convert the maximization problem into 
an equivalent minimization problem. Minimizing the negative objective produces the 
exact same parameter updates as maximizing the original one, while remaining com­
patible with PyTorch’s optimizer implementations.
````

### PDF page 235 · printed page 210 · b06

````text
Maximization vs. minimization
````

### PDF page 235 · printed page 210 · b07

````text
To illustrate sign flipping with a concrete example, suppose the objective we want to 
maximize is the simple scalar value 𝑓(𝑥) = 3.
````

### PDF page 235 · printed page 210 · b08

````text
Under the maximization view, a larger value is better, so 3 is preferable to 2. PyTorch 
optimizers minimize, so they would try to reduce this value, which is the opposite of 
what we want.
````

### PDF page 235 · printed page 210 · b09

````text
Now, suppose we flip the sign and define the loss as 𝐿(𝑥) = –𝑓(𝑥) = –3. Minimizing 𝐿(𝑥) 
is now equivalent to maximizing 𝑓(𝑥). For instance, if 𝐿(𝑥) decreases from −2 to −3, 
𝑓(𝑥) increases from 2 to 3.
````

### PDF page 235 · printed page 210 · b10

````text
Mathematical definition of the policy gradient loss
````

### PDF page 235 · printed page 210 · b11

````text
If you find it easier to follow the computations via mathematical notation, the policy 
gradient loss used in GRPO can be written as follows:
````

### PDF page 235 · printed page 210 · b12

````text
Here,
````

### PDF page 235 · printed page 210 · b13

````text
¡ N denotes the number of rollouts.
¡ 𝑦𝑡
````

### PDF page 235 · printed page 210 · b14

````text
(𝑖), …, 𝑦𝑇ᵢ
````

### PDF page 235 · printed page 210 · b15

````text
(𝑖) are the tokens of the i-th generated response of length 𝑇𝑖.
¡ 𝑦<𝑡
````

### PDF page 235 · printed page 210 · b16

````text
(𝑖) represents all previously generated tokens in that response.
¡ 𝑥(𝑖) is the corresponding input prompt.
¡ 𝐴𝑖 is the advantage of the full rollout.
The inner sum computes the sequence-level log probability of a rollout, while the 
outer average computes the advantage-weighted log probabilities across rollouts.
````

### PDF page 235 · printed page 210 · visual evidence

Page inventory records 0 embedded image placements and 58 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=235|View original page]]

### PDF page 236 · printed page 211 · b01

````text
	
211
Putting everything together in a single GRPO function
````

### PDF page 236 · printed page 211 · b02

````text
6.10	 Putting everything together in a single GRPO function
````

### PDF page 236 · printed page 211 · b03

````text
We have now completed the most challenging parts of this chapter and walked through 
each GRPO stage in isolation. Next, we’ll combine the five GRPO stages shown in fig­
ure 6.18 into a single compute_grpo_loss function, which we’ll later use as part of the 
full training loop. (Note that the term “stage” here refers to a conceptual component 
of the GRPO loss computation, based on how we stepped through the GRPO algo­
rithm; it’s not a training step in the outer optimization loop.)
````

### PDF page 236 · printed page 211 · b04

````text
Prompt
````

### PDF page 236 · printed page 211 · b05

````text
“Half the value of 3x - 9
````

### PDF page 236 · printed page 211 · b06

````text
1
````

### PDF page 236 · printed page 211 · b07

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 236 · printed page 211 · b08

````text
result in \boxed{}”
````

### PDF page 236 · printed page 211 · b09

````text
LLM to train
````

### PDF page 236 · printed page 211 · b10

````text
2
3
4
````

### PDF page 236 · printed page 211 · b11

````text
4
````

### PDF page 236 · printed page 211 · b12

````text
Logprobs
````

### PDF page 236 · printed page 211 · b13

````text
Advantages
````

### PDF page 236 · printed page 211 · b14

````text
Rewards
````

### PDF page 236 · printed page 211 · b15

````text
0.8659
````

### PDF page 236 · printed page 211 · b16

````text
1.0
````

### PDF page 236 · printed page 211 · b17

````text
-7.9243
````

### PDF page 236 · printed page 211 · b18

````text
“\boxed{83}”
````

### PDF page 236 · printed page 211 · b19

````text
0.8659
````

### PDF page 236 · printed page 211 · b20

````text
1.0
````

### PDF page 236 · printed page 211 · b21

````text
-20.1546
````

### PDF page 236 · printed page 211 · b22

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 236 · printed page 211 · b23

````text
“…The final answer
````

### PDF page 236 · printed page 211 · b24

````text
-0.8659
````

### PDF page 236 · printed page 211 · b25

````text
0.0
````

### PDF page 236 · printed page 211 · b26

````text
-16.6130
````

### PDF page 236 · printed page 211 · b27

````text
is 83”
````

### PDF page 236 · printed page 211 · b28

````text
-0.8659
````

### PDF page 236 · printed page 211 · b29

````text
0.0
````

### PDF page 236 · printed page 211 · b30

````text
-23.3677
````

### PDF page 236 · printed page 211 · b31

````text
“…We get
\boxed{38}”
````

### PDF page 236 · printed page 211 · b32

````text
Rollouts
````

### PDF page 236 · printed page 211 · b33

````text
6
````

### PDF page 236 · printed page 211 · b34

````text
-2.5764
````

### PDF page 236 · printed page 211 · b35

````text
Policy gradient loss
````

### PDF page 236 · printed page 211 · b36

````text
5
````

### PDF page 236 · printed page 211 · b37

````text
In this section, we code stages 1–5 into a
single compute_grpo_loss function
that we can use for model training.
````

### PDF page 236 · printed page 211 · b38

````text
This sixth stage, which calculates the
loss gradient and updates model weights,
will be added directly in the PyTorch
training loop in the next section.
````

### PDF page 236 · printed page 211 · b39

````text
Figure 6.18  The complete GRPO workflow where (1) multiple rollouts are generated for a prompt, (2) 
they are assigned correctness rewards, (3) they are converted into group-relative advantages, and (4) 
they are combined with log probabilities to (5) compute the policy gradient loss. The loss gradients (6) 
will be computed and used to update the model in the next section.
````

### PDF page 236 · printed page 211 · visual evidence

Page inventory records 0 embedded image placements and 103 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=236|View original page]]

### PDF page 237 · printed page 212 · b01

````text
212
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 237 · printed page 212 · b02

````text
The compute_grpo_loss function, which combines all the stages from figure 6.18 that 
we discussed previously, is shown in the following listing.
````

### PDF page 237 · printed page 212 · b03

````text
Listing 6.14  Combining all the GRPO stages
````

### PDF page 237 · printed page 212 · b04

````text
Stage 1: Generate 
rollouts
````

### PDF page 237 · printed page 212 · b05

````text
Stage 2.1: Compute 
rewards
````

### PDF page 237 · printed page 212 · b06

````text
Stage 4.1: 
Compute 
logprobs
````

### PDF page 237 · printed page 212 · b07

````text
Stage 2.2: Collect 
all rewards
````

### PDF page 237 · printed page 212 · b08

````text
Stage 3: 
Compute 
advantages
````

### PDF page 237 · printed page 212 · b09

````text
Stage 4.2: Collect all logprobs
````

### PDF page 237 · printed page 212 · b10

````text
def compute_grpo_loss(
    model,
    tokenizer,
    example,
    device,
    num_rollouts=2,
    max_new_tokens=256,
    temperature=0.8,
    top_p=0.9,
):
    assert num_rollouts >= 2
    roll_logps, roll_rewards, samples = [], [], []
    prompt = render_prompt(example["problem"])
 
    was_training = model.training
    model.eval()
 
    for _ in range(num_rollouts):
        
        token_ids, prompt_len, text = sample_response(
            model=model,
            tokenizer=tokenizer,
            prompt=prompt,
            device=device,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            top_p=top_p,
        )
        
        reward = reward_rlvr(text, example["answer"])
        
        logp = sequence_logprob(model, token_ids, prompt_len)
 
        roll_logps.append(logp)
        roll_rewards.append(reward)
        samples.append(
            {
                "text": text,
                "reward": reward,
                "gen_len": token_ids.numel() - prompt_len,
            }
        )
 
    if was_training:
        model.train()
    
    rewards = torch.tensor(roll_rewards, device=device)
    
    advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-4)
    
    logps = torch.stack(roll_logps)
    
````

### PDF page 237 · printed page 212 · visual evidence

Page inventory records 0 embedded image placements and 13 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=237|View original page]]

### PDF page 238 · printed page 213 · b01

````text
	
213
Putting everything together in a single GRPO function
````

### PDF page 238 · printed page 213 · b02

````text
Stage 5: 
Compute policy 
gradient loss
````

### PDF page 238 · printed page 213 · b03

````text
    pg_loss = -(advantages.detach() * logps).mean()
    loss = pg_loss  # In the next chapter we add a KL term here
 
    return {
        "loss": loss.item(),
        "pg_loss": pg_loss.item(),
        "rewards": roll_rewards,
        "advantages": advantages.detach().cpu().tolist(),
        "samples": samples,
        "loss_tensor": loss,
    }
````

### PDF page 238 · printed page 213 · b04

````text
The compute_grpo_loss function is relatively self-explanatory because it follows the 
same stages we implemented manually in the previous sections. Note, though, that 
after stage 1, the code proceeds directly to stages 2 and 4 rather than stages 3 and 4. 
This is purely an implementation choice that simplifies the code structure by avoiding 
multiple nested for loops while preserving the same logical sequence of operations.
````

### PDF page 238 · printed page 213 · b05

````text
Also note that the pg_loss (policy gradient loss) is identical to the overall loss in our 
examples. I intentionally omitted the KL loss term here; we’ll add it in chapter 7 for 
completeness. As discussed earlier, GRPO is often reported to perform better on math 
problems when the KL loss term is omitted, which is why we are adopting this simplified 
objective here.
````

### PDF page 238 · printed page 213 · b06

````text
Next, let’s try the new compute_grpo_loss function on an example from the MATH 
training dataset to ensure that it works. We’ll only sample a small number of roll­
outs (num_rollouts=2) and generate a relatively small number of tokens (max_new_
````

### PDF page 238 · printed page 213 · b07

````text
tokens=256) for testing purposes. It may still take several seconds for the function to 
return the results.
````

### PDF page 238 · printed page 213 · b08

````text
Listing 6.15  Computing GRPO stages on a MATH training example
````

### PDF page 238 · printed page 213 · b09

````text
torch.manual_seed(123)
 
stats = compute_grpo_loss(
    model=model,
    tokenizer=tokenizer,
    example=math_train[4],
    device=device,
    num_rollouts=2,
    max_new_tokens=256,
    temperature=0.8,
    top_p=0.9
)
 
pprint(stats)
````

### PDF page 238 · printed page 213 · b10

````text
The output is as follows:
````

### PDF page 238 · printed page 213 · b11

````text
{'advantages': [0.0, 0.0],
 'loss': -0.0,
````

### PDF page 238 · printed page 213 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=238|View original page]]

### PDF page 239 · printed page 214 · b01

````text
214
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 239 · printed page 214 · b02

````text
 'loss_tensor': tensor(-0., grad_fn=<NegBackward0>),
 'pg_loss': -0.0,
 'rewards': [0.0, 0.0],
 'samples': [{'gen_len': 4, 'reward': 0.0, 'text': ' 14<|endoftext|>'}, 
             {'gen_len': 256,
              'reward': 0.0,
              'text': ' 4\n'
                      'To solve the problem, let's break it down step by step'
                      '...'}
````

### PDF page 239 · printed page 214 · b03

````text
As you can see from the 'rewards' and 'text' entries in the 'samples' field, the 
model answers incorrectly. As discussed in section 6.4, a correct answer must include 
````

### PDF page 239 · printed page 214 · b04

````text
\boxed{6}. Since this condition is not met, the reward is zero, which in turn yields zero 
advantages and a zero loss. In this case, if we were training the model, the gradient 
would be zero and the model parameters would not be updated.
````

### PDF page 239 · printed page 214 · b05

````text
6.11	 Implementing the GRPO training loop
````

### PDF page 239 · printed page 214 · b06

````text
We now have all the necessary components in place to implement the full GRPO train­
ing loop. In this final section of the chapter, we’ll bring everything together to train the 
model via RLVR using the GRPO algorithm, as illustrated in figure 6.19.
````

### PDF page 239 · printed page 214 · b07

````text
4
````

### PDF page 239 · printed page 214 · b08

````text
RLVR with GRPO
````

### PDF page 239 · printed page 214 · b09

````text
overview
````

### PDF page 239 · printed page 214 · b10

````text
1
````

### PDF page 239 · printed page 214 · b11

````text
Introduction to
````

### PDF page 239 · printed page 214 · b12

````text
reinforcement
````

### PDF page 239 · printed page 214 · b13

````text
5
````

### PDF page 239 · printed page 214 · b14

````text
learning (RL)
````

### PDF page 239 · printed page 214 · b15

````text
Training
techniques
````

### PDF page 239 · printed page 214 · b16

````text
Loading a
pretrained LLM and
````

### PDF page 239 · printed page 214 · b17

````text
training dataset
````

### PDF page 239 · printed page 214 · b18

````text
Reinforcement
````

### PDF page 239 · printed page 214 · b19

````text
learning
````

### PDF page 239 · printed page 214 · b20

````text
6
````

### PDF page 239 · printed page 214 · b21

````text
Reinforcement learning
````

### PDF page 239 · printed page 214 · b22

````text
Reinforcement learning
````

### PDF page 239 · printed page 214 · b23

````text
Distillation
````

### PDF page 239 · printed page 214 · b24

````text
with human feedback
````

### PDF page 239 · printed page 214 · b25

````text
with verifiable rewards
````

### PDF page 239 · printed page 214 · b26

````text
(RLHF)
````

### PDF page 239 · printed page 214 · b27

````text
(RLVR)
````

### PDF page 239 · printed page 214 · b28

````text
Implementing
GRPO stages
````

### PDF page 239 · printed page 214 · b29

````text
2
3
````

### PDF page 239 · printed page 214 · b30

````text
7
````

### PDF page 239 · printed page 214 · b31

````text
Implementing
GRPO training
````

### PDF page 239 · printed page 214 · b32

````text
loop
So far, we have implemented the individual GRPO stages,
which we combined in a compute_grpo_loss function;
now, we’ll use this function to train the model.
````

### PDF page 239 · printed page 214 · b33

````text
8
````

### PDF page 239 · printed page 214 · b34

````text
Loading and
evaluating the
````

### PDF page 239 · printed page 214 · b35

````text
trained model
````

### PDF page 239 · printed page 214 · b36

````text
Figure 6.19  We’ll now implement the training loop to update the model weights.
````

### PDF page 239 · printed page 214 · visual evidence

Page inventory records 0 embedded image placements and 64 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=239|View original page]]

### PDF page 240 · printed page 215 · b01

````text
	
215
Implementing the GRPO training loop
````

### PDF page 240 · printed page 215 · b02

````text
The training loop consists of eight main stages, as shown in figure 6.20. Most of these 
stages are standard components of a typical PyTorch training loop for deep neural net­
works, including LLMs. The only stage specific to reasoning models is stage 4, where 
we compute the GRPO loss rather than the standard classification loss used in many 
other types of deep neural networks and in LLM pretraining.
````

### PDF page 240 · printed page 215 · b03

````text
1
2
````

### PDF page 240 · printed page 215 · b04

````text
For each training step
Initalize pretrained model
````

### PDF page 240 · printed page 215 · b05

````text
and optimizer
````

### PDF page 240 · printed page 215 · b06

````text
3
````

### PDF page 240 · printed page 215 · b07

````text
Reset loss gradients from
````

### PDF page 240 · printed page 215 · b08

````text
previous step
````

### PDF page 240 · printed page 215 · b09

````text
Stages 1 to 3 are standard
operations in a PyTorch
training loop.
````

### PDF page 240 · printed page 215 · b10

````text
4
````

### PDF page 240 · printed page 215 · b11

````text
GRPO stages to
````

### PDF page 240 · printed page 215 · b12

````text
calculate loss
````

### PDF page 240 · printed page 215 · b13

````text
5
````

### PDF page 240 · printed page 215 · b14

````text
Backward pass to
calculate loss gradients
````

### PDF page 240 · printed page 215 · b15

````text
6
````

### PDF page 240 · printed page 215 · b16

````text
Stages 5 and 6 are also
standard when training deep
neural networks in PyTorch.
````

### PDF page 240 · printed page 215 · b17

````text
Update model weights
````

### PDF page 240 · printed page 215 · b18

````text
using loss gradients
````

### PDF page 240 · printed page 215 · b19

````text
7
````

### PDF page 240 · printed page 215 · b20

````text
Print reward, response
````

### PDF page 240 · printed page 215 · b21

````text
length, and losses
````

### PDF page 240 · printed page 215 · b22

````text
8
````

### PDF page 240 · printed page 215 · b23

````text
Stages 7 and 8 are optional
steps for tracking and
saving the training progress.
````

### PDF page 240 · printed page 215 · b24

````text
Save a model checkpoint
````

### PDF page 240 · printed page 215 · b25

````text
Figure 6.20  Outline of the training loop. The overall structure follows a standard deep learning training 
loop. The key difference lies in how the loss is computed; instead of a standard supervised objective, the 
loss is obtained via the GRPO stages (stage 4).
````

### PDF page 240 · printed page 215 · b26

````text
Before discussing the eight stages one by one, it’s helpful to first see how they are imple­
mented in code. Listing 6.16 shows the full training loop illustrated in figure 6.20.
````

### PDF page 240 · printed page 215 · b27

````text
Listing 6.16  Implementing the RLVR training loop
````

### PDF page 240 · printed page 215 · b28

````text
import time
 
def train_rlvr_grpo(
    model,
````

### PDF page 240 · printed page 215 · visual evidence

Page inventory records 0 embedded image placements and 54 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=240|View original page]]

### PDF page 241 · printed page 216 · b01

````text
216
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 241 · printed page 216 · b02

````text
Stage 1: Initialize optimizer 
(model was already initialized 
````

### PDF page 241 · printed page 216 · b03

````text
outside the function)
````

### PDF page 241 · printed page 216 · b04

````text
Stage 2: Iterate over training steps
````

### PDF page 241 · printed page 216 · b05

````text
Stage 3: Reset loss gradient (best practice 
to do this at the beginning of each step)
````

### PDF page 241 · printed page 216 · b06

````text
Stage 4: Calculate GRPO loss
````

### PDF page 241 · printed page 216 · b07

````text
Stage 5: Backward pass to 
calculate loss gradients
````

### PDF page 241 · printed page 216 · b08

````text
Clip large gradients to 
improve training stability
````

### PDF page 241 · printed page 216 · b09

````text
Stage 6: Update model weights using loss gradients
````

### PDF page 241 · printed page 216 · b10

````text
    tokenizer,
    math_data,
    device,
    steps=None,
    num_rollouts=2,
    max_new_tokens=256,
    temperature=0.8,
    top_p=0.9,
    lr=1e-5,
    checkpoint_every=50,
    checkpoint_dir=".",
    csv_log_path=None,
 
):
    if steps is None:
        steps = len(math_data)
 
    
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    model.train()
    current_step = 0
 
    if csv_log_path is None:
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        csv_log_path = f"train_rlvr_grpo_metrics_{timestamp}.csv"
    csv_log_path = Path(csv_log_path)
 
    try:
        
        for step in range(steps):
 
            
            optimizer.zero_grad()
 
            current_step = step + 1
            example = math_data[step % len(math_data)]
 
            
            stats = compute_grpo_loss(
                model=model,
                tokenizer=tokenizer,
                example=example,
                device=device,
                num_rollouts=num_rollouts,
                max_new_tokens=max_new_tokens,
                temperature=temperature,
                top_p=top_p,
            )
 
            
            stats["loss_tensor"].backward()
 
            
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
 
            
            optimizer.step()
 
            
````

### PDF page 241 · printed page 216 · visual evidence

Page inventory records 0 embedded image placements and 14 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=241|View original page]]

### PDF page 242 · printed page 217 · b01

````text
	
217
Implementing the GRPO training loop
````

### PDF page 242 · printed page 217 · b02

````text
Stage 7: Collect 
rewards, average 
response lengths, 
````

### PDF page 242 · printed page 217 · b03

````text
and losses
````

### PDF page 242 · printed page 217 · b04

````text
Stage 8: Save 
model checkpoint
````

### PDF page 242 · printed page 217 · b05

````text
Save a model checkpoint if we 
interrupt the training early
````

### PDF page 242 · printed page 217 · b06

````text
            reward_avg = torch.tensor(stats["rewards"]).mean().item()
            step_tokens = sum(
                sample["gen_len"] for sample in stats["samples"]
            )
            avg_response_len = (
                step_tokens / len(stats["samples"]) if stats["samples"] else 0.0
            )
            append_csv_metrics(
                csv_log_path, current_step, steps,
                stats["loss"], reward_avg, avg_response_len,
            )
            print(
                f"[Step {current_step}/{steps}] "
                f"loss={stats['loss']:.4f} "
                f"reward_avg={reward_avg:.3f} "
                f"avg_resp_len={avg_response_len:.1f}"
            )
 
            
            if checkpoint_every and current_step % checkpoint_every == 0:
                ckpt_path = save_checkpoint(
                    model=model,
                    checkpoint_dir=checkpoint_dir,
                    step=current_step,
                )
                print(f"Saved checkpoint to {ckpt_path}")
 
    
    except KeyboardInterrupt:
        ckpt_path = save_checkpoint(
            model=model,
            checkpoint_dir=checkpoint_dir,
            step=max(1, current_step),
            suffix="interrupt",
        )
        print(f"\nKeyboardInterrupt. Saved checkpoint to {ckpt_path}")
        return model
 
    return model
 
 
def save_checkpoint(model, checkpoint_dir, step, suffix=""):
    checkpoint_dir = Path(checkpoint_dir)
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    suffix = f"-{suffix}" if suffix else ""
    ckpt_path = (
        checkpoint_dir /
        f"qwen3-0.6B-rlvr-grpo-step{step:05d}{suffix}.pth"
    )
    torch.save(model.state_dict(), ckpt_path)
    return ckpt_path
 
````

### PDF page 242 · printed page 217 · b07

````text
Utility function to save 
the results to a CSV file
````

### PDF page 242 · printed page 217 · b08

````text
def append_csv_metrics(
    csv_log_path, step_idx, total_steps,
````

### PDF page 242 · printed page 217 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=242|View original page]]

### PDF page 243 · printed page 218 · b01

````text
218
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 243 · printed page 218 · b02

````text
    loss, reward_avg, avg_response_len,
):
    if not csv_log_path.exists():
        csv_log_path.write_text(
            "step,total_steps,loss,reward_avg,avg_response_len\n",
            encoding="utf-8",
        )
    with csv_log_path.open("a", encoding="utf-8") as f:
        f.write(
            f"{step_idx},{total_steps},{loss:.6f},{reward_avg:.6f},"
            f"{avg_response_len:.6f}\n"
        )
````

### PDF page 243 · printed page 218 · b03

````text
This function implements the full RLVR training loop using GRPO. As mentioned 
earlier, except for stage 4 (the GRPO loss computation), the structure mirrors a 
conventional PyTorch training loop where we reset gradients, backpropagate a loss, 
optionally clip gradients, update parameters via an optimizer step, log metrics, and 
periodically save checkpoints. (We save the model checkpoints, which are snapshots of 
the model weights, so we can load, evaluate, and use them later, as we’ll discuss in the 
next section.)
````

### PDF page 243 · printed page 218 · b04

````text
TIP  For a general introduction to training neural networks in PyTorch, see 
sections 3-8 of my “PyTorch in One Hour: From Tensors to Training Neural 
Networks on Multiple GPUs” article (https://sebastianraschka.com/teaching/
pytorch-1h/).
````

### PDF page 243 · printed page 218 · b05

````text
The key difference here, compared with other standard training loops, is how the loss 
is constructed. Instead of a standard supervised objective, which is used for most neu­
ral networks, including classifiers and for pretraining LLMs, the training signal is com­
puted via the GRPO algorithm as part of the RLVR procedure.
````

### PDF page 243 · printed page 218 · b06

````text
Let’s now run the code and train the model. Earlier, we hardcoded the PyTorch 
device to "cpu" so that all intermediate results closely match those shown in the book, 
since "mps" and "cuda" devices can introduce small floating-point differences. Training 
on a CPU is very slow, though.
````

### PDF page 243 · printed page 218 · b07

````text
For convenience, the following listing includes two lines that automatically select 
and activate the appropriate device before the train_rlvr_grpo() function call. For 
instance, it will automatically switch to "cuda" or "mps" simply by running the code in 
the following listing.
````

### PDF page 243 · printed page 218 · b08

````text
Listing 6.17  Training the model
````

### PDF page 243 · printed page 218 · b09

````text
device = get_device()
model.to(device)
 
torch.manual_seed(0)
 
train_rlvr_grpo(
    model=model,
````

### PDF page 243 · printed page 218 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=243|View original page]]

### PDF page 244 · printed page 219 · b01

````text
	
219
Implementing the GRPO training loop
````

### PDF page 244 · printed page 219 · b02

````text
    tokenizer=tokenizer,
    math_data=math_train,
    device=device,
    steps=50,
    num_rollouts=4,
    max_new_tokens=512,
    temperature=0.8,
    top_p=0.9,
    lr=1e-5,
    checkpoint_every=5,
    checkpoint_dir=".",
)
````

### PDF page 244 · printed page 219 · b03

````text
Let’s briefly talk about these settings before we inspect the results. The temperature 
and top_p settings were set within a common range that encourages some diversity in 
the answers while still producing coherent text for this model. You can change these 
settings and see how they affect the results (commonly used ranges are 0.7-0.9).
````

### PDF page 244 · printed page 219 · b04

````text
The number of steps is relatively small, at 50, even though the dataset contains 
12,000 entries. This is simply to keep the runtime reasonable, and it can be increased. 
Even with 50 steps, though, it is sufficient for good results.
````

### PDF page 244 · printed page 219 · b05

````text
The learning rate (lr) can be tweaked, but it is in a reasonable range and works well.
The number of rollouts (num_rollouts=4) and allowed tokens (max_new_tokens=512) 
are relatively small to reduce resource requirements. If you experience out-of-memory 
errors, you can further reduce these values, such as by setting num_rollouts=2 and max_
````

### PDF page 244 · printed page 219 · b06

````text
new_tokens=64, for testing purposes.
````

### PDF page 244 · printed page 219 · b07

````text
With the current checkpoint_every=5 setting, the model is saved every 5 steps, and 
each checkpoint requires approximately 1.5 GB of disk space. For longer runs, I rec­
ommend setting this number to 50 or 100. Here, it is purposefully small for testing. 
Also note that an additional checkpoint should be created if the training run is man­
ually interrupted, such as by interrupting the Jupyter notebook execution with the 
­"Interrupt the kernel" button.
````

### PDF page 244 · printed page 219 · b08

````text
Let’s take a brief look at the run’s output (where I interrupted the 50-step run at step 7):
````

### PDF page 244 · printed page 219 · b09

````text
Using Apple Silicon GPU (MPS)
[Step 1/50] loss=-0.0000 reward_avg=0.000 avg_resp_len=88.0 
[Step 2/50] loss=-0.0000 reward_avg=0.000 avg_resp_len=7.5 
[Step 3/50] loss=-0.0000 reward_avg=0.000 avg_resp_len=6.5 
[Step 4/50] loss=0.0909 reward_avg=0.250 avg_resp_len=6.5 
[Step 5/50] loss=1.1001 reward_avg=0.500 avg_resp_len=300.5 
Saved checkpoint to qwen3-0.6B-rlvr-grpo-step00005.pth
 
KeyboardInterrupt. Saved checkpoint to qwen3-0.6B-rlvr-grpo-step00006-interrupt.pth 
````

### PDF page 244 · printed page 219 · b10

````text
You can see that both the loss and reward values fluctuate, which is normal in RL 
training.
````

### PDF page 244 · printed page 219 · b11

````text
We’ve printed the average reward, which indicates the proportion of sampled 
responses that are correct. With our num_rollouts=4 setting, a reward_avg of 0.5 means 
````

### PDF page 245 · printed page 220 · b01

````text
220
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 245 · printed page 220 · b02

````text
that 2 of the 4 rollouts received a positive reward. Similarly, values of 0.25 and 0.0 indi­
cate one or zero correct responses, respectively.
````

### PDF page 245 · printed page 220 · b03

````text
The loss values should not be over-interpreted. Steps with reward_avg=0.000 pro­
duce a near-zero loss because all rollouts receive the same reward, resulting in vanish­
ing group-relative advantages and little to no gradient signal. Larger loss magnitudes, 
such as at step 3 (see row 4 in the preceding output), simply reflect bigger relative dif­
ferences between rollouts and are typical for GRPO-style objectives, especially at the 
beginning of training.
````

### PDF page 245 · printed page 220 · b04

````text
Ideally, we want to see two main trends over time:
````

### PDF page 245 · printed page 220 · b05

````text
1	 The average reward should increase when averaged over many steps, as the 
model learns to produce more accurate responses.
````

### PDF page 245 · printed page 220 · b06

````text
2	 The reasoning accuracy should improve (we’ll evaluate this in the next section).
````

### PDF page 245 · printed page 220 · b07

````text
The online code for the book contains a slightly more sophisticated version of the 
script that also includes an option to evaluate the model periodically on subsets of the 
MATH-500 test dataset to see whether the model is improving on the target task: 
https://github.com/rasbt/reasoning-from-scratch/tree/main/ch06/02_rlvr_grpo_
scripts_intro.
````

### PDF page 245 · printed page 220 · b08

````text
Batched training
````

### PDF page 245 · printed page 220 · b09

````text
RL can be relatively resource-intensive because we have to generate multiple (long) 
rollouts via the LLMs for each training step. For this reason, the implementation does 
not support batching.
````

### PDF page 245 · printed page 220 · b10

````text
If you have access to multiple GPUs, you can use the optional version of this code, with 
batch and multi-GPU support: https://github.com/rasbt/reasoning-from-scratch/
tree/main/ch06/02_rlvr_grpo_scripts_intro. This version trains the model faster.
````

### PDF page 245 · printed page 220 · b11

````text
6.12	 Loading and evaluating saved model checkpoints
````

### PDF page 245 · printed page 220 · b12

````text
Now we’ll discuss how to load the saved checkpoints from the RLVR training run in 
the previous section (see figure 6.21). We’ll also evaluate the model on the MATH-500 
dataset.
````

### PDF page 245 · printed page 220 · b13

````text
The saved checkpoints can be loaded using the PyTorch state dict approach described 
in chapter 2, where model_path points to the corresponding .pth checkpoint file:
````

### PDF page 245 · printed page 220 · b14

````text
model.load_state_dict(torch.load("qwen3-0.6B-rlvr-grpo-step00050.pth"))
````

### PDF page 245 · printed page 220 · b15

````text
Downloading RLVR checkpoints
````

### PDF page 245 · printed page 220 · b16

````text
If you prefer not to run the GRPO training loop locally because of its runtime cost, 
you can instead download my pretrained checkpoints. These can be fetched either 
````

### PDF page 245 · printed page 220 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=245|View original page]]

### PDF page 246 · printed page 221 · b01

````text
	
221
Loading and evaluating saved model checkpoints
````

### PDF page 246 · printed page 221 · b02

````text
manually or directly from Python using the following helper function, which down­
loads the selected checkpoint and makes it available for evaluation or further 
experimentation:
````

### PDF page 246 · printed page 221 · b03

````text
from reasoning_from_scratch.qwen3 import download_qwen3_grpo_checkpoints
download_qwen3_grpo_checkpoints(grpo_type="no_kl", step="00050")
````

### PDF page 246 · printed page 221 · b04

````text
Note that this checkpoint was created with settings similar to those in listing 6.17, 
except that num_rollouts=4 was changed to num_rollouts=8.
````

### PDF page 246 · printed page 221 · b05

````text
4
````

### PDF page 246 · printed page 221 · b06

````text
RLVR with GRPO
````

### PDF page 246 · printed page 221 · b07

````text
overview
````

### PDF page 246 · printed page 221 · b08

````text
1
````

### PDF page 246 · printed page 221 · b09

````text
Introduction to
````

### PDF page 246 · printed page 221 · b10

````text
reinforcement
````

### PDF page 246 · printed page 221 · b11

````text
5
````

### PDF page 246 · printed page 221 · b12

````text
learning (RL)
````

### PDF page 246 · printed page 221 · b13

````text
Training
techniques
````

### PDF page 246 · printed page 221 · b14

````text
Loading a
pretrained LLM and
````

### PDF page 246 · printed page 221 · b15

````text
training dataset
````

### PDF page 246 · printed page 221 · b16

````text
Reinforcement
````

### PDF page 246 · printed page 221 · b17

````text
learning
````

### PDF page 246 · printed page 221 · b18

````text
6
````

### PDF page 246 · printed page 221 · b19

````text
Reinforcement learning
````

### PDF page 246 · printed page 221 · b20

````text
Reinforcement learning
````

### PDF page 246 · printed page 221 · b21

````text
Distillation
````

### PDF page 246 · printed page 221 · b22

````text
with human feedback
````

### PDF page 246 · printed page 221 · b23

````text
with verifiable rewards
````

### PDF page 246 · printed page 221 · b24

````text
(RLHF)
````

### PDF page 246 · printed page 221 · b25

````text
(RLVR)
````

### PDF page 246 · printed page 221 · b26

````text
Implementing
GRPO stages
````

### PDF page 246 · printed page 221 · b27

````text
2
3
````

### PDF page 246 · printed page 221 · b28

````text
7
````

### PDF page 246 · printed page 221 · b29

````text
Implementing
GRPO training
````

### PDF page 246 · printed page 221 · b30

````text
loop
````

### PDF page 246 · printed page 221 · b31

````text
8
````

### PDF page 246 · printed page 221 · b32

````text
Loading and
evaluating the
````

### PDF page 246 · printed page 221 · b33

````text
In this final stage, we’ll load and
evaluate the saved model checkpoint
from the previous step.
````

### PDF page 246 · printed page 221 · b34

````text
trained model
````

### PDF page 246 · printed page 221 · b35

````text
Figure 6.21  We’ll now load the saved model checkpoints and evaluate them.
````

### PDF page 246 · printed page 221 · b36

````text
These checkpoints are fully compatible with the model evaluation utilities introduced 
in chapter 3, which allow us to evaluate RL-trained models using the same MATH-500 
verification pipeline.
````

### PDF page 246 · printed page 221 · b37

````text
For convenience, you can reuse the evaluation script provided in the chapter 3 
bonus materials (https://github.com/rasbt/reasoning-from-scratch/blob/main/
ch03/02_math500-verifier-scripts/evaluate_math500.py) to run evaluations on the 
MATH-500 dataset by specifying the desired checkpoint path. For example, to evaluate 
````

### PDF page 246 · printed page 221 · visual evidence

Page inventory records 0 embedded image placements and 69 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=246|View original page]]

### PDF page 247 · printed page 222 · b01

````text
222
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 247 · printed page 222 · b02

````text
the qwen3-0.6B-rlvr-grpo-step00050.pth checkpoint file, you can run the aforemen­
tioned script as follows:
````

### PDF page 247 · printed page 222 · b03

````text
uv run evaluate_math500.py \
--dataset_size 500 \
--which_model base \
--checkpoint_path "qwen3-0.6B-rlvr-grpo-step00050.pth"
````

### PDF page 247 · printed page 222 · b04

````text
(If you are not a uv user, replace uv run with python.)
````

### PDF page 247 · printed page 222 · b05

````text
Table 6.1 compares the original base and reasoning models (rows 1 and 2) to the 
base model we trained via GRPO in this chapter (rows 3–5). 
````

### PDF page 247 · printed page 222 · b06

````text
Table 6.1  MATH-500 task accuracy for different base and reasoning models
````

### PDF page 247 · printed page 222 · b07

````text
Method
Step
Max tokens
Num 
rollouts
Accuracy
Average tokens
````

### PDF page 247 · printed page 222 · b08

````text
1
Base model (chapter 3)
-
-
-
15.2%
78.85
````

### PDF page 247 · printed page 222 · b09

````text
2
Reasoning model (chapter 3)
-
-
-
48.2%
1369.79
````

### PDF page 247 · printed page 222 · b10

````text
3
GRPO (this chapter)
50
256
4
43.2%
560.22
````

### PDF page 247 · printed page 222 · b11

````text
4
GRPO (this chapter)
50
512
4
45.6%
579.81
````

### PDF page 247 · printed page 222 · b12

````text
5
GRPO (this chapter)
50
512
8
47.4%
586.11
````

### PDF page 247 · printed page 222 · b13

````text
The accuracy column in table 6.1 refers to the accuracy on the full 500-sample MATH-
500 dataset we used in chapter 3. 
The max tokens column identifies the number of tokens allowed per rollout during 
training. If the number is 512, this encourages the LLM to provide the final boxed 
answer within that 512-token limit; otherwise, it will not receive a reward during train­
ing. The evaluation code was run with a maximum token limit of 2,048, allowing the 
LLM to generate longer responses during evaluation.
````

### PDF page 247 · printed page 222 · b14

````text
The average tokens column shows the average response length in the evaluation on 
the MATH-500 dataset. As you can see, compared to the reference reasoning model 
(row 2), our GRPO models generate shorter responses on average, as expected because 
of the token-length restriction during training.
````

### PDF page 247 · printed page 222 · b15

````text
Note that the DeepSeek-R1 team observed that responses grow longer over the 
course of training as the model begins to write intermediate (chain of thought) expla­
nations. To maximize accuracy, it makes sense not to restrict token length too aggres­
sively during training. Longer token lengths, especially when coupled with multiple 
rollouts, require more computational resources, which is why we capped them at a 
lower value in this chapter.
````

### PDF page 247 · printed page 222 · b16

````text
As shown in table 6.1, training the reasoning model via GRPO results in 47.4% 
accuracy (row 5), which is close to the accuracy of the official Qwen3 0.6B reasoning 
model on MATH-500. The model’s accuracy could be further improved by increasing 
the response length, sampling more rollouts per prompt, and training for additional 
````

### PDF page 247 · printed page 222 · visual evidence

Page inventory records 0 embedded image placements and 58 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=247|View original page]]

### PDF page 248 · printed page 223 · b01

````text
	
223
Summary
````

### PDF page 248 · printed page 223 · b02

````text
steps. The next chapter will introduce practical tips and techniques for monitoring and 
improving GRPO training outcomes.
````

### PDF page 248 · printed page 223 · b03

````text
We trained the model for only 50 steps, which already appears sufficient to unlock 
reasoning behavior in the base model. In my experiments, training for longer does 
not necessarily improve performance and can even reduce accuracy, since the original 
GRPO formulation can be unstable over longer runs.
````

### PDF page 248 · printed page 223 · b04

````text
It’s also worth keeping in mind that this chapter implemented a simplified GRPO 
variant without the KL regularization term. In the next chapter, we’ll return to the full 
GRPO objective, add the KL term back in, and discuss common improvements for mak­
ing training more stable over longer runs.
````

### PDF page 248 · printed page 223 · b05

````text
If you’re interested, you can find and download additional checkpoints ranging from 
50 to 9,000 at https://huggingface.co/rasbt/qwen3-from-scratch-grpo-checkpoints/
tree/main/grpo_original_no_kl.
````

### PDF page 248 · printed page 223 · b06

````text
Summary
````

### PDF page 248 · printed page 223 · b07

````text
¡ Reinforcement learning (RL) can be used to train LLMs on human preference 
````

### PDF page 248 · printed page 223 · b08

````text
labels and verifiable rewards.
````

### PDF page 248 · printed page 223 · b09

````text
¡ RL is typically applied as post-training on top of a pretrained base model, and it 
````

### PDF page 248 · printed page 223 · b10

````text
can be inserted at different stages of an LLM pipeline, including reasoning train­
ing and preference tuning.
````

### PDF page 248 · printed page 223 · b11

````text
¡ RL with human feedback (RLHF) optimizes for human preferences via a two-
````

### PDF page 248 · printed page 223 · b12

````text
stage setup: train a reward model from ranked responses, and then use reward 
scores to update the LLM.
````

### PDF page 248 · printed page 223 · b13

````text
¡ RL with verifiable rewards (RLVR) simplifies RLHF by replacing learned reward 
````

### PDF page 248 · printed page 223 · b14

````text
models with deterministic, automatically computed verifiers (for example, math 
answer checking).
````

### PDF page 248 · printed page 223 · b15

````text
¡ GRPO is a policy optimization algorithm that turns verifier rewards into param­
````

### PDF page 248 · printed page 223 · b16

````text
eter updates. Because GRPO directly optimizes the model using sequence-level 
rewards without requiring a separate value model, it is particularly convenient.
````

### PDF page 248 · printed page 223 · b17

````text
¡ GRPO is a more resource-friendly alternative to other RL algorithms for LLMs 
````

### PDF page 248 · printed page 223 · b18

````text
because it avoids training a separate value model and instead derives learning 
signals from comparisons within a group of sampled rollouts.
````

### PDF page 248 · printed page 223 · b19

````text
¡ A “rollout” refers to a full model answer (completion) for a prompt; rewards, 
````

### PDF page 248 · printed page 223 · b20

````text
advantages, and log probabilities are computed from the rollout in later steps.
````

### PDF page 248 · printed page 223 · b21

````text
¡ Rewards are computed by a verifier that grants a reward only if the final answer is 
````

### PDF page 248 · printed page 223 · b22

````text
both correct and extractable in a required format, like "\boxed{}".
````

### PDF page 248 · printed page 223 · b23

````text
¡ Raw rewards are transformed into advantages by normalizing each rollout reward 
````

### PDF page 248 · printed page 223 · b24

````text
relative to the group mean and standard deviation.
````

### PDF page 248 · printed page 223 · b25

````text
¡ GRPO also relies on sequence-level log probabilities, which are computed by 
````

### PDF page 248 · printed page 223 · b26

````text
summing token log probabilities over the generated answer tokens.
````

### PDF page 249 · printed page 224 · b01

````text
224
Chapter 6  Training reasoning models with reinforcement learning
````

### PDF page 249 · printed page 224 · b02

````text
¡ Sequence log probabilities, together with the advantages, form the core policy-­
````

### PDF page 249 · printed page 224 · b03

````text
gradient objective in GRPO.
````

### PDF page 249 · printed page 224 · b04

````text
¡ The full GRPO loss computation is combined into a single function that per­
````

### PDF page 249 · printed page 224 · b05

````text
forms rollout sampling, reward computation, advantage calculation, log proba­
bility computation, and policy-gradient loss calculation.
````

### PDF page 249 · printed page 224 · b06

````text
¡ The surrounding training loop is a standard deep learning loop, with the key 
````

### PDF page 249 · printed page 224 · b07

````text
difference being that the loss comes from GRPO rather than conventional classi­
fication losses.
````

### PDF page 249 · printed page 224 · b08

````text
¡ Training is resource intensive because each step requires generating multiple, 
````

### PDF page 249 · printed page 224 · b09

````text
potentially long rollouts, but even short GRPO runs can increase MATH-500 
accuracy from 15% to 47%.
````
