# Front matter

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=1|Original PDF pages 1–25]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-front|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Front matter

### PDF page 1 · printed page unmarked · b01

````text
FROM
SCRATCH
````

### PDF page 1 · printed page unmarked · b02

````text
BUILD A
````

### PDF page 1 · printed page unmarked · b03

````text
Sebastian Raschka
````

### PDF page 1 · printed page unmarked · b04

````text
M A N N I N G
````

### PDF page 1 · printed page unmarked · visual evidence

Page inventory records 2 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=1|View original page]]

### PDF page 2 · printed page unmarked · b01

````text
Build a Reasoning Model (From Scratch)
````

### PDF page 3 · printed page unmarked · visual evidence

Page inventory records 0 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=3|View original page]]

### PDF page 4 · printed page unmarked · b01

````text
Build a Reasoning Model 
````

### PDF page 4 · printed page unmarked · b02

````text
(From Scratch)
````

### PDF page 4 · printed page unmarked · b03

````text
Sebastian Raschka
````

### PDF page 4 · printed page unmarked · b04

````text
M A N N I N G
Shelter Island
````

### PDF page 4 · printed page unmarked · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=4|View original page]]

### PDF page 5 · printed page unmarked · b01

````text
For online information and ordering of this and other Manning books, please visit www.manning.com. 
The publisher offers discounts on this book when ordered in quantity.
````

### PDF page 5 · printed page unmarked · b02

````text
For more information, please contact
````

### PDF page 5 · printed page unmarked · b03

````text
Special Sales Department
Manning Publications Co.
20 Baldwin Road
PO Box 761
Shelter Island, NY 11964
Email: orders@manning.com
````

### PDF page 5 · printed page unmarked · b04

````text
© 2026 Manning Publications Co. All rights reserved.
````

### PDF page 5 · printed page unmarked · b05

````text
No part of this publication may be reproduced, stored in a retrieval system, or transmitted, in any form 
or by means electronic, mechanical, photocopying, or otherwise, without prior written permission of the 
publisher.
````

### PDF page 5 · printed page unmarked · b06

````text
Many of the designations used by manufacturers and sellers to distinguish their products are claimed 
as trademarks. Where those designations appear in the book, and Manning Publications was aware of a 
trademark claim, the designations have been printed in initial caps or all caps.
````

### PDF page 5 · printed page unmarked · b07

````text
∞
````

### PDF page 5 · printed page unmarked · b08

````text
Recognizing the importance of preserving what has been written, it is Manning’s policy to have the books 
we publish printed on acid-­free paper, and we exert our best efforts to that end. Recognizing also our 
responsibility to conserve the resources of our planet, Manning books are printed on paper that is at 
least 15 percent recycled and processed without the use of elemental chlorine.
````

### PDF page 5 · printed page unmarked · b09

````text
The author and publisher have made every effort to ensure that the information in this book was correct 
at press time. The author and publisher do not assume and hereby disclaim any liability to any party for 
any loss, damage, or disruption caused by errors or omissions, whether such errors or omissions result 
from negligence, accident, or any other cause, or from any usage of the information herein.
````

### PDF page 5 · printed page unmarked · b10

````text
	
Manning Publications Co. 
20 Baldwin Road
PO Box 761 
Shelter Island, NY 11964
````

### PDF page 5 · printed page unmarked · b11

````text
	
Development editor: 	 Dustin Archibald
	
Technical editor: 	 David Caswell
	
Review editor: 	 Kishor Rit
	
Production editor: 	 Kathy Rossland
	
Copy editor: 	 Andy Carroll
	
Proofreader: 	 Katie Tennant
	
Typesetter: 	 Tamara ŠveliÊ SabljiÊ
	
Cover designer: 	 Marija Tudor
````

### PDF page 5 · printed page unmarked · b12

````text
ISBN 9781633434677
Printed in the United States of America
````

### PDF page 5 · printed page unmarked · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=5|View original page]]

### PDF page 6 · printed page unmarked · b01

````text
To Liza, my partner in every adventure; to my beloved family; and to the worldwide 
community of programmers and creators who have shaped my journey as an author
````

### PDF page 7 · printed page unmarked · visual evidence

Page inventory records 0 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=7|View original page]]

### PDF page 8 · printed page vii · b01

````text
brief contents
````

### PDF page 8 · printed page vii · b02

````text
	
1	
■ 	 Understanding reasoning models  1
	
2	
■ 	 Generating text with a pretrained LLM  18
	
3	
■ 	 Evaluating reasoning models  57
	
4	
■ 	 Improving reasoning with inference-time scaling  94
	
5	
■ 	 Inference-time scaling via self-refinement  136
	
6	
■ 	 Training reasoning models with reinforcement learning  179
	
7	
■ 	 Improving GRPO for reinforcement learning  225
	
8	
■ 	 Distilling reasoning models for efficient reasoning  267
````

### PDF page 8 · printed page vii · b03

````text
	appendix A	
■ 	 References and further reading  305
	appendix B	
■ 	 Exercise solutions  314
	appendix C	
■ 	 Qwen3 LLM source code  336
	appendix D	
■ 	 Using larger LLMs  358
	appendix E	
■ 	 Batching and throughput-oriented execution  365
	appendix F	
■ 	 Common approaches to model evaluation  377
	appendix G	
■ 	 Building a chat interface  397
````

### PDF page 8 · printed page vii · b04

````text
vii
````

### PDF page 8 · printed page vii · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=8|View original page]]

### PDF page 9 · printed page unmarked · visual evidence

Page inventory records 0 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=9|View original page]]

### PDF page 10 · printed page ix · b01

````text
contents
````

### PDF page 10 · printed page ix · b02

````text
preface    xiv
acknowledgments    xvi
about this book    xviii
about the author    xxii
about the cover illustration    xxiii
````

### PDF page 10 · printed page ix · b03

````text
	
1	
Understanding reasoning models  1
````

### PDF page 10 · printed page ix · b04

````text
	 1.1	
Defining reasoning in the context of LLMs  2
````

### PDF page 10 · printed page ix · b05

````text
	 1.2	
Understanding the standard LLM training pipeline  5
````

### PDF page 10 · printed page ix · b06

````text
	 1.3	
Improving LLM reasoning with training and inference 
````

### PDF page 10 · printed page ix · b07

````text
techniques  7
````

### PDF page 10 · printed page ix · b08

````text
	 1.4	
Pattern matching vs. logical reasoning  10
````

### PDF page 10 · printed page ix · b09

````text
	 1.5	
Simulating reasoning without explicit rules  11
````

### PDF page 10 · printed page ix · b10

````text
	 1.6	
Why build reasoning models from scratch?  13
````

### PDF page 10 · printed page ix · b11

````text
	 1.7	
A road map to building reasoning models from scratch  15
````

### PDF page 10 · printed page ix · b12

````text
	
2	
Generating text with a pretrained LLM  18
````

### PDF page 10 · printed page ix · b13

````text
	 2.1	
Introducing LLMs for text generation  19
````

### PDF page 10 · printed page ix · b14

````text
	 2.2	
Setting up the coding environment  20
````

### PDF page 10 · printed page ix · b15

````text
	 2.3	
Understanding hardware needs and recommendations  23
````

### PDF page 10 · printed page ix · b16

````text
ix
````

### PDF page 10 · printed page ix · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=10|View original page]]

### PDF page 11 · printed page x · b01

````text
x
contents
x
````

### PDF page 11 · printed page x · b02

````text
	 2.4	
Preparing input texts for LLMs  25
````

### PDF page 11 · printed page x · b03

````text
	 2.5	
Loading pretrained models  29
````

### PDF page 11 · printed page x · b04

````text
	 2.6	
Understanding the sequential LLM text generation 
````

### PDF page 11 · printed page x · b05

````text
process  34
````

### PDF page 11 · printed page x · b06

````text
	 2.7	
Coding a minimal text generation function  40
````

### PDF page 11 · printed page x · b07

````text
	 2.8	
Faster inference via KV caching  46
````

### PDF page 11 · printed page x · b08

````text
	 2.9	
Faster inference via PyTorch model compilation  50
````

### PDF page 11 · printed page x · b09

````text
	
3	
Evaluating reasoning models  57
````

### PDF page 11 · printed page x · b10

````text
	 3.1	
Building a math verifier  58
````

### PDF page 11 · printed page x · b11

````text
	 3.2	
Loading a pretrained model to generate text  61
````

### PDF page 11 · printed page x · b12

````text
	 3.3	
Implementing a wrapper for easier text generation  65
````

### PDF page 11 · printed page x · b13

````text
	 3.4	
Extracting the final answer box  66
````

### PDF page 11 · printed page x · b14

````text
	 3.5	
Normalizing the extracted answer  71
````

### PDF page 11 · printed page x · b15

````text
	 3.6	
Verifying mathematical equivalence  74
````

### PDF page 11 · printed page x · b16

````text
	 3.7	
Grading answers  77
````

### PDF page 11 · printed page x · b17

````text
	 3.8	
Loading the evaluation dataset  81
````

### PDF page 11 · printed page x · b18

````text
	 3.9	
Evaluating the model  84
````

### PDF page 11 · printed page x · b19

````text
	
4	
Improving reasoning with inference-time scaling  94
````

### PDF page 11 · printed page x · b20

````text
	 4.1	
Introduction to inference-time scaling  95
````

### PDF page 11 · printed page x · b21

````text
	 4.2	
Loading a pretrained model  98
````

### PDF page 11 · printed page x · b22

````text
	 4.3	
Generating better responses with chain-of-thought 
````

### PDF page 11 · printed page x · b23

````text
prompting  100
````

### PDF page 11 · printed page x · b24

````text
	 4.4	
Controlling output diversity with temperature scaling  103
````

### PDF page 11 · printed page x · b25

````text
Understanding the process of selecting the next token  104
Rescaling token scores (logits) via a temperature parameter  107
Sampling the next token from a probability distribution  110
Adding temperature scaling to the text generation function  116
````

### PDF page 11 · printed page x · b26

````text
	 4.5	
Balancing diversity and coherence with top-p sampling  118
````

### PDF page 11 · printed page x · b27

````text
Selecting a subset of top-p tokens  119  ■  Adding a top-p filter to the 
text generation function  123
````

### PDF page 11 · printed page x · b28

````text
	 4.6	
Improving response accuracy with self-consistency  127
````

### PDF page 12 · printed page xi · b01

````text
	
xi
contents
	
xi
````

### PDF page 12 · printed page xi · b02

````text
	
5	
Inference-time scaling via self-refinement  136
````

### PDF page 12 · printed page xi · b03

````text
	 5.1	
Scoring and iteratively improving model responses  137
````

### PDF page 12 · printed page xi · b04

````text
	 5.2	
Loading a pretrained model  139
````

### PDF page 12 · printed page xi · b05

````text
	 5.3	
Scoring LLM responses with a rule-based score  142
````

### PDF page 12 · printed page xi · b06

````text
	 5.4	
Understanding token probability scores  146
````

### PDF page 12 · printed page xi · b07

````text
	 5.5	
From token probability scores to log probabilities  156
````

### PDF page 12 · printed page xi · b08

````text
	 5.6	
Scoring model confidence with log probabilities  162
````

### PDF page 12 · printed page xi · b09

````text
	 5.7	
Self-refinement through iterative feedback  167
````

### PDF page 12 · printed page xi · b10

````text
	 5.8	
Coding the self-refinement loop  170
````

### PDF page 12 · printed page xi · b11

````text
	
6	
Training reasoning models with reinforcement learning  179
````

### PDF page 12 · printed page xi · b12

````text
	 6.1	
Introduction to RL for LLMs  180
````

### PDF page 12 · printed page xi · b13

````text
The original RL pipeline with human feedback (RLHF)  182
From human feedback to verifiable rewards  185
````

### PDF page 12 · printed page xi · b14

````text
	 6.2	
RLVR using GRPO  186
````

### PDF page 12 · printed page xi · b15

````text
High-level GRPO intuition via a chef analogy  188
The high-level GRPO procedure  189
````

### PDF page 12 · printed page xi · b16

````text
	 6.3	
Loading a pretrained model  191
````

### PDF page 12 · printed page xi · b17

````text
	 6.4	
Loading a MATH training subset  193
````

### PDF page 12 · printed page xi · b18

````text
	 6.5	
Sampling rollouts  195
````

### PDF page 12 · printed page xi · b19

````text
	 6.6	
Calculating rewards  199
````

### PDF page 12 · printed page xi · b20

````text
	 6.7	
Preparing learning signals from rollouts via advantages  201
````

### PDF page 12 · printed page xi · b21

````text
	 6.8	
Scoring rollouts with sequence log probabilities  203
````

### PDF page 12 · printed page xi · b22

````text
	 6.9	
From advantages to policy updates via the GRPO loss  208
````

### PDF page 12 · printed page xi · b23

````text
	 6.10	
Putting everything together in a single GRPO function  211
````

### PDF page 12 · printed page xi · b24

````text
	 6.11	
Implementing the GRPO training loop  214
````

### PDF page 12 · printed page xi · b25

````text
	 6.12	
Loading and evaluating saved model checkpoints  220
````

### PDF page 12 · printed page xi · b26

````text
	
7	
Improving GRPO for reinforcement learning  225
````

### PDF page 12 · printed page xi · b27

````text
	 7.1	
Improving GRPO  226
````

### PDF page 12 · printed page xi · b28

````text
	 7.2	
Tracking GRPO performance metrics  226
````

### PDF page 12 · printed page xi · b29

````text
Executing a GRPO training run  227  ■  Inspecting 
the GRPO training run  229
````

### PDF page 13 · printed page xii · b01

````text
xii
contents
xii
````

### PDF page 13 · printed page xii · b02

````text
	 7.3	
Tracking more advanced GRPO performance metrics  233
````

### PDF page 13 · printed page xii · b03

````text
Advantage tracking  234  ■  Entropy tracking  236
Plotting additional GRPO metrics  240
````

### PDF page 13 · printed page xii · b04

````text
	 7.4	
Stabilizing sequence-level GRPO using clipped policy 
````

### PDF page 13 · printed page xii · b05

````text
ratios  242
````

### PDF page 13 · printed page xii · b06

````text
Computing clipped policy ratios  243  ■  Training with 
clipped policy ratios  247
````

### PDF page 13 · printed page xii · b07

````text
	 7.5	
Controlling how much the model changes with a KL 
````

### PDF page 13 · printed page xii · b08

````text
term  249
````

### PDF page 13 · printed page xii · b09

````text
Implementing the KL loss term  250  ■  Training with 
a KL loss term  253
````

### PDF page 13 · printed page xii · b10

````text
	 7.6	
Adding an explicit format reward  256
````

### PDF page 13 · printed page xii · b11

````text
Using <think> tokens  257  ■  Training a model to emit <think> 
tokens  261  ■  More GRPO modifications, tips, and tricks  264
````

### PDF page 13 · printed page xii · b12

````text
	
8	
Distilling reasoning models for efficient reasoning  267
````

### PDF page 13 · printed page xii · b13

````text
	 8.1	
Introducing model distillation for reasoning tasks  268
````

### PDF page 13 · printed page xii · b14

````text
	 8.2	
Generating a dataset for reasoning distillation  271
````

### PDF page 13 · printed page xii · b15

````text
	 8.3	
Loading the MATH training dataset for distillation  273
````

### PDF page 13 · printed page xii · b16

````text
	 8.4	
Building training examples  276
````

### PDF page 13 · printed page xii · b17

````text
Loading and understanding the tokenizer  277  ■  Formatting and 
tokenizing the dataset  279  ■  Filtering and splitting 
the dataset  282
````

### PDF page 13 · printed page xii · b18

````text
	 8.5	
Loading a pretrained model  285
````

### PDF page 13 · printed page xii · b19

````text
	 8.6	
Computing the training and validation losses  286
````

### PDF page 13 · printed page xii · b20

````text
	 8.7	
Implementing the training loop for distillation  291
````

### PDF page 13 · printed page xii · b21

````text
	 8.8	
Evaluating the distilled model  296
````

### PDF page 13 · printed page xii · b22

````text
	 8.9	
Future directions for reasoning models  301
````

### PDF page 13 · printed page xii · b23

````text
	 8.10	
Conclusions  302
````

### PDF page 13 · printed page xii · b24

````text
What’s next  302  ■  Staying up to date in a fast-moving field  302
````

### PDF page 13 · printed page xii · b25

````text
	
appendix A 	
References and further reading  305
````

### PDF page 13 · printed page xii · b26

````text
	
appendix B 	
Exercise solutions  314
````

### PDF page 13 · printed page xii · b27

````text
	
appendix C 	
Qwen3 LLM source code  336
````

### PDF page 13 · printed page xii · b28

````text
	
appendix D	
Using larger LLMs  358
````

### PDF page 14 · printed page xiii · b01

````text
	
xiii
contents
	
xiii
````

### PDF page 14 · printed page xiii · b02

````text
	
appendix E 	
Batching and throughput-oriented execution  365
````

### PDF page 14 · printed page xiii · b03

````text
	
appendix F 	
Common approaches to model evaluation  377
````

### PDF page 14 · printed page xiii · b04

````text
	
appendix G 	
Building a chat interface  397
````

### PDF page 14 · printed page xiii · b05

````text
	
	
index  409
````

### PDF page 15 · printed page xiv · b01

````text
	
preface
````

### PDF page 15 · printed page xiv · b02

````text
More than a decade ago, my journey into AI began with statistical pattern classifica­
tion, where I learned how far relatively simple models can go when they capture useful 
structure in data. Over time, that curiosity shifted from models that recognize patterns 
to models that can explain, plan, and solve multistep problems.
````

### PDF page 15 · printed page xiv · b03

````text
With the release of ChatGPT in 2022, large language models (LLMs) moved into the 
mainstream. A later shift, especially visible in late 2024 and throughout 2025, was the 
extension of LLMs to create so-called reasoning models, which can solve more complex 
problems, especially in technical domains such as math and code.
````

### PDF page 15 · printed page xiv · b04

````text
At the same time, reasoning models can feel opaque, and this book is my attempt to 
make reasoning models more approachable. Rather than training a giant model from 
scratch, we’ll begin with a small pretrained LLM and apply reasoning techniques step 
by step. Along the way, you will implement text generation, evaluation with verifiers, 
inference-time scaling methods, and training methods, such as reinforcement learning 
with verifiable rewards and distillation from scratch. By the end, you will understand 
how the main reasoning methods work in practice and how they fit into a modern LLM 
development workflow.
````

### PDF page 15 · printed page xiv · b05

````text
Like my earlier book, Build a Large Language Model (From Scratch), this one takes a 
code-first approach, but the focus here is different. Instead of explaining the Trans­
former architecture in depth or covering large-scale pretraining, here we’ll concen­
trate on the methods that turn a conventional LLM into a reasoning model. If you have 
read the earlier book, this one should feel like a natural next step. If you haven’t, you 
can still follow along here without needing all the underlying LLM details up front.
````

### PDF page 15 · printed page xiv · b06

````text
We’ll use math examples throughout the book because they are practical for rea­
soning research and easy to verify automatically. That makes them a useful test bed for 
````

### PDF page 15 · printed page xiv · b07

````text
xiv
````

### PDF page 15 · printed page xiv · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=15|View original page]]

### PDF page 16 · printed page xv · b01

````text
	
xv
	
preface
	
xv
````

### PDF page 16 · printed page xv · b02

````text
understanding whether a model is actually solving a problem correctly. More broadly, 
my goal is not to teach one narrow benchmark but to give you the tools and intuition 
needed to build, evaluate, and improve reasoning systems in your own work.
````

### PDF page 16 · printed page xv · b03

````text
When I first started working on reasoning models, I had to piece together ideas from 
papers, repositories, and scattered implementation notes. I hope this book saves you 
that effort and gives you a clearer path from first principles to working code. I strongly 
believe that the best way to understand reasoning models is to build one yourself.
````

### PDF page 16 · printed page xv · b04

````text
Happy reading and coding!
````

### PDF page 17 · printed page xvi · b01

````text
acknowledgments
````

### PDF page 17 · printed page xvi · b02

````text
Writing a book is a significant undertaking, and I would like to express my sincere 
gratitude to my wife, Liza, for her patience and support throughout this process. Her 
unconditional love and constant encouragement have been absolutely essential.
````

### PDF page 17 · printed page xvi · b03

````text
I am incredibly grateful to Daniel Kleine and Dmitry Labazkin, whose invaluable 
feedback on the draft chapters and code went far above and beyond. Daniel’s keen eye 
for detail and style, along with Dmitry’s sharp insights into code performance, have 
undoubtedly made this book a smoother and more enjoyable read for all.
````

### PDF page 17 · printed page xvi · b04

````text
I would also like to thank the wonderful team at Manning Publications. Michael Ste­
phens, thank you for the many productive conversations that helped shape the direc­
tion of this book. Dustin Archibald, I greatly appreciate your constructive guidance 
on adhering to Manning’s guidelines, as well as your flexibility in accommodating the 
unique demands of this unconventional from-scratch approach. Special thanks also go 
to Aleksandar Dragosavljevic and Ivan Martinović for their work on layout and format­
ting. Finally, technical editor David Caswell, thank you for your thoughtful and gener­
ous feedback throughout the process. David is an industry-leading consultant focused 
on applying LLMs to journalism. He previously led AI innovation at the BBC, Tribune 
Publishing, and Yahoo!, he publishes peer-reviewed research on AI automation of 
information workflows, and he is a frequent speaker and writer on LLMs in the emerg­
ing AI-mediated information ecosystem.
````

### PDF page 17 · printed page xvi · b05

````text
Finally, I extend my thanks to the reviewers Alejandro Cuevas Rivero, Muhammad 
Ali Shafique, Arun Prakash A, Christopher Brousseau, David Curran, Fabio Montagna, 
Hamza Farooq, Hongming Zheng, Julien Thomazo, Lindo William Khoza, Michael 
Anthony Garcia, Naman Dwivedi, Pere Martra, Pradeep Dasigi, Salvatore Raieli, Sifal 
Klioui, Syed Baqir Ali, Thomas Viehmann, Tianrui Liu, Toni Ramchandani, and Viton 
````

### PDF page 17 · printed page xvi · b06

````text
xvi
````

### PDF page 17 · printed page xvi · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=17|View original page]]

### PDF page 18 · printed page xvii · b01

````text
	
xvii
acknowledgments
	
xvii
````

### PDF page 18 · printed page xvii · b02

````text
Vitanis for their thorough feedback on the drafts. Your keen eyes and insightful com­
ments have been essential in improving the quality of this book.
````

### PDF page 18 · printed page xvii · b03

````text
To everyone who has contributed to this journey, I am sincerely grateful. Your sup­
port, expertise, and dedication have been instrumental in bringing this book to frui­
tion. Thank you!
````

### PDF page 19 · printed page xviii · b01

````text
about this book
````

### PDF page 19 · printed page xviii · b02

````text
Build a Reasoning Model (From Scratch) is a hands-on guide to understanding how mod­
ern reasoning LLMs work by implementing their core techniques yourself. Rather 
than training a base model from the ground up, this book starts with a pretrained open 
source base LLM and shows you how to extend it step by step with reasoning capabil­
ities. Along the way, you will learn how to generate text with a base model, evaluate 
answers with verifiers, improve performance through inference-time scaling, train with 
reinforcement learning, and distill reasoning behavior into smaller models. By the end 
of the book, you will understand how the main reasoning methods fit together in a 
practical LLM development workflow and how to build small but functional reasoning 
systems of your own.
````

### PDF page 19 · printed page xviii · b03

````text
The book takes a code-first approach. The “from scratch” part refers to implement­
ing the reasoning methods yourself so that the underlying mechanics become transpar­
ent. If you are interested in how base LLMs are built and pretrained in detail, my earlier 
book, Build a Large Language Model (From Scratch) (http://mng.bz/M96o), provides that 
foundation, but it is not required for reading this book.
````

### PDF page 19 · printed page xviii · b04

````text
Who should read this book
````

### PDF page 19 · printed page xviii · b05

````text
Build a Reasoning Model (From Scratch) is for machine learning enthusiasts, engineers, 
researchers, students, and software developers who want a practical understanding of 
how reasoning models work and how to implement the main techniques behind them. 
It is written for readers who want to go beyond high-level descriptions and see how 
these systems are built, evaluated, and improved in code.
````

### PDF page 19 · printed page xviii · b06

````text
The most important prerequisite is solid Python experience. Prior exposure to 
machine learning, deep learning, or large language models is helpful, but you do not 
````

### PDF page 19 · printed page xviii · b07

````text
xviii
````

### PDF page 19 · printed page xviii · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=19|View original page]]

### PDF page 20 · printed page xix · b01

````text
	
xix
about this book
	
xix
````

### PDF page 20 · printed page xix · b02

````text
need to be an expert. The book is intended to be approachable for motivated begin­
ners while still offering enough technical depth for experienced practitioners.
````

### PDF page 20 · printed page xix · b03

````text
The book uses math examples frequently because they are practical for reason­
ing research and easy to verify automatically. However, advanced mathematics is not 
required. Familiarity with basic algebra and a general comfort level with vectors and 
matrices is useful, though, to follow some of the code implementations.
````

### PDF page 20 · printed page xix · b04

````text
Some prior PyTorch experience may help you move more quickly through the code, 
but it is not required. The focus of the book is on understanding reasoning methods 
and implementing them clearly, not on mastering every detail of a deep learning frame­
work. Readers who have already read Build a Large Language Model (From Scratch) may 
recognize some broader LLM concepts, but this book is fully self-contained.
````

### PDF page 20 · printed page xix · b05

````text
How this book is organized: A road map
````

### PDF page 20 · printed page xix · b06

````text
This book is organized around a practical development pipeline for reasoning models. 
We’ll begin with a conventional pretrained LLM, add evaluation so that we can mea­
sure progress, and then explore two main ways of improving reasoning: inference-time 
methods and additional training. Because later chapters build directly on the code and 
ideas introduced earlier, the book is best read in sequence.
````

### PDF page 20 · printed page xix · b07

````text
Chapter 1 introduces the practical meaning of reasoning in the context of LLMs. It 
explains how reasoning models differ from conventional LLMs, it reviews the standard 
LLM training pipeline at a high level, and it introduces the main approaches used to 
improve reasoning.
````

### PDF page 20 · printed page xix · b08

````text
Chapter 2 establishes the starting point by loading and using a pretrained base LLM. 
It covers the coding environment, tokenization, step-by-step text generation, and prac­
tical speedups such as key-value caching and model code compilation.
````

### PDF page 20 · printed page xix · b09

````text
Chapter 3 adds evaluation. It shows how to extract final answers reliably, verify cor­
rectness against reference solutions, and build an evaluation pipeline for math-­oriented 
reasoning tasks.
````

### PDF page 20 · printed page xix · b10

````text
With that foundation in place, chapters 4 and 5 focus on inference-time scaling, 
improving reasoning without changing the model weights. Chapter 4 covers prompt-
based reasoning, diverse decoding, and self-consistency. Chapter 5 extends this direc­
tion with self-refinement, simple scoring strategies, confidence estimation, and iterative 
answer improvement.
````

### PDF page 20 · printed page xix · b11

````text
Chapters 6 through 8 implement training-time methods. Chapter 6 introduces rein­
forcement learning for reasoning models, with a focus on reinforcement learning with 
verifiable rewards (RLVR) and Group Relative Policy Optimization (GRPO). Chapter 
7 builds on that implementation by covering practical monitoring, common training-­
failure modes, reward hacking, and useful extensions such as KL regularization and 
response-format rewards. Chapter 8 concludes the main text with distillation, showing 
how to create teacher-generated reasoning datasets, train a smaller student model, and 
evaluate the distilled result.
````

### PDF page 21 · printed page xx · b01

````text
xx
about this book
xx
````

### PDF page 21 · printed page xx · b02

````text
The appendices complement the main chapters. Appendix A provides references 
and further reading, appendix B summarizes the exercise solutions, appendix C pres­
ents the Qwen3 source code used throughout the book, appendix D discusses larger 
LLM variants, appendix E covers batching and throughput-oriented execution, appen­
dix F surveys additional LLM evaluation approaches, and appendix G shows how to 
build a chat interface around the model.
````

### PDF page 21 · printed page xx · b03

````text
About the code 
````

### PDF page 21 · printed page xx · b04

````text
To make it easy to follow along, the code examples in this book are available from the 
Manning book page at https://www.manning.com/books/build-a-reasoning-model
-from-scratch as well as in the companion GitHub repository at https://github.com/
rasbt/reasoning-from-scratch. Solutions to the exercises are summarized in appendix 
B, and the corresponding code files are linked from the chapter folders in the reposi­
tory. You can get executable snippets of code from the liveBook (online) version of this 
book at https://livebook.manning.com/book/build-a-reasoning-model-from-scratch.
````

### PDF page 21 · printed page xx · b05

````text
This book contains many examples of source code both in numbered listings and 
in line with normal text. In both cases, source code is formatted in a fixed-width font 
````

### PDF page 21 · printed page xx · b06

````text
like this to separate it from ordinary text.
````

### PDF page 21 · printed page xx · b07

````text
In many cases, the original source code has been reformatted; we’ve added line 
breaks and reworked indentation to accommodate the available page space in the 
book. Additionally, comments in the source code have often been removed from the 
listings when the code is described in the text. Code annotations accompany many of 
the listings, highlighting important concepts.
````

### PDF page 21 · printed page xx · b08

````text
One of the key goals of this book is accessibility, so the code examples have been 
carefully designed to run efficiently on a regular laptop, without the need for any spe­
cial hardware. But if you do have access to a GPU, certain sections provide helpful tips 
on scaling up the datasets and models to take advantage of that extra power.
````

### PDF page 21 · printed page xx · b09

````text
The code in the main chapters is designed to be approachable and to run on con­
sumer hardware. The inference and evaluation chapters work well on CPUs and GPUs, 
while the training-oriented chapters benefit from access to a GPU if you want to repro­
duce the larger experiments. Throughout the book, we use PyTorch together with a 
pretrained open source Qwen3 model, and appendix C provides the underlying Qwen3 
implementation for readers who want to inspect that code in more detail.
````

### PDF page 21 · printed page xx · b10

````text
liveBook discussion forum
````

### PDF page 21 · printed page xx · b11

````text
Purchase of Build a Reasoning Model (From Scratch) includes free access to liveBook, 
Manning’s online reading platform. Using liveBook’s exclusive discussion features, 
you can attach comments to the book globally or to specific sections or paragraphs. 
It’s a snap to make notes for yourself, ask and answer technical questions, and receive 
help from the author and other users. To access the forum, go to https://livebook
.manning.com/book/build-a-reasoning-model-from-scratch/discussion. 
````

### PDF page 22 · printed page xxi · b01

````text
	
xxi
about this book
	
xxi
````

### PDF page 22 · printed page xxi · b02

````text
Manning’s commitment to our readers is to provide a venue where a meaningful dia­
logue between individual readers and between readers and the author can take place. It 
is not a commitment to any specific amount of participation on the part of the author, 
whose contribution to the forum remains voluntary (and unpaid). We suggest you try 
asking them some challenging questions lest their interest stray! The forum and the 
archives of previous discussions will be accessible from the publisher’s website as long as 
the book is in print.
````

### PDF page 22 · printed page xxi · b03

````text
Other online resources
````

### PDF page 22 · printed page xxi · b04

````text
Interested in the latest AI and large language model (LLM) research trends?
````

### PDF page 22 · printed page xxi · b05

````text
¡ Check out my blog at https://magazine.sebastianraschka.com, where I regularly 
````

### PDF page 22 · printed page xxi · b06

````text
discuss the latest AI research with a focus on LLMs.
````

### PDF page 22 · printed page xxi · b07

````text
Need help getting up to speed with deep learning and PyTorch?
````

### PDF page 22 · printed page xxi · b08

````text
¡ I offer several free courses on my website at https://sebastianraschka.com/
````

### PDF page 22 · printed page xxi · b09

````text
teaching. These resources can help you quickly get up to speed with the latest 
techniques.
````

### PDF page 22 · printed page xxi · b10

````text
Looking for bonus materials related to the book?
````

### PDF page 22 · printed page xxi · b11

````text
¡ Visit the book’s GitHub repository at https://github.com/rasbt/reasoning-from
````

### PDF page 22 · printed page xxi · b12

````text
-scratch to find additional resources and examples to supplement your learning.
````

### PDF page 23 · printed page xxii · b01

````text
about the author
````

### PDF page 23 · printed page xxii · b02

````text
Sebastian Raschka is an LLM Research Engineer with 
over a decade of experience in artificial intelligence. 
His work spans industry and academia, including imple­
menting LLM solutions as a senior engineer at Light­
ning AI, as well as researching and teaching as a statistics 
professor at the University of Wisconsin–Madison.
````

### PDF page 23 · printed page xxii · b03

````text
Sebastian collaborates with industry partners on AI 
solutions and serves on the Open Source Board at Uni­
versity of Wisconsin–Madison. He specializes in LLMs 
and the development of high-performance AI systems, 
with a deep focus on practical, code-driven implemen­
tations. He is the author of the bestselling books Build a Large Language Model (From 
Scratch), as well as Machine Learning with PyTorch and Scikit-Learn, and Machine Learning 
Q and AI.
````

### PDF page 23 · printed page xxii · b04

````text
You can learn more about Sebastian at https://sebastianraschka.com.
````

### PDF page 23 · printed page xxii · b05

````text
xxii
````

### PDF page 23 · printed page xxii · visual evidence

Page inventory records 1 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=23|View original page]]

### PDF page 24 · printed page xxiii · b01

````text
about the cover illustration
````

### PDF page 24 · printed page xxiii · b02

````text
The figure on the cover of Build a Reasoning Model (From Scratch), titled “La Lionne,” or 
“The Lioness,” is taken from a book by Louis Curmer published in 1841. Each illustra­
tion is finely drawn and colored by hand. 
````

### PDF page 24 · printed page xxiii · b03

````text
In those days, it was easy to identify where people lived and what their trade or station 
in life was just by their dress. Manning celebrates the inventiveness and initiative of the 
computer business with book covers based on the rich diversity of regional culture cen­
turies ago, brought back to life by pictures from collections such as this one.
````

### PDF page 24 · printed page xxiii · b04

````text
xxiii
````

### PDF page 24 · printed page xxiii · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=24|View original page]]

### PDF page 25 · printed page unmarked · visual evidence

Page inventory records 0 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=25|View original page]]
