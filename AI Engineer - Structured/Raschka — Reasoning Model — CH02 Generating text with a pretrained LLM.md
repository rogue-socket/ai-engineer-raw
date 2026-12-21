# Generating text with a pretrained LLM

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=43|Original PDF pages 43–81]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Generating text with a pretrained LLM

### PDF page 43 · printed page 18 · b01

````text
Generating text with a 
````

### PDF page 43 · printed page 18 · b02

````text
pretrained LLM
````

### PDF page 43 · printed page 18 · b03

````text
2
````

### PDF page 43 · printed page 18 · b04

````text
This chapter covers
````

### PDF page 43 · printed page 18 · b05

````text
¡ Setting up the code environment for working with 
````

### PDF page 43 · printed page 18 · b06

````text
LLMs
````

### PDF page 43 · printed page 18 · b07

````text
¡ Using a tokenizer to prepare input text for an LLM
````

### PDF page 43 · printed page 18 · b08

````text
¡ The step-by-step process of generating text with 
````

### PDF page 43 · printed page 18 · b09

````text
a pretrained LLM
````

### PDF page 43 · printed page 18 · b10

````text
¡ Caching and compilation techniques for speeding 
````

### PDF page 43 · printed page 18 · b11

````text
up LLM text generation
````

### PDF page 43 · printed page 18 · b12

````text
In the previous chapter, we discussed the difference between conventional large lan­
guage models (LLMs) and reasoning models. We also introduced several techniques 
that can improve the reasoning capabilities of LLMs. These techniques are usually 
applied on top of a conventional (base) LLM.
````

### PDF page 43 · printed page 18 · b13

````text
In this chapter, we’ll lay the groundwork for the upcoming chapters by loading a 
pretrained base model, as shown in figure 2.1. Previously, we discussed how reasoning 
methods are often added after the usual post-training stages. But starting from a base 
model makes it easier to see which capabilities come from the reasoning methods 
````

### PDF page 43 · printed page 18 · b14

````text
18
````

### PDF page 43 · printed page 18 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=43|View original page]]

### PDF page 44 · printed page 19 · b01

````text
	
19
Introducing LLMs for text generation
````

### PDF page 44 · printed page 19 · b02

````text
themselves. The conventional LLM in this chapter is a nonreasoning LLM, and more 
specifically, a pretrained base model rather than an instruction- or preference-­tuned 
assistant.
````

### PDF page 44 · printed page 19 · b03

````text
This chapter: LLM basics
````

### PDF page 44 · printed page 19 · b04

````text
Stage 2: Model evaluation
techniques are essential
for comparing the response
qualities of the various
methods and LLMs we are
developing (chapter 3).
````

### PDF page 44 · printed page 19 · b05

````text
Stage 4: We’ll cover
two main categories of
training techniques to
improve the reasoning
capabilities of LLMs
(chapters 6 to 8).
````

### PDF page 44 · printed page 19 · b06

````text
Stage 3: After the LLM
and evaluation basics,
we’ll explore reasoning-
enhancing techniques
that do not require
training the LLM
(chapters 4 and 5).
````

### PDF page 44 · printed page 19 · b07

````text
Stage 1: We start with
a pretrained LLM as a
base model that we’ll
turn into a reasoning
model (chapter 2).
````

### PDF page 44 · printed page 19 · b08

````text
4
````

### PDF page 44 · printed page 19 · b09

````text
2
````

### PDF page 44 · printed page 19 · b10

````text
Evaluation
````

### PDF page 44 · printed page 19 · b11

````text
Training
techniques
````

### PDF page 44 · printed page 19 · b12

````text
3
````

### PDF page 44 · printed page 19 · b13

````text
1
````

### PDF page 44 · printed page 19 · b14

````text
Conventional
````

### PDF page 44 · printed page 19 · b15

````text
Inference
techniques
````

### PDF page 44 · printed page 19 · b16

````text
LLM
````

### PDF page 44 · printed page 19 · b17

````text
Reinforcement
````

### PDF page 44 · printed page 19 · b18

````text
Benchmark-based
````

### PDF page 44 · printed page 19 · b19

````text
learning
````

### PDF page 44 · printed page 19 · b20

````text
evaluation
````

### PDF page 44 · printed page 19 · b21

````text
Loading pretrained
````

### PDF page 44 · printed page 19 · b22

````text
Advanced text
generation and voting
````

### PDF page 44 · printed page 19 · b23

````text
weights
````

### PDF page 44 · printed page 19 · b24

````text
Judgment-based
````

### PDF page 44 · printed page 19 · b25

````text
Distillation
````

### PDF page 44 · printed page 19 · b26

````text
evaluation
````

### PDF page 44 · printed page 19 · b27

````text
Self-refinement
````

### PDF page 44 · printed page 19 · b28

````text
Text generation
````

### PDF page 44 · printed page 19 · b29

````text
Figure 2.1  The four main stages of developing a reasoning model. This chapter focuses on stage 1: loading a 
conventional LLM and implementing the text generation functionality.
````

### PDF page 44 · printed page 19 · b30

````text
In addition to setting up the coding environment and loading a pretrained LLM, you 
will learn how to use a tokenizer to prepare text input for the model. As shown in fig­
ure 2.1, you will also implement a text generation function, enabling practical use of 
the LLM to generate text. This functionality will be used and improved on in later 
chapters.
````

### PDF page 44 · printed page 19 · b31

````text
2.1	
Introducing LLMs for text generation
````

### PDF page 44 · printed page 19 · b32

````text
The LLM we’ll use in this chapter is a base model that has undergone only pretrain­
ing, but it will already be capable of generating coherent text and, in some cases, of 
following basic instructions. Figure 2.2 summarizes the components of an LLM text 
generation pipeline, and we’ll discuss and implement these steps in more detail later 
in this chapter.
````

### PDF page 44 · printed page 19 · b33

````text
NOTE  By convention, diagrams involving neural networks such as LLMs are 
drawn and read vertically from bottom (inputs) to top (outputs). Arrows indi­
cate the flow of information upward through the model.
````

### PDF page 44 · printed page 19 · visual evidence

Page inventory records 0 embedded image placements and 45 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=44|View original page]]

### PDF page 45 · printed page 20 · b01

````text
20
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 45 · printed page 20 · b02

````text
“Large language models are advanced…”
````

### PDF page 45 · printed page 20 · b03

````text
Output processing steps
````

### PDF page 45 · printed page 20 · b04

````text
LLM-generated output text
A pretrained LLM that can
follow basic instructions
and generate text
````

### PDF page 45 · printed page 20 · b05

````text
LLM
````

### PDF page 45 · printed page 20 · b06

````text
Input preparation steps
User-provided input text
````

### PDF page 45 · printed page 20 · b07

````text
“Explain large language models.”
````

### PDF page 45 · printed page 20 · b08

````text
Figure 2.2  An overview of an LLM generating a response (output text) given a user query (input text)
````

### PDF page 45 · printed page 20 · b09

````text
If you have not coded an LLM or used LLMs programmatically before, this chap­
ter will teach you how the text generation process works. We won’t go deep into 
the internals of an LLM, such as the attention mechanism and other architectural 
components; this is the topic of my other book, Build a Large Language Model (From 
Scratch). Understanding those internals is not required for this book; if you are 
curious, you can learn about them afterwards. This chapter will also be helpful if 
you have already read my other book, since it adds new material on speeding up 
inference and other practical optimizations.
````

### PDF page 45 · printed page 20 · b10

````text
Before we begin implementing the components shown in figure 2.2, including input 
preparation, loading the LLM, and generating text, we first need to set up our coding 
environment. 
````

### PDF page 45 · printed page 20 · b11

````text
2.2	
Setting up the coding environment
````

### PDF page 45 · printed page 20 · b12

````text
We’ll look at two main ways to set up your Python coding environment so you can 
follow along with the examples in this book: a straightforward pip-based setup and a 
````

### PDF page 45 · printed page 20 · b13

````text
uv-based workflow. I recommend reading through this section before deciding which 
option is best for you. If you already have a Python environment set up (with Python 
3.10 or newer), the simplest way to install dependencies is to use Python’s package 
installer (pip) in your terminal. If you have downloaded the code from the publisher’s 
website, use the requirements.txt file to install the Python libraries required for this 
book:
````

### PDF page 45 · printed page 20 · b14

````text
pip install -r requirements.txt
````

### PDF page 45 · printed page 20 · b15

````text
Alternatively, to install the required packages directly without downloading the 
````

### PDF page 45 · printed page 20 · b16

````text
requirements.txt file, use this command:
````

### PDF page 45 · printed page 20 · visual evidence

Page inventory records 0 embedded image placements and 24 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=45|View original page]]

### PDF page 46 · printed page 21 · b01

````text
	
21
Setting up the coding environment
````

### PDF page 46 · printed page 21 · b02

````text
pip install -r https://raw.githubusercontent.com/\
rasbt/reasoning-from-scratch/refs/heads/main/requirements.txt
````

### PDF page 46 · printed page 21 · b03

````text
Python packages used in this chapter
````

### PDF page 46 · printed page 21 · b04

````text
If you prefer to install only the packages used in this chapter, you can start with the 
following command:
````

### PDF page 46 · printed page 21 · b05

````text
pip install torch>=2.10.0 tokenizers>=0.22.2 reasoning-from-scratch 
````

### PDF page 46 · printed page 21 · b06

````text
PyTorch installation can be platform- and hardware-specific, especially if you want 
GPU acceleration. If the preceding command does not install the right build for your 
system, I recommend using the installation selector on the official PyTorch website 
(https://pytorch.org/get-started/locally/) and then installing the remaining pack­
ages separately:
````

### PDF page 46 · printed page 21 · b07

````text
¡ torch refers to PyTorch, a widely used deep learning library that provides tools 
````

### PDF page 46 · printed page 21 · b08

````text
for building and training neural networks.
¡ tokenizers is a library that provides efficient tokenization algorithms used to 
````

### PDF page 46 · printed page 21 · b09

````text
prepare input data for LLMs.
¡ reasoning-from-scratch is a custom library that I developed for this book. It 
````

### PDF page 46 · printed page 21 · b10

````text
includes all the code examples used throughout the chapters, along with addi­
tional utility functions we will be using.
````

### PDF page 46 · printed page 21 · b11

````text
While pip is the canonical way to install Python packages, my preferred way to use 
Python is with the widely recommended uv Python package and project manager 
instead. Like many others, I now recommend uv because it is significantly faster 
and handles dependency resolution more reliably than pip. It also creates isolated 
environments automatically and comes with its own Python executable (but will 
use the system Python if a compatible version is already installed), so it’s a great 
option if you do not have Python installed on your system yet. Figure 2.3 outlines 
the four-step process, from installing uv to getting ready to execute the code in this 
chapter.
````

### PDF page 46 · printed page 21 · b12

````text
Figure 2.3 shows the installation and use of uv in a macOS terminal, but it’s also sup­
ported on Linux and Windows:
````

### PDF page 46 · printed page 21 · b13

````text
1	 To install uv, run the installer for your OS from the official website: https://docs
.astral.sh/uv/getting-started/installation/.
````

### PDF page 46 · printed page 21 · b14

````text
2	 Next, clone the GitHub repo:
````

### PDF page 46 · printed page 21 · b15

````text
git clone --depth 1 https://github.com/rasbt/reasoning-from-scratch.git
````

### PDF page 46 · printed page 21 · b16

````text
Here, the --depth 1 option tells git to perform a shallow clone, which means it 
only downloads the latest version of the code without the full version history. This 
makes the download faster and uses less space.
````

### PDF page 46 · printed page 21 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=46|View original page]]

### PDF page 47 · printed page 22 · b01

````text
22
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 47 · printed page 22 · b02

````text
1. Install uv and
    Python interpreter
````

### PDF page 47 · printed page 22 · b03

````text
2. Clone GitHub
    repository
````

### PDF page 47 · printed page 22 · b04

````text
3. Navigate into
    cloned directory
4. Starting a JupyterLab notebook
    environment will install the
    necessary dependencies
````

### PDF page 47 · printed page 22 · b05

````text
Figure 2.3  Installing and using the uv Python package and project manager via the macOS terminal
````

### PDF page 47 · printed page 22 · b06

````text
If you don’t have git installed, you can manually download the source code repos­
itory from the publisher’s website or by opening this link in your browser: https://
github.com/rasbt/reasoning-from-scratch/archive/refs/heads/main.zip (unzip 
it after downloading).
````

### PDF page 47 · printed page 22 · b07

````text
3	 In the terminal, navigate to the reasoning-from-scratch folder.
````

### PDF page 47 · printed page 22 · b08

````text
4	 Inside the reasoning-from-scratch folder, execute
````

### PDF page 47 · printed page 22 · b09

````text
uv run jupyter lab
````

### PDF page 47 · printed page 22 · b10

````text
This command launches JupyterLab, where you can open a blank Jupyter note­
book to type and run code, or you can open the chapter 2 notebook that contains 
all the code covered in this chapter. (You don’t need to create or activate a virtual 
environment first.)
````

### PDF page 47 · printed page 22 · b11

````text
Python script files can be executed via uv run script-name.py. This command also sets 
up a local virtual environment (usually inside an invisible .venv/ folder) and auto­
matically installs all dependencies from the pyproject.toml file in the reasoning-­from
````

### PDF page 47 · printed page 22 · b12

````text
-scratch folder, so manually installing code dependencies via the requirements file is 
not needed. However, if you plan to install additional packages, you can use the follow­
ing command:
````

### PDF page 47 · printed page 22 · b13

````text
uv add packagename
````

### PDF page 47 · printed page 22 · visual evidence

Page inventory records 3 embedded image placements and 12 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=47|View original page]]

### PDF page 48 · printed page 23 · b01

````text
	
23
Understanding hardware needs and recommendations
````

### PDF page 48 · printed page 23 · b02

````text
The supplementary code repository contains additional installation instructions and 
details inside the ch02 subfolder if you need them.
````

### PDF page 48 · printed page 23 · b03

````text
2.3	
Understanding hardware needs and recommendations
````

### PDF page 48 · printed page 23 · b04

````text
You may have heard that training LLMs is very expensive. For leading LLM companies, 
it is not uncommon to spend anywhere from $1–$10 million on the low end to more 
than $50 million on the high end in compute costs to train a new base-model LLM 
before adding any reasoning techniques.
````

### PDF page 48 · printed page 23 · b05

````text
For example, the DeepSeek V3 model, which serves as the base checkpoint for the 
DeepSeek R1 reasoning system, was trained on 2,048 NVIDIA H800 GPUs for about 
11 weeks at an estimated cost of US$5.5 million. (DeepSeek V3 is one of the few recent 
models with a fully transparent compute disclosure.) According to the technical report, 
the final training run used 14.8 million GPU-hours of compute. The energy usage was 
roughly 620 MWh, about the amount of electricity an average American household 
uses in 55 years.
````

### PDF page 48 · printed page 23 · b06

````text
These resource requirements and the high price tag would make developing an 
LLM unfeasible for me and most readers. Instead, we will use a relatively small (but 
capable) pretrained LLM, on top of which we’ll implement reasoning techniques. This 
smaller LLM is a scaled-down version that otherwise follows the same architecture as 
contemporary state-of-the-art models. The reasoning methods that we’ll apply are the 
same as those used by larger LLMs. The difference is that the smaller LLM will let us 
explore these methods in a budget-friendly way.
````

### PDF page 48 · printed page 23 · b07

````text
As an analogy, imagine you are curious to learn how cars work. If you are new 
to cars, you probably wouldn’t start out building an expensive Ferrari right away. 
Instead, you would start with a more basic car, like a Volkswagen Beetle, which will 
still teach you a lot about how engines and transmissions work. In fact, I would even 
say that working on a simpler car would help you better understand how the engine 
and transmission work because it doesn’t have the complicated refinements of a more 
expensive car.
````

### PDF page 48 · printed page 23 · b08

````text
While we’ll use a relatively small model in this book, using, developing, and applying 
the reasoning techniques are still computationally intensive. The techniques in later 
chapters, such as chapters 5–8, will benefit from a GPU. You can check whether your 
computer has a PyTorch-supported GPU by running the following PyTorch code in 
Python:
````

### PDF page 48 · printed page 23 · b09

````text
import torch
 
print(f"PyTorch version {torch.__version__}")
 
if torch.cuda.is_available():
    print(f"CUDA/ROCm GPU: {torch.cuda.get_device_name(0)}")
 
elif torch.xpu.is_available():
````

### PDF page 49 · printed page 24 · b01

````text
24
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 49 · printed page 24 · b02

````text
    print(f"Intel GPU: {torch.xpu.get_device_name(0)}")
 
elif torch.backends.mps.is_available():
    print("Apple Silicon GPU")
 
else:
    print("Only CPU")
````

### PDF page 49 · printed page 24 · b03

````text
Depending on your machine, the code may return the following results:
````

### PDF page 49 · printed page 24 · b04

````text
PyTorch version 2.10.0
Only CPU
````

### PDF page 49 · printed page 24 · b05

````text
Don’t worry if your machine does not have a GPU to run the code. Chapters 2–5 can 
be run in a reasonable time on a CPU. For some chapters, the code will automatically 
use an NVIDIA GPU if one is available; otherwise, it will run on the CPU (or an Apple 
Silicon GPU if recommended for a particular section or chapter). I will provide more 
information in the relevant sections and chapters.  
````

### PDF page 49 · printed page 24 · b06

````text
NOTE  If you want GPU acceleration and are unsure which PyTorch build 
to install, use the official PyTorch install selector (https://pytorch.org/­get
-started) to choose the correct CPU, CUDA, or ROCm build for your system. 
For this book, any recent supported PyTorch CUDA build is fine.
````

### PDF page 49 · printed page 24 · b07

````text
Like many other AI researchers who work on and with LLMs daily, I don’t have 
a machine with the necessary GPU hardware to train LLMs at home, so I use cloud 
resources instead. If you are looking for cloud provider options, my personal pref­
erence is Lightning AI Studio (https://lightning.ai/) because of its ease of use and 
feature support, as shown in figure 2.4. Google Colab (https://colab.research.google
.com/) is another good choice.
````

### PDF page 49 · printed page 24 · b08

````text
As of this writing, Lightning AI also offers users free compute credits after the sign-up 
and verification process, and these can be used for the different GPU choices shown in 
figure 2.4. (As I’ve mentioned, a GPU is not needed for this chapter, but if you want to 
use one, the L4 GPU is more than sufficient.)
````

### PDF page 49 · printed page 24 · b09

````text
NOTE  For disclosure: I helped build and launch the Lightning AI platform 
in 2023, but I no longer have any financial interest in the company. I am not 
sponsored to recommend it, and I pay for it myself. I use it because I find it the 
most convenient option. It supports multiple types of GPUs, allows easy switch­
ing between them and back to CPU to save costs, and lets me pause or resume 
environments without redoing the setup.
````

### PDF page 49 · printed page 24 · b10

````text
The supplementary code repository contains additional GPU platform recommenda­
tions inside the ch02 subfolder.
````

### PDF page 50 · printed page 25 · b01

````text
	
25
Preparing input texts for LLMs
````

### PDF page 50 · printed page 25 · b02

````text
Switches between CPU and GPU
````

### PDF page 50 · printed page 25 · b03

````text
Supports both Python scripts
and Jupyter notebooks
````

### PDF page 50 · printed page 25 · b04

````text
Terminal
access
````

### PDF page 50 · printed page 25 · b05

````text
Different GPU choices
````

### PDF page 50 · printed page 25 · b06

````text
Figure 2.4  An overview of the Lightning AI GPU cloud platform in a web browser. The interface supports 
Python scripts, Jupyter notebooks, and terminal access, and it lets users switch between CPU and various GPU 
types based on their compute needs. (Colors were inverted and the image was converted to grayscale for print 
reproduction.)
````

### PDF page 50 · printed page 25 · b07

````text
Using PyTorch
````

### PDF page 50 · printed page 25 · b08

````text
In this section, we imported and used the PyTorch library, which is currently the 
most widely used general-purpose library. We will use it throughout this book to run 
and train LLMs, including the reasoning methods we will develop. If you are new 
to PyTorch, I recommend reading my “PyTorch in One Hour: From Tensors to Train­
ing Neural Networks on Multiple GPUs” tutorial to get the most out of this book. 
It is freely available on my website at https://sebastianraschka.com/teaching/
pytorch-1h.
````

### PDF page 50 · printed page 25 · b09

````text
2.4	
Preparing input texts for LLMs
````

### PDF page 50 · printed page 25 · b10

````text
Let’s now explore how we can use a tokenizer to process input and output text for an 
LLM. Tokenizers are essential because every prompt, reasoning trace, and generated 
answer ultimately has to be represented as token IDs before the model can process 
them. Figure 2.5 provides a more detailed view of the input and output preparation 
steps shown earlier in figure 2.2 .
````

### PDF page 50 · printed page 25 · visual evidence

Page inventory records 1 embedded image placements and 11 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=50|View original page]]

### PDF page 51 · printed page 26 · b01

````text
26
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 51 · printed page 26 · b02

````text
“Large language models are advanced…”
````

### PDF page 51 · printed page 26 · b03

````text
LLM-generated text:
````

### PDF page 51 · printed page 26 · b04

````text
Tokenized text:
````

### PDF page 51 · printed page 26 · b05

````text
...
language
models
are
advanced
Large
````

### PDF page 51 · printed page 26 · b06

````text
Output preparation:
Use the tokenizer’s
decode method to
convert token IDs
into text.
````

### PDF page 51 · printed page 26 · b07

````text
Output token IDs:
````

### PDF page 51 · printed page 26 · b08

````text
...
20286
4128
4119
525
10847
````

### PDF page 51 · printed page 26 · b09

````text
LLM
````

### PDF page 51 · printed page 26 · b10

````text
Given a sequence of input token IDs,
the LLM generates a response as
a series of output token IDs.
````

### PDF page 51 · printed page 26 · b11

````text
Input token IDs:
````

### PDF page 51 · printed page 26 · b12

````text
840
20772
3460
4128
4119
13
````

### PDF page 51 · printed page 26 · b13

````text
Tokenized text:
````

### PDF page 51 · printed page 26 · b14

````text
plain
large
language
models
Ex
.
````

### PDF page 51 · printed page 26 · b15

````text
Input preparation:
Use the tokenizer’s
encode method to
convert text into
token IDs.
````

### PDF page 51 · printed page 26 · b16

````text
“Explain large language models.”
````

### PDF page 51 · printed page 26 · b17

````text
User-provided input text:
````

### PDF page 51 · printed page 26 · b18

````text
Figure 2.5  A simplified illustration of how an LLM receives input data and generates output. The user-provided 
text is tokenized into IDs using the tokenizer’s encode method, which are then processed by the LLM to generate 
output token IDs. These are decoded back into human-readable text using the tokenizer’s decode method.
````

### PDF page 51 · printed page 26 · b19

````text
To see how this works in practice, we’ll begin by loading a tokenizer from this book’s 
````

### PDF page 51 · printed page 26 · b20

````text
reasoning-from-scratch Python package (installed in section 2.2). To download the 
tokenizer files (corresponding to the Qwen3 0.6B base LLM), run this command:
````

### PDF page 51 · printed page 26 · b21

````text
from reasoning_from_scratch.qwen3 import download_qwen3_small
download_qwen3_small(kind="base", tokenizer_only=True, out_dir="qwen3")
````

### PDF page 51 · printed page 26 · b22

````text
This will display a progress bar:
````

### PDF page 51 · printed page 26 · b23

````text
tokenizer-base.json: 100% (6 MiB / 6 MiB)
````

### PDF page 51 · printed page 26 · b24

````text
The command downloads the tokenizer-base.json file (approximately 6 MB in size) 
and saves it in a qwen3 subdirectory.
````

### PDF page 51 · printed page 26 · b25

````text
Now we can load the tokenizer settings from the tokenizer file into Qwen3Tokenizer:
````

### PDF page 51 · printed page 26 · b26

````text
from pathlib import Path
from reasoning_from_scratch.qwen3 import Qwen3Tokenizer
 
tokenizer_path = Path("qwen3") / "tokenizer-base.json"
tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
````

### PDF page 51 · printed page 26 · visual evidence

Page inventory records 0 embedded image placements and 79 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=51|View original page]]

### PDF page 52 · printed page 27 · b01

````text
	
27
Preparing input texts for LLMs
````

### PDF page 52 · printed page 27 · b02

````text
Since we have not loaded the LLM yet (the central component in figure 2.5), we will 
start with a simpler dry run using just the tokenizer. Specifically, we will do a tokeniza­
tion round trip: encode a text into token IDs and then decode those IDs back to text, 
as illustrated in figure 2.6.
````

### PDF page 52 · printed page 27 · b03

````text
Regenerate the original
input from token IDs.
````

### PDF page 52 · printed page 27 · b04

````text
User-provided input text:
“Explain large language models.”
````

### PDF page 52 · printed page 27 · b05

````text
Tokenized text:
plain
large
language
models
Ex
.
````

### PDF page 52 · printed page 27 · b06

````text
Use the tokenizer’s
decode method
to convert token
IDs into text.
````

### PDF page 52 · printed page 27 · b07

````text
Input token IDs:
840
20772
3460
4128
4119
13
````

### PDF page 52 · printed page 27 · b08

````text
.
````

### PDF page 52 · printed page 27 · b09

````text
Tokenized text:
plain
large
language
models
Ex
````

### PDF page 52 · printed page 27 · b10

````text
Use the tokenizer’s
encode method to
convert text into
token IDs.
````

### PDF page 52 · printed page 27 · b11

````text
User-provided input text:
````

### PDF page 52 · printed page 27 · b12

````text
“Explain large language models.”
````

### PDF page 52 · printed page 27 · b13

````text
Figure 2.6  The round-trip tokenization process using a tokenizer. The user-provided input text is first converted 
into token IDs using the encode method and then reconstructed into the original text using the decode 
method.
````

### PDF page 52 · printed page 27 · b14

````text
The following code snippet implements the encoding process shown at the bottom of 
figure 2.6:
````

### PDF page 52 · printed page 27 · b15

````text
prompt = "Explain large language models."
input_token_ids_list = tokenizer.encode(prompt)
````

### PDF page 52 · printed page 27 · b16

````text
The following code implements the decoding process, converting the token IDs back 
into text, shown at the top of figure 2.6:
````

### PDF page 52 · printed page 27 · b17

````text
text = tokenizer.decode(input_token_ids_list)
print(text)
````

### PDF page 52 · printed page 27 · visual evidence

Page inventory records 0 embedded image placements and 70 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=52|View original page]]

### PDF page 53 · printed page 28 · b01

````text
28
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 53 · printed page 28 · b02

````text
Based on the following printed result, we can see that the tokenizer reconstructed the 
original input prompt from the token IDs:
````

### PDF page 53 · printed page 28 · b03

````text
'Explain large language models.'
````

### PDF page 53 · printed page 28 · b04

````text
Before we move on to the LLM, let’s take a look at the token IDs generated by the 
````

### PDF page 53 · printed page 28 · b05

````text
encode method. The following code prints each token ID and its corresponding 
decoded string to illustrate how the tokenizer works:
````

### PDF page 53 · printed page 28 · b06

````text
for i in input_token_ids_list:
    print(f"{i} --> {tokenizer.decode([i])}")
````

### PDF page 53 · printed page 28 · b07

````text
The output is as follows:
````

### PDF page 53 · printed page 28 · b08

````text
840 --> Ex
20772 --> plain
3460 -->  large
4128 -->  language
4119 -->  models
13 --> .
````

### PDF page 53 · printed page 28 · b09

````text
As you can see in the output, the original text is split into six token IDs. Each token 
represents a word or subword, depending on how the tokenizer segments the input.
````

### PDF page 53 · printed page 28 · b10

````text
For example, “Explain” was split into two separate tokens, “Ex” and “plain.” This is 
because the tokenizer algorithm uses a subword-based method called byte pair encoding 
(BPE). BPE can represent both common and rare words using a mix of full words and 
subword units. Spaces are also often included in tokens (for example, “ large”), which 
helps the LLM detect word boundaries.
````

### PDF page 53 · printed page 28 · b11

````text
The Qwen3Tokenizer has a vocabulary of about 151,000 tokens, which is relatively 
large as of this writing (for comparison, early GPT-2 has a vocabulary of approximately 
50,000 tokens, and Llama 3 has a vocabulary of approximately 128,000 tokens).
A larger vocabulary in a language model increases the model’s size because the embed­
ding and output layers must store more token representations. It can also increase the 
per-token compute cost of producing next-token probabilities. A larger vocabulary also 
allows more words to be represented as single tokens rather than being split into sub­
word components, which can reduce sequence length. For example, splitting a word like 
“Explain” into “Ex” and “plain” results in more input tokens. More tokens lead to longer 
input sequences, which increases processing time and resource usage. The tradeoff is 
between a larger vocabulary with a somewhat higher per-token cost and a smaller vocab­
ulary that often produces longer token sequences. For instance, doubling the number of 
tokens in a sequence can roughly double the computational cost of running the model, 
since the model has to process and generate more tokens overall.
````

### PDF page 53 · printed page 28 · b12

````text
Unfortunately, the details of tokenizers and their implementations are outside the 
scope of this book. If you’re interested, you can find additional resources, including my 
from-scratch implementation, in appendix A.
````

### PDF page 54 · printed page 29 · b01

````text
	
29
Loading pretrained models
````

### PDF page 54 · printed page 29 · b02

````text
Exercise 2.1: Encoding unknown words
````

### PDF page 54 · printed page 29 · b03

````text
Experiment with the tokenizer to see if and how it handles unknown words. To do 
this, get creative and make up words that don’t exist. Also, if you speak multiple lan­
guages, try to encode words in a language other than English.
````

### PDF page 54 · printed page 29 · b04

````text
2.5	
Loading pretrained models
````

### PDF page 54 · printed page 29 · b05

````text
In the previous section, we loaded and familiarized ourselves with the tokenizer, which 
prepares the input data for an LLM and converts LLM outputs back into human-­
readable text. In this section, we’ll load the LLM itself with its pretrained weights, as 
shown in figure 2.7. Once this base model is in place, the following chapters will build 
directly on it by evaluating it, prompting it in different ways, and eventually training it 
into a stronger reasoning model.
````

### PDF page 54 · printed page 29 · b06

````text
Stage 4: Reasoning
````

### PDF page 54 · printed page 29 · b07

````text
Stage 2: Measuring
````

### PDF page 54 · printed page 29 · b08

````text
performance
````

### PDF page 54 · printed page 29 · b09

````text
with training
(chapters 6 to 8)
````

### PDF page 54 · printed page 29 · b10

````text
(chapter 3)
````

### PDF page 54 · printed page 29 · b11

````text
Stage 3: Reasoning
````

### PDF page 54 · printed page 29 · b12

````text
Stage 1: LLM
````

### PDF page 54 · printed page 29 · b13

````text
4
````

### PDF page 54 · printed page 29 · b14

````text
without training
(chapters 4 and 5)
````

### PDF page 54 · printed page 29 · b15

````text
basics
(chapter 2)
````

### PDF page 54 · printed page 29 · b16

````text
Evaluation
2
````

### PDF page 54 · printed page 29 · b17

````text
Training
techniques
````

### PDF page 54 · printed page 29 · b18

````text
1
3
````

### PDF page 54 · printed page 29 · b19

````text
Conventional
````

### PDF page 54 · printed page 29 · b20

````text
LLM
````

### PDF page 54 · printed page 29 · b21

````text
Inference
techniques
````

### PDF page 54 · printed page 29 · b22

````text
Reinforcement
````

### PDF page 54 · printed page 29 · b23

````text
Benchmark-based
````

### PDF page 54 · printed page 29 · b24

````text
learning
````

### PDF page 54 · printed page 29 · b25

````text
evaluation
````

### PDF page 54 · printed page 29 · b26

````text
Loading pretrained
````

### PDF page 54 · printed page 29 · b27

````text
Advanced text
generation and voting
````

### PDF page 54 · printed page 29 · b28

````text
weights
````

### PDF page 54 · printed page 29 · b29

````text
Judgment-based
````

### PDF page 54 · printed page 29 · b30

````text
Distillation
````

### PDF page 54 · printed page 29 · b31

````text
evaluation
````

### PDF page 54 · printed page 29 · b32

````text
Self-refinement
````

### PDF page 54 · printed page 29 · b33

````text
Text generation
````

### PDF page 54 · printed page 29 · b34

````text
This section
````

### PDF page 54 · printed page 29 · b35

````text
Figure 2.7  An overview of the four key stages in developing a reasoning model in this book. This section focuses 
on loading a pretrained LLM in stage 1.
````

### PDF page 54 · printed page 29 · b36

````text
This book uses Qwen3 0.6B as its pretrained base model. The “0.6B” in the name indi­
cates that the model contains approximately 0.6 billion weight parameters.
````

### PDF page 54 · printed page 29 · b37

````text
Why use Qwen3? After carefully evaluating several open-weight base models, I chose 
Qwen3 0.6B for the following reasons:
````

### PDF page 54 · printed page 29 · b38

````text
¡ For this book, we want a small yet capable open-weight model (open-weight mod­
````

### PDF page 54 · printed page 29 · b39

````text
els are models whose trained weights are publicly downloadable) that can run on 
consumer hardware.
````

### PDF page 54 · printed page 29 · b40

````text
¡ Qwen3 offers both a base model (the focus of our reasoning model develop­
````

### PDF page 54 · printed page 29 · b41

````text
ment) and an official reasoning variant that we can use as a reference for evalua­
tion purposes.
````

### PDF page 54 · printed page 29 · visual evidence

Page inventory records 0 embedded image placements and 38 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=54|View original page]]

### PDF page 55 · printed page 30 · b01

````text
30
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 55 · printed page 30 · b02

````text
NOTE  The canonical spelling of “Qwen3” does not include whitespace, 
whereas, for example, “Llama 3” does.
````

### PDF page 55 · printed page 30 · b03

````text
In the spirit of building things “from scratch,” this book uses a custom reimplementa­
tion of Qwen3 that I wrote in pure PyTorch and that is entirely independent of exter­
nal LLM libraries. The emphasis of this reimplementation is on code readability and 
tweakability in case you want to modify it later for your own experiments. Despite being 
built from scratch, this implementation remains fully compatible with the original pre­
trained Qwen3 model weights.
````

### PDF page 55 · printed page 30 · b04

````text
This book does not cover the Qwen3 code implementation in depth. That topic 
alone would fill a separate book, similar to my Build a Large Language Model (From Scratch) 
book. Instead, this book focuses on implementing reasoning methods on top of a base 
model, in this case, Qwen3. If you’re interested in more details about Qwen3 and the 
model code, see appendix C.
````

### PDF page 55 · printed page 30 · b05

````text
NOTE  This reimplemented Qwen3 LLM runs entirely locally, just like any other 
neural network implemented in PyTorch. There are no server-side components 
or external API calls involved. All model usage happens on your own machine, 
and your data stays on your device. If you are concerned about privacy, the setup 
we are using ensures full control over both the LLM inputs and outputs.
````

### PDF page 55 · printed page 30 · b06

````text
Before we load the model, we can specify the device we are going to use, namely, a CPU 
or GPU. The code in the following listing automatically selects the best available device.
````

### PDF page 55 · printed page 30 · b07

````text
Listing 2.1  Get the device automatically
````

### PDF page 55 · printed page 30 · b08

````text
def get_device(enable_tensor_cores=True):
    if torch.cuda.is_available():
        device = torch.device("cuda")
        print("Using NVIDIA CUDA GPU")
        
        if enable_tensor_cores:
            major, minor = map(int, torch.__version__.split(".")[:2])
            if (major, minor) >= (2, 9):
                torch.backends.cuda.matmul.fp32_precision = "tf32"
                torch.backends.cudnn.conv.fp32_precision = "tf32"
            else:
                torch.backends.cuda.matmul.allow_tf32 = True
                torch.backends.cudnn.allow_tf32 = True
 
    elif torch.backends.mps.is_available():
        device = torch.device("mps")
        print("Using Apple Silicon GPU (MPS)")
 
    elif torch.xpu.is_available():
        device = torch.device("xpu")
        print("Using Intel GPU")
 
    else:
````

### PDF page 55 · printed page 30 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=55|View original page]]

### PDF page 56 · printed page 31 · b01

````text
	
31
Loading pretrained models
````

### PDF page 56 · printed page 31 · b02

````text
        device = torch.device("cpu")
        print("Using CPU")
 
    return device
````

### PDF page 56 · printed page 31 · b03

````text
Note that if you have a modern NVIDIA GPU (based on the Ampere architecture 
or newer), the get_device() function automatically enables Tensor Cores for faster 
matrix multiplications when enable_tensor_cores=True. This can slightly change 
floating-point rounding, but it does not noticeably affect results in this book, and the 
speed advantage on newer cards is worth it. On non-NVIDIA devices, these settings are 
ignored.
````

### PDF page 56 · printed page 31 · b04

````text
Using the code from listing 2.1, we can obtain the device as follows:
````

### PDF page 56 · printed page 31 · b05

````text
device = get_device()
````

### PDF page 56 · printed page 31 · b06

````text
While GPUs generally provide substantial speed and performance gains, it can be 
helpful to run the remaining code in this chapter on the CPU for compatibility and 
debugging. You can temporarily override the automatic selection by explicitly setting 
the device:
````

### PDF page 56 · printed page 31 · b07

````text
device = torch.device("cpu")
````

### PDF page 56 · printed page 31 · b08

````text
After you’ve finished the chapter and verified that the code works properly on the 
CPU, you can remove or comment out the manual override and rerun the code. If 
your system has a GPU, you should then see better performance.
````

### PDF page 56 · printed page 31 · b09

````text
NOTE  The code in the remainder of this chapter was executed on a Mac Mini 
with an Apple M4 CPU. Performance comparisons with the Apple Silicon M4 
GPU and the NVIDIA H100 GPU are included at the end of the chapter.
````

### PDF page 56 · printed page 31 · b10

````text
Before we load the model and put it onto the selected device, we first need to down­
load the weights for Qwen3 0.6B. These files are required to initialize the pretrained 
model correctly. In the previous section, we called the download_qwen3_small() func­
tion with tokenizer_only=True to download only the tokenizer files. Here, we’ll use 
the same function but set tokenizer_only=False so that the model weights are down­
loaded as well:
````

### PDF page 56 · printed page 31 · b11

````text
download_qwen3_small(kind="base", tokenizer_only=False, out_dir="qwen3")
````

### PDF page 56 · printed page 31 · b12

````text
The output is as follows:
````

### PDF page 56 · printed page 31 · b13

````text
qwen3-0.6B-base.pth: 100% (1433 MiB / 1433 MiB)
✓ qwen3/tokenizer-base.json already up-to-date
````

### PDF page 56 · printed page 31 · b14

````text
(There is a checkmark next to the tokenizer because we already downloaded it in the 
previous section.)
````

### PDF page 57 · printed page 32 · b01

````text
32
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 57 · printed page 32 · b02

````text
Now that we’ve downloaded the model weights, we can instantiate a Qwen3Model class 
and load the pretrained weights via PyTorch’s load_state_dict method:
````

### PDF page 57 · printed page 32 · b03

````text
from reasoning_from_scratch.qwen3 import Qwen3Model, QWEN_CONFIG_06_B
 
model_path = Path("qwen3") / "qwen3-0.6B-base.pth"
model = Qwen3Model(QWEN_CONFIG_06_B)  
model.load_state_dict(torch.load(model_path))  
model.to(device)  
````

### PDF page 57 · printed page 32 · b04

````text
Instantiate a Qwen3 model 
with random weights as 
placeholders.
````

### PDF page 57 · printed page 32 · b05

````text
Load the pretrained 
weights into the model.
Transfer the model to the 
designated device (e.g., “cuda”).
````

### PDF page 57 · printed page 32 · b06

````text
Note that if the device setting is "cpu", the model.to(device) operation is skipped 
because the model already resides in CPU memory by default.
````

### PDF page 57 · printed page 32 · b07

````text
After executing the preceding code, you should see the following output. (If you are 
not running the code in an interactive environment like a Jupyter notebook, you will 
have to run print(model) to see the output.)
````

### PDF page 57 · printed page 32 · b08

````text
Qwen3Model(
  (tok_emb): Embedding(151936, 1024)
  (trf_blocks): ModuleList(
    (0-27): 28 x TransformerBlock(
      (att): GroupedQueryAttention(
        (W_query): Linear(in_features=1024, out_features=2048, bias=False)
        (W_key): Linear(in_features=1024, out_features=1024, bias=False)
        (W_value): Linear(in_features=1024, out_features=1024, bias=False)
        (out_proj): Linear(in_features=2048, out_features=1024, bias=False)
        (q_norm): RMSNorm()
        (k_norm): RMSNorm()
      )
      (ff): FeedForward(
        (fc1): Linear(in_features=1024, out_features=3072, bias=False)
        (fc2): Linear(in_features=1024, out_features=3072, bias=False)
        (fc3): Linear(in_features=3072, out_features=1024, bias=False)
      )
      (norm1): RMSNorm()
      (norm2): RMSNorm()
    )
  )
  (final_norm): RMSNorm()
  (out_head): Linear(in_features=1024, out_features=151936, bias=False)
)
````

### PDF page 57 · printed page 32 · b09

````text
This output is a summary of the Qwen3 0.6B base model architecture, as printed by 
PyTorch. It highlights the model’s core components: an embedding layer, a stack of 
28 transformer blocks, and a final linear projection head. Each transformer block 
includes a grouped-query attention mechanism and a multilayer feed-forward net­
work, along with normalization layers throughout.
````

### PDF page 57 · printed page 32 · b10

````text
These components are also illustrated in figure 2.8 for readers familiar with LLM 
architectures, but a detailed understanding of this architecture is not required for this 
````

### PDF page 57 · printed page 32 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=57|View original page]]

### PDF page 58 · printed page 33 · b01

````text
	
33
Loading pretrained models
````

### PDF page 58 · printed page 33 · b02

````text
“Large language models are advanced…”
````

### PDF page 58 · printed page 33 · b03

````text
Output processing steps
````

### PDF page 58 · printed page 33 · b04

````text
Linear output layer
````

### PDF page 58 · printed page 33 · b05

````text
Final RMSNorm
````

### PDF page 58 · printed page 33 · b06

````text
+
````

### PDF page 58 · printed page 33 · b07

````text
Feed forward
````

### PDF page 58 · printed page 33 · b08

````text
Feed forward is a
mini neural network
composed of linear
layer and nonlinear
activation functions.
````

### PDF page 58 · printed page 33 · b09

````text
RMSNorm 2
````

### PDF page 58 · printed page 33 · b10

````text
Q/K RMSNorm
````

### PDF page 58 · printed page 33 · b11

````text
+
````

### PDF page 58 · printed page 33 · b12

````text
Grouped-query
````

### PDF page 58 · printed page 33 · b13

````text
attention
````

### PDF page 58 · printed page 33 · b14

````text
Additional
normalization
````

### PDF page 58 · printed page 33 · b15

````text
A type of data
normalization layer
````

### PDF page 58 · printed page 33 · b16

````text
RMSNorm 1
````

### PDF page 58 · printed page 33 · b17

````text
28 ×
````

### PDF page 58 · printed page 33 · b18

````text
Arrows depict how
the data flows
through the LLM.
````

### PDF page 58 · printed page 33 · b19

````text
Positional embedding layer
````

### PDF page 58 · printed page 33 · b20

````text
This block is
repeated 28 times.
````

### PDF page 58 · printed page 33 · b21

````text
Token embedding layer
````

### PDF page 58 · printed page 33 · b22

````text
Tokenized text
````

### PDF page 58 · printed page 33 · b23

````text
“Explain large language models.”
````

### PDF page 58 · printed page 33 · b24

````text
Figure 2.8  Overview of the Qwen3 0.6B model architecture, as instantiated earlier. Input text is 
tokenized and passed through an embedding layer, followed by 28 repeated transformer blocks. Each 
block contains grouped-query attention, feed-forward layers, and RMS normalization. The model ends 
with a final normalization and linear output layer. Arrows show the data flow through the model.
````

### PDF page 58 · printed page 33 · visual evidence

Page inventory records 0 embedded image placements and 68 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=58|View original page]]

### PDF page 59 · printed page 34 · b01

````text
34
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 59 · printed page 34 · b02

````text
book. Since we are not modifying the base model itself, but rather building reason­
ing methods on top of it, you can safely treat the architecture as a black box for now. 
If you’re interested, you can find more information on these components, such as 
RMSNorm, in appendix C.
````

### PDF page 59 · printed page 34 · b03

````text
We have now loaded a pretrained model that should be capable of generat­
ing coherent text. In the next section, we’ll code a text generation function that 
feeds tokenized data into the model and returns the output in a human-readable 
format.
````

### PDF page 59 · printed page 34 · b04

````text
2.6	
Understanding the sequential LLM text generation process
````

### PDF page 59 · printed page 34 · b05

````text
Now that we’ve loaded the pretrained LLM, our goal is to write a function that uses the 
LLM to generate text. This function will form the foundation for reasoning-improving 
methods that we’ll implement later in the book, as shown in figure 2.9.
````

### PDF page 59 · printed page 34 · b06

````text
Stage 4: Reasoning
````

### PDF page 59 · printed page 34 · b07

````text
Stage 2: Measuring
````

### PDF page 59 · printed page 34 · b08

````text
performance
````

### PDF page 59 · printed page 34 · b09

````text
with training
(chapters 6 to 8)
````

### PDF page 59 · printed page 34 · b10

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 59 · printed page 34 · b11

````text
Stage 1: LLM basics
````

### PDF page 59 · printed page 34 · b12

````text
4
````

### PDF page 59 · printed page 34 · b13

````text
2
````

### PDF page 59 · printed page 34 · b14

````text
without training
(chapters 4 and 5)
````

### PDF page 59 · printed page 34 · b15

````text
(chapter 2)
````

### PDF page 59 · printed page 34 · b16

````text
Evaluation
````

### PDF page 59 · printed page 34 · b17

````text
Training
techniques
````

### PDF page 59 · printed page 34 · b18

````text
3
````

### PDF page 59 · printed page 34 · b19

````text
1
````

### PDF page 59 · printed page 34 · b20

````text
Conventional
````

### PDF page 59 · printed page 34 · b21

````text
LLM
````

### PDF page 59 · printed page 34 · b22

````text
Inference
techniques
````

### PDF page 59 · printed page 34 · b23

````text
Reinforcement
````

### PDF page 59 · printed page 34 · b24

````text
Benchmark-based
````

### PDF page 59 · printed page 34 · b25

````text
learning
````

### PDF page 59 · printed page 34 · b26

````text
evaluation
````

### PDF page 59 · printed page 34 · b27

````text
Loading pretrained
````

### PDF page 59 · printed page 34 · b28

````text
Advanced text
generation and voting
````

### PDF page 59 · printed page 34 · b29

````text
weights
````

### PDF page 59 · printed page 34 · b30

````text
Judgment-based
````

### PDF page 59 · printed page 34 · b31

````text
Distillation
````

### PDF page 59 · printed page 34 · b32

````text
evaluation
````

### PDF page 59 · printed page 34 · b33

````text
Self-refinement
````

### PDF page 59 · printed page 34 · b34

````text
Text generation
````

### PDF page 59 · printed page 34 · b35

````text
In this section, we go over the
main concepts behind how text
generation works.
````

### PDF page 59 · printed page 34 · b36

````text
Figure 2.9  An overview of the four key stages in developing a reasoning model in this book. This section explains 
the main concept behind text generation in LLMs, which will enable us to implement a text generation function that 
uses the pretrained LLM.
````

### PDF page 59 · printed page 34 · b37

````text
You may already know that text generation in LLMs is a sequential process in which 
LLMs generate one word (or token) at a time. This is often also called autoregressive text 
generation. Figure 2.10 presents a broad overview, with one generated output token 
(in the top row) shown at each step as it is fed an input prompt. 
````

### PDF page 59 · printed page 34 · b38

````text
Chatbot interfaces
````

### PDF page 59 · printed page 34 · b39

````text
A chat interface simply wraps the underlying next-token prediction process (shown in 
figure 2.10) in a conversational loop. The chatbot model still predicts one token at 
````

### PDF page 59 · printed page 34 · visual evidence

Page inventory records 0 embedded image placements and 38 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=59|View original page]]

### PDF page 60 · printed page 35 · b01

````text
	
35
Understanding the sequential LLM text generation process
````

### PDF page 60 · printed page 35 · b02

````text
a time, but the system feeds the entire dialogue history back into the model so that 
each new reply feels context aware and coherent from turn to turn. This book focuses 
on single-turn conversations, where the current answer is independent of previous 
answers. If you’re interested, you can find an implementation of a chat interface with 
answer history in appendix G.
````

### PDF page 60 · printed page 35 · b03

````text
2. The next output token
    generated by the model
````

### PDF page 60 · printed page 35 · b04

````text
“Large”
“language”
“models”
“are”
````

### PDF page 60 · printed page 35 · b05

````text
LLM
iteration 1
````

### PDF page 60 · printed page 35 · b06

````text
LLM
iteration 2
````

### PDF page 60 · printed page 35 · b07

````text
LLM
iteration 3
````

### PDF page 60 · printed page 35 · b08

````text
LLM
iteration 4
...
````

### PDF page 60 · printed page 35 · b09

````text
“Explain large language
````

### PDF page 60 · printed page 35 · b10

````text
Explain large language
````

### PDF page 60 · printed page 35 · b11

````text
“Explain large language
````

### PDF page 60 · printed page 35 · b12

````text
“Explain large language
````

### PDF page 60 · printed page 35 · b13

````text
models. Large
````

### PDF page 60 · printed page 35 · b14

````text
models.”
````

### PDF page 60 · printed page 35 · b15

````text
models. Large”
````

### PDF page 60 · printed page 35 · b16

````text
language“
````

### PDF page 60 · printed page 35 · b17

````text
models. Large
language models”
````

### PDF page 60 · printed page 35 · b18

````text
3. The output token is added to
    the input of the previous round.
````

### PDF page 60 · printed page 35 · b19

````text
1. The user-provided
    text input
````

### PDF page 60 · printed page 35 · b20

````text
Figure 2.10  Sequential (autoregressive) text generation in LLMs. At each iteration, the model generates the 
next token based on the input and previously generated tokens, which are cumulatively fed back into the model to 
produce coherent output.
````

### PDF page 60 · printed page 35 · b21

````text
If we zoom in on one of figure 2.10’s iterations, we can see that the LLM processes 
the full input sequence in one forward pass and produces one prediction for each 
input position. This means that if we have six input tokens, the model returns 
six corresponding predictions, as illustrated in figure 2.11. The figure makes the 
position-­by-position structure easy to see, but model outputs are not, in general, 
just the input prompt shifted by one position. Rather, each position produces a dis­
tribution over possible next tokens. For text generation, we only use the prediction 
at the last position, because that’s the one that tells us which new token to append 
next.
````

### PDF page 60 · printed page 35 · b22

````text
Before we implement a text generation function that uses the concept shown in fig­
ure 2.11 in each iteration of the autoregressive text generation process, let’s look at a 
````

### PDF page 60 · printed page 35 · visual evidence

Page inventory records 0 embedded image placements and 55 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=60|View original page]]

### PDF page 61 · printed page 36 · b01

````text
36
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 61 · printed page 36 · b02

````text
New generated token
````

### PDF page 61 · printed page 36 · b03

````text
LLM outputs
````

### PDF page 61 · printed page 36 · b04

````text
plain
...
...
...
...
Large
````

### PDF page 61 · printed page 36 · b05

````text
plain
...
...
...
...
````

### PDF page 61 · printed page 36 · b06

````text
Intermediate
values we discard
````

### PDF page 61 · printed page 36 · b07

````text
20772
...
...
...
...
20286
````

### PDF page 61 · printed page 36 · b08

````text
20772
...
...
...
...
````

### PDF page 61 · printed page 36 · b09

````text
LLM
iteration 1
````

### PDF page 61 · printed page 36 · b10

````text
840
20772
3460
4128
4119
13
````

### PDF page 61 · printed page 36 · b11

````text
LLM inputs
````

### PDF page 61 · printed page 36 · b12

````text
plain
large
language
models
Ex
.
````

### PDF page 61 · printed page 36 · b13

````text
“Explain large language models.”
````

### PDF page 61 · printed page 36 · b14

````text
User-provided prompt
````

### PDF page 61 · printed page 36 · b15

````text
Figure 2.11  The LLM processes the full input sequence and produces one next-token prediction per 
input position. These predictions are conceptually shifted one step ahead because each position predicts 
the following token. The illustration is position aligned for intuition, but the outputs are not literally the 
input prompt shifted by one position. During generation, we keep only the final prediction and use it to 
continue the input prompt one token at a time.
````

### PDF page 61 · printed page 36 · b16

````text
code example that further illustrates figure 2.11. We’ll reuse the “Explain large lan­
guage models.” prompt from section 2.4:
````

### PDF page 61 · printed page 36 · b17

````text
Convert Python 
list into PyTorch 
tensor.
````

### PDF page 61 · printed page 36 · b18

````text
Add an additional 
dimension.
````

### PDF page 61 · printed page 36 · b19

````text
Generate the output.
````

### PDF page 61 · printed page 36 · b20

````text
prompt = "Explain large language models."
input_token_ids_list = tokenizer.encode(prompt)
print(f"Number of input tokens: {len(input_token_ids_list)}")
 
input_tensor = torch.tensor(input_token_ids_list)  
input_tensor_fmt = input_tensor.unsqueeze(0)  
input_tensor_fmt = input_tensor_fmt.to(device)
 
with torch.inference_mode():
    output_tensor = model(input_tensor_fmt)  
output_tensor_fmt = output_tensor.squeeze(0)  
print(f"Formatted Output tensor shape: {output_tensor_fmt.shape}")
````

### PDF page 61 · printed page 36 · b21

````text
Remove the extra dimension.
````

### PDF page 61 · printed page 36 · b22

````text
The preceding code produces the following output:
````

### PDF page 61 · printed page 36 · b23

````text
Number of input tokens: 6
Formatted Output tensor shape: torch.Size([6, 151936])
````

### PDF page 61 · printed page 36 · visual evidence

Page inventory records 0 embedded image placements and 163 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=61|View original page]]

### PDF page 62 · printed page 37 · b01

````text
	
37
Understanding the sequential LLM text generation process
````

### PDF page 62 · printed page 37 · b02

````text
As we can see, we feed six input tokens into the model, which returns a 
6×151,936-­dimensional matrix. The 6 in this matrix corresponds to the six input 
tokens. The second dimension, 151,936, corresponds to the vocabulary size that the 
model supports. For instance, each of the six tokens is represented by a vector with 
151,936 values. We can think of the values in these vectors as scores for each possible 
word in the vocabulary, where the highest score corresponds to the most likely word or 
subword (in the 151,936-entry vocabulary) to be chosen as the generated token.
````

### PDF page 62 · printed page 37 · b03

````text
Squeezing and unsqueezing tensors
````

### PDF page 62 · printed page 37 · b04

````text
Tensors are generalized matrices of n dimensions. Many PyTorch functions and model 
components expect tensors with specific dimensions, so being able to add or remove 
dimensions is important for making data compatible with these operations.
````

### PDF page 62 · printed page 37 · b05

````text
The .squeeze() and .unsqueeze() operations in PyTorch are used to change the 
shape of a tensor by removing or adding dimensions of size 1. This is often useful 
for reshaping a tensor to match what a model expects. For example, a model might 
expect input tensors with two dimensions (e.g., rows and columns) so it can process 
batches of inputs (see appendix E). But if the input is just a row vector, we can use 
.unsqueeze(0) to add an extra dimension and make it compatible:
````

### PDF page 62 · printed page 37 · b06

````text
example = torch.tensor([1, 2, 3]) 
print(example)
print(example.unsqueeze(0))
````

### PDF page 62 · printed page 37 · b07

````text
This returns the following:
````

### PDF page 62 · printed page 37 · b08

````text
tensor([1, 2, 3])
tensor([[1, 2, 3]])
````

### PDF page 62 · printed page 37 · b09

````text
Here, .unsqueeze(0) adds a new dimension at position 0, turning a 1D tensor into a 
2D tensor with shape (1, 3). Conversely, .squeeze(0) removes a dimension of size 
1 from position 0:
````

### PDF page 62 · printed page 37 · b10

````text
example = torch.tensor([[1, 2, 3]]) 
print(example)
print(example.squeeze(0))
````

### PDF page 62 · printed page 37 · b11

````text
This returns the following:
````

### PDF page 62 · printed page 37 · b12

````text
tensor([[1, 2, 3]])
tensor([1, 2, 3])
````

### PDF page 62 · printed page 37 · b13

````text
This is useful when you want to remove extra dimensions that are not needed.
````

### PDF page 62 · printed page 37 · b14

````text
To get the next generated word, we extract the last row of this 6×151,936-­dimensional 
matrix, find the token ID corresponding to the largest score value in this row, and con­
vert this token ID back into text via the tokenizer, as illustrated in figure 2.12.
````

### PDF page 62 · printed page 37 · visual evidence

Page inventory records 0 embedded image placements and 17 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=62|View original page]]

### PDF page 63 · printed page 38 · b01

````text
38
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 63 · printed page 38 · b02

````text
Column index positions
````

### PDF page 63 · printed page 38 · b03

````text
[0]
[1]
[2]
[20286]
[151935]
[151934]
[151933]
````

### PDF page 63 · printed page 38 · b04

````text
tensor([[ 7.4062, 11.4375,  9.2500,  ...,  8.5000, ...,  3.7188,  3.7188,  3.7188],
````

### PDF page 63 · printed page 38 · b05

````text
6×151,936-dimensional
LLM output matrix
````

### PDF page 63 · printed page 38 · b06

````text
       [ 9.5000, 10.6250,  7.3125,  ...,  8.9375, ...,  3.2031,  3.2031,  3.2031],
       [10.8750, 10.0625,  7.5000,  ...,  7.7188, ...,  0.1299,  0.1299,  0.1299],
       [ 7.1875,  9.2500,  6.2188,  ...,  5.3125, ..., -2.0469, -2.0469, -2.0469],
       [11.5625, 13.6250, 10.2500,  ...,  1.0469, ..., 11.6875,  1.0469,  1.0469],
       [ 7.3750,  2.0312,  8.0000,  ..., 20.5000, ..., -2.5469, -2.5469, -2.5469]],
````

### PDF page 63 · printed page 38 · b07

````text
output_tensor_fmt[-1]
````

### PDF page 63 · printed page 38 · b08

````text
The largest value in
this row (vector)
````

### PDF page 63 · printed page 38 · b09

````text
1. Extract the last row
   (corresponds to
   the last token).
````

### PDF page 63 · printed page 38 · b10

````text
[ 7.3750,  2.0312,  8.0000,  ..., 20.5000, ..., -2.5469, -2.5469, -2.5469]
````

### PDF page 63 · printed page 38 · b11

````text
()
torch.argmax()
````

### PDF page 63 · printed page 38 · b12

````text
2. Find the index
   position of the
   largest value.
````

### PDF page 63 · printed page 38 · b13

````text
[20286]
````

### PDF page 63 · printed page 38 · b14

````text
tokenizer.decode()
````

### PDF page 63 · printed page 38 · b15

````text
“Large”
````

### PDF page 63 · printed page 38 · b16

````text
3. The index position
   coincides with the
   token ID, which we
   can convert back
   into text.
````

### PDF page 63 · printed page 38 · b17

````text
Figure 2.12  A closer look at how the raw scores output by an LLM, in a single text generation iteration, are 
converted into a token ID and its corresponding text representation.
````

### PDF page 63 · printed page 38 · b18

````text
Let’s see how we can convert the LLM output matrix into the generated text token 
(shown in figure 2.12) in code.
````

### PDF page 63 · printed page 38 · b19

````text
Note that for text generation we run the model in inference mode rather than train­
ing mode, so PyTorch does not need to track gradients. As shown in figure 2.11, the ear­
lier positions correspond to predictions for tokens that are already inside the prompt. 
Only the last position predicts the next unseen token that we want to append, which we 
can obtain via the [-1] index:
````

### PDF page 63 · printed page 38 · b20

````text
last_token = output_tensor_fmt[-1]
print(last_token)
````

### PDF page 63 · printed page 38 · b21

````text
Using torch.inference_mode() in the previous step avoids storing gradient informa­
tion that we do not need during generation. This reduces memory usage and usually 
improves speed.
````

### PDF page 63 · printed page 38 · b22

````text
This prints the 151,936 values corresponding to the last token:
````

### PDF page 63 · printed page 38 · b23

````text
tensor([ 7.3750,  2.0312,  8.0000,  ..., -2.5469, -2.5469, -2.5469],
       dtype=torch.bfloat16)
````

### PDF page 63 · printed page 38 · b24

````text
The dtype=torch.bfloat16 suffix indicates that these scores are stored in bfloat16, 
a reduced-precision format commonly used to lower memory usage and improve 
````

### PDF page 63 · printed page 38 · visual evidence

Page inventory records 0 embedded image placements and 25 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=63|View original page]]

### PDF page 64 · printed page 39 · b01

````text
	
39
Understanding the sequential LLM text generation process
````

### PDF page 64 · printed page 39 · b02

````text
efficiency in LLM inference. Depending on your hardware and settings, you may 
instead see a different dtype.
````

### PDF page 64 · printed page 39 · b03

````text
Then, we can use the argmax function to obtain the position with the largest value 
score (value) in this tensor:
````

### PDF page 64 · printed page 39 · b04

````text
print(torch.argmax(last_token, dim=-1, keepdim=True))
````

### PDF page 64 · printed page 39 · b05

````text
The result is
````

### PDF page 64 · printed page 39 · b06

````text
tensor([20286])
````

### PDF page 64 · printed page 39 · b07

````text
This returned integer value is the position of the largest value in this vector, and it also 
corresponds to the token ID of the generated token (last_token), which we can trans­
late back into text via the tokenizer:
````

### PDF page 64 · printed page 39 · b08

````text
print(tokenizer.decode([20286]))
````

### PDF page 64 · printed page 39 · b09

````text
This prints the generated token:
````

### PDF page 64 · printed page 39 · b10

````text
 Large
````

### PDF page 64 · printed page 39 · b11

````text
max vs. argmax
````

### PDF page 64 · printed page 39 · b12

````text
It is helpful to briefly recall how max and argmax work and how they differ, since we will 
use torch.argmax() later when we select the next token when implementing the text 
generation function. In this chapter, using argmax corresponds to greedy decoding, 
where we always pick the single highest-scoring next token. We will discuss alterna­
tives to this later in the book. 
````

### PDF page 64 · printed page 39 · b13

````text
The torch.max() function returns the largest value in a tensor, whereas torch
.argmax() returns the index of that value. For example: 
````

### PDF page 64 · printed page 39 · b14

````text
example = torch.tensor([-2, 1, 3, 1])
print(torch.max(example))
print(torch.argmax(example))
````

### PDF page 64 · printed page 39 · b15

````text
This returns: 
````

### PDF page 64 · printed page 39 · b16

````text
tensor(3)
tensor(2)
````

### PDF page 64 · printed page 39 · b17

````text
The maximum value is 3, and it first appears at index 2. 
````

### PDF page 64 · printed page 39 · b18

````text
We can also use keepdim=True with torch.argmax() to keep the output shape con­
sistent by retaining the reduced dimension: 
````

### PDF page 64 · printed page 39 · b19

````text
print(torch.argmax(example, keepdim=True))
````

### PDF page 64 · printed page 39 · visual evidence

Page inventory records 0 embedded image placements and 12 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=64|View original page]]

### PDF page 65 · printed page 40 · b01

````text
40
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 65 · printed page 40 · b02

````text
(continued)
````

### PDF page 65 · printed page 40 · b03

````text
This returns: 
````

### PDF page 65 · printed page 40 · b04

````text
tensor([2])
````

### PDF page 65 · printed page 40 · b05

````text
Here, keepdim=True keeps the result as a 1D tensor with the same number of 
dimensions as the input, which can be helpful for keeping the shape required by the 
tokenizer and for concatenation later on in our text generation function. 
````

### PDF page 65 · printed page 40 · b06

````text
To recap, figure 2.10 illustrated the iterative (autoregressive) text generation process in 
an LLM. Then, figure 2.11 zooms in on one of the iterations in this process. Figure 2.12 
then further zooms in on this one iteration and shows how the score matrix (output by 
an LLM), gets converted into a token ID (and its corresponding text representation).
````

### PDF page 65 · printed page 40 · b07

````text
While we have seen how to use the LLM to generate a single token, in the next sec­
tion, we will put these concepts into action and implement a function that applies this 
concept sequentially to generate coherent output text.
````

### PDF page 65 · printed page 40 · b08

````text
2.7	
Coding a minimal text generation function
````

### PDF page 65 · printed page 40 · b09

````text
The previous section explained a single iteration in the basic, sequential text gener­
ation process in LLMs. In this section, building on that concept, we will implement a 
text generation function that uses the pretrained LLM to generate coherent text fol­
lowing a user prompt, as illustrated in figure 2.13 in the chapter overview.
````

### PDF page 65 · printed page 40 · b10

````text
Stage 4: Reasoning
````

### PDF page 65 · printed page 40 · b11

````text
Stage 2: Measuring
````

### PDF page 65 · printed page 40 · b12

````text
performance
````

### PDF page 65 · printed page 40 · b13

````text
with training
(chapters 6 to 8)
````

### PDF page 65 · printed page 40 · b14

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 65 · printed page 40 · b15

````text
Stage 1: LLM basics
````

### PDF page 65 · printed page 40 · b16

````text
4
````

### PDF page 65 · printed page 40 · b17

````text
2
````

### PDF page 65 · printed page 40 · b18

````text
without training
(chapters 4 and 5)
````

### PDF page 65 · printed page 40 · b19

````text
(chapter 2)
````

### PDF page 65 · printed page 40 · b20

````text
Evaluation
````

### PDF page 65 · printed page 40 · b21

````text
Training
techniques
````

### PDF page 65 · printed page 40 · b22

````text
3
````

### PDF page 65 · printed page 40 · b23

````text
1
````

### PDF page 65 · printed page 40 · b24

````text
Conventional
````

### PDF page 65 · printed page 40 · b25

````text
LLM
````

### PDF page 65 · printed page 40 · b26

````text
Inference
techniques
````

### PDF page 65 · printed page 40 · b27

````text
Reinforcement
````

### PDF page 65 · printed page 40 · b28

````text
Benchmark-based
````

### PDF page 65 · printed page 40 · b29

````text
learning
````

### PDF page 65 · printed page 40 · b30

````text
evaluation
````

### PDF page 65 · printed page 40 · b31

````text
Loading pretrained
````

### PDF page 65 · printed page 40 · b32

````text
Advanced text
generation and voting
````

### PDF page 65 · printed page 40 · b33

````text
weights
````

### PDF page 65 · printed page 40 · b34

````text
Judgment-based
````

### PDF page 65 · printed page 40 · b35

````text
Distillation
````

### PDF page 65 · printed page 40 · b36

````text
evaluation
````

### PDF page 65 · printed page 40 · b37

````text
Self-refinement
````

### PDF page 65 · printed page 40 · b38

````text
Text generation
````

### PDF page 65 · printed page 40 · b39

````text
We’ll extend the capabilities
of the simple text generation
function later in chapter 4.
````

### PDF page 65 · printed page 40 · b40

````text
We have discussed how text
generation works; now, we’ll
code a simple text generation
function in this section.
````

### PDF page 65 · printed page 40 · b41

````text
Figure 2.13  An overview of the four key stages in developing a reasoning model in this book. In this section, we 
implement a text generation function for the pretrained LLM.
````

### PDF page 65 · printed page 40 · visual evidence

Page inventory records 0 embedded image placements and 42 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=65|View original page]]

### PDF page 66 · printed page 41 · b01

````text
	
41
Coding a minimal text generation function
````

### PDF page 66 · printed page 41 · b02

````text
This text generation function, mentioned in figure 2.13, works by first converting the 
input prompt into token IDs that the model can process. The model then predicts 
the next most likely token, appends it to the sequence, and reprocesses the extended 
sequence to generate the next token. This iterative process continues until a stopping 
condition is met, and the generated token IDs are then decoded back into text.
````

### PDF page 66 · printed page 41 · b03

````text
Figure 2.14 shows this process step by step, with both the generated token IDs and 
their corresponding text at each stage. (This figure is similar to figure 2.10 shown at the 
beginning of the previous section, except figure 2.14 also shows the generated token 
IDs below their text representation.)
````

### PDF page 66 · printed page 41 · b04

````text
2. The next output token
    generated by the model
````

### PDF page 66 · printed page 41 · b05

````text
Text representation of the
generated output token
````

### PDF page 66 · printed page 41 · b06

````text
Token ID of the generated
output token
````

### PDF page 66 · printed page 41 · b07

````text
Large
language
models
are
````

### PDF page 66 · printed page 41 · b08

````text
[20286] 
[4128] 
[4119] 
[525] 
````

### PDF page 66 · printed page 41 · b09

````text
LLM
iteration 1
````

### PDF page 66 · printed page 41 · b10

````text
LLM
iteration 2
````

### PDF page 66 · printed page 41 · b11

````text
LLM
iteration 3
````

### PDF page 66 · printed page 41 · b12

````text
LLM
iteration 4
...
````

### PDF page 66 · printed page 41 · b13

````text
[840, 20772, 3460,
 4128, 4119, 13,
````

### PDF page 66 · printed page 41 · b14

````text
[840, 20772, 3460,
 4128, 4119, 13]
````

### PDF page 66 · printed page 41 · b15

````text
[840, 20772, 3460,
 4128, 4119, 13,
 20286, 4128]
````

### PDF page 66 · printed page 41 · b16

````text
[840, 20772, 3460,
 4128, 4119, 13,
 20286, 4128, 4119]
````

### PDF page 66 · printed page 41 · b17

````text
20286]
````

### PDF page 66 · printed page 41 · b18

````text
Explain large language
````

### PDF page 66 · printed page 41 · b19

````text
Explain large language
````

### PDF page 66 · printed page 41 · b20

````text
Explain large language
````

### PDF page 66 · printed page 41 · b21

````text
models.
````

### PDF page 66 · printed page 41 · b22

````text
models. Large
````

### PDF page 66 · printed page 41 · b23

````text
Explain large language
models. Large language
````

### PDF page 66 · printed page 41 · b24

````text
models. Large
language models
````

### PDF page 66 · printed page 41 · b25

````text
3. The output token is added to
    the input of the previous round.
````

### PDF page 66 · printed page 41 · b26

````text
1. The user-provided
    text input
````

### PDF page 66 · printed page 41 · b27

````text
Figure 2.14  An illustration of sequential (autoregressive) text generation in large language models (LLMs), with 
token IDs shown explicitly. At each iteration, the model generates the next token based on the original input and 
all previously generated tokens. The predicted token is added to the sequence in both its textual and token ID form.
````

### PDF page 66 · printed page 41 · b28

````text
The generate_text_basic_stream function in listing 2.2 implements the sequential 
text generation process (figure 2.14) using the argmax function introduced in the pre­
vious section.
````

### PDF page 66 · printed page 41 · b29

````text
Listing 2.2  A basic text generation function
````

### PDF page 66 · printed page 41 · b30

````text
@torch.inference_mode()                                        
def generate_text_basic_stream(
````

### PDF page 66 · printed page 41 · b31

````text
Disable gradient tracking for 
speed and memory efficiency.
````

### PDF page 66 · printed page 41 · visual evidence

Page inventory records 0 embedded image placements and 67 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=66|View original page]]

### PDF page 67 · printed page 42 · b01

````text
42
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 67 · printed page 42 · b02

````text
Switch model to evaluation mode to enable 
deterministic behavior (best practice).
````

### PDF page 67 · printed page 42 · b03

````text
Get the scores of 
the last token.
````

### PDF page 67 · printed page 42 · b04

````text
Stop if all 
sequences in 
the batch have 
generated EOS.
Yield each token as soon as it’s generated.
````

### PDF page 67 · printed page 42 · b05

````text
    model,
    token_ids,
    max_new_tokens, 
    eos_token_id=None
):
 
    model.eval()                                               
 
    for _ in range(max_new_tokens):
        out = model(token_ids)[:, -1]                          
        next_token = torch.argmax(out, dim=-1, keepdim=True)
 
        if (eos_token_id is not None                           
                and torch.all(next_token == eos_token_id)):
            break
 
        yield next_token                                       
        
        token_ids = torch.cat([token_ids, next_token], dim=1)  
````

### PDF page 67 · printed page 42 · b06

````text
Append the newly predicted 
````

### PDF page 67 · printed page 42 · b07

````text
token to the sequence.
````

### PDF page 67 · printed page 42 · b08

````text
In essence, the generate_text_basic_stream function in listing 2.2 applies the argmax-­
based token ID extraction via a for loop for a user-specified number of iterations (max_
````

### PDF page 67 · printed page 42 · b09

````text
new_tokens). It returns the generated token IDs, similar to what’s shown in figure 2.14, 
which we can then convert back into text.
````

### PDF page 67 · printed page 42 · b10

````text
Let’s use the function to generate a 100-token response to a simple "Explain large 
````

### PDF page 67 · printed page 42 · b11

````text
language models in a single sentence." prompt to make sure that the Qwen3Model and 
````

### PDF page 67 · printed page 42 · b12

````text
generate_text_basic_stream function work (we get to the reasoning task examples in 
later chapters).
````

### PDF page 67 · printed page 42 · b13

````text
Please note that the following code will be slow and can take 1–3 minutes to com­
plete, depending on your computer (we will speed it up in later sections):
````

### PDF page 67 · printed page 42 · b14

````text
Transfer the input token IDs onto the same 
device (CPU, GPU) where the model is located.
````

### PDF page 67 · printed page 42 · b15

````text
Let the model generate 
up to 100 new tokens.
````

### PDF page 67 · printed page 42 · b16

````text
Convert output token IDs from 
PyTorch tensor to Python list.
````

### PDF page 67 · printed page 42 · b17

````text
prompt = "Explain large language models in a single sentence."
input_token_ids_tensor = torch.tensor(
    tokenizer.encode(prompt),
    device=device                       
    ).unsqueeze(0)
 
max_new_tokens = 100                    
 
 
 
for token in generate_text_basic_stream(
    model=model,
    token_ids=input_token_ids_tensor,
    max_new_tokens=max_new_tokens,
):
    token_id = token.squeeze(0).tolist()     
    print(
        tokenizer.decode(token_id),
````

### PDF page 67 · printed page 42 · visual evidence

Page inventory records 0 embedded image placements and 16 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=67|View original page]]

### PDF page 68 · printed page 43 · b01

````text
	
43
Coding a minimal text generation function
````

### PDF page 68 · printed page 43 · b02

````text
        end="",
        flush=True  
    )
````

### PDF page 68 · printed page 43 · b03

````text
Deactivates buffering so 
tokens are printed live
````

### PDF page 68 · printed page 43 · b04

````text
The generated output text is as follows:
````

### PDF page 68 · printed page 43 · b05

````text
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.<|endoftext|>Human language
is a complex and dynamic system that has evolved over millions of
years to enable effective communication and social interaction. It is
composed of a vast array of symbols, including letters, numbers, and
words, which are used to convey meaning and express thoughts and
ideas. The evolution of language has
````

### PDF page 68 · printed page 43 · b06

````text
Note that the output was generated on a CPU. Depending on the device (e.g., CPU 
versus GPU), the exact wording may vary slightly due to differences in floating-point 
behavior on different hardware.
````

### PDF page 68 · printed page 43 · b07

````text
As we can see based on the output, the model follows the instruction quite well by 
producing a single, clear sentence in response to the prompt. It continues generat­
ing additional, off-topic text after the special token <|endoftext|>. This token is used 
during training to mark the end of a document and separate different samples.
````

### PDF page 68 · printed page 43 · b08

````text
TIP  The leading whitespace in " Large" (the first output word) is expected 
because many tokenizers encode words with a preceding space when they fol­
low earlier text. In listing 2.2, tokens are streamed one by one, following the 
input text, so this leading space appears naturally in the first emitted token. If 
we want a cleaner output, we can call .lstrip() on the first token or the final 
assembled string.
````

### PDF page 68 · printed page 43 · b09

````text
When using the model for inference (generating text after training), we typically want 
it to stop as soon as it produces the special token <|endoftext|>. This token is repre­
sented by the ID 151643, which we can confirm using
````

### PDF page 68 · printed page 43 · b10

````text
print(tokenizer.encode("<|endoftext|>"))
````

### PDF page 68 · printed page 43 · b11

````text
For convenience, this token ID is also saved via the tokenizer.eos_token_id attribute. 
We can pass this ID to the generate_text_basic_stream function to signal when gener­
ation should stop:
````

### PDF page 68 · printed page 43 · b12

````text
Pass end-of-sequence (eos) token ID.
````

### PDF page 68 · printed page 43 · b13

````text
for token in generate_text_basic_stream(
    model=model,
    token_ids=input_token_ids_tensor,
    max_new_tokens=max_new_tokens,
    eos_token_id=tokenizer.eos_token_id  
):
    token_id = token.squeeze(0).tolist()
    print(
````

### PDF page 68 · printed page 43 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=68|View original page]]

### PDF page 69 · printed page 44 · b01

````text
44
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 69 · printed page 44 · b02

````text
        tokenizer.decode(token_id),
        end="",
        flush=True
    )
````

### PDF page 69 · printed page 44 · b03

````text
The output looks like this:
````

### PDF page 69 · printed page 44 · b04

````text
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
````

### PDF page 69 · printed page 44 · b05

````text
If we compare this response to the previous response, we can see that the text genera­
tion stopped once the end-of-sequence token was encountered.
````

### PDF page 69 · printed page 44 · b06

````text
You may have noticed that generating the response is relatively slow and might take 
several seconds up to multiple minutes, depending on the hardware. Before we wrap 
up and learn how to speed up this function substantially, let’s implement a simple 
utility function in the next listing that measures the runtime of the text generation 
process.
````

### PDF page 69 · printed page 44 · b07

````text
Listing 2.3  Token generation speed and memory usage
````

### PDF page 69 · printed page 44 · b08

````text
Check whether 
we are actually 
using this 
backend.
````

### PDF page 69 · printed page 44 · b09

````text
Synchronize if supported 
(important for async backends).
````

### PDF page 69 · printed page 44 · b10

````text
import warnings
 
def generate_stats(output_token_ids, tokenizer, start_time,
                   end_time):
    total_time = end_time - start_time
    print(f"\n\nTime: {total_time:.2f} sec")
    print(f"{int(output_token_ids.numel() / total_time)} tokens/sec")
 
    for name, backend in (("CUDA", getattr(torch, "cuda", None)),
                          ("XPU", getattr(torch, "xpu", None))):
        if backend is not None and backend.is_available():
 
            device_type = output_token_ids.device.type
            if device_type != name.lower():
                warnings.warn(
                    f"{name} is available but tensors are on "
                    f"{device_type}. Memory stats may be 0."
                )
    
            if hasattr(backend, "synchronize"):
                backend.synchronize()
            
            max_mem_bytes = backend.max_memory_allocated()
            max_mem_gb = max_mem_bytes / (1024 ** 3)
            print(f"Max {name} memory allocated: {max_mem_gb:.2f} GB")
 
            backend.reset_peak_memory_stats()
````

### PDF page 69 · printed page 44 · b11

````text
The generate_stats function in listing 2.3 will calculate the total runtime, given a start 
and end timestamp, the generation speed in terms of tokens per second (tokens/sec), 
````

### PDF page 69 · printed page 44 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=69|View original page]]

### PDF page 70 · printed page 45 · b01

````text
	
45
Coding a minimal text generation function
````

### PDF page 70 · printed page 45 · b02

````text
and the GPU memory used. Note that the GPU memory usage is currently only com­
puted for CUDA-supported GPUs (and some newer Intel GPUs via XPU), as PyTorch 
lacks similar utility functions for CPUs and Apple Silicon GPUs.
````

### PDF page 70 · printed page 45 · b03

````text
To apply the generate_stats function, we obtain a start_time and end_time stamp 
immediately before and after running the generate_text_basic_stream function via 
Python’s time module:
````

### PDF page 70 · printed page 45 · b04

````text
Collect generated tokens.
````

### PDF page 70 · printed page 45 · b05

````text
import time
 
start_time = time.time()
generated_ids = []
 
for token in generate_text_basic_stream(
    model=model,
    token_ids=input_token_ids_tensor,
    max_new_tokens=max_new_tokens,
    eos_token_id=tokenizer.eos_token_id
):
    token_id = token.squeeze(0).tolist()
    print(
        tokenizer.decode(token_id),
        end="",
        flush=True
    )
    next_token_id = token.squeeze(0)
    generated_ids.append(next_token_id)  
 
end_time = time.time()
output_token_ids_tensor = torch.cat(generated_ids, dim=0)
generate_stats(output_token_ids_tensor, tokenizer, start_time, end_time)
````

### PDF page 70 · printed page 45 · b06

````text
The output, on a Mac Mini M4 CPU, is as follows:
````

### PDF page 70 · printed page 45 · b07

````text
Time: 7.94 sec
5 tokens/sec
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
````

### PDF page 70 · printed page 45 · b08

````text
At five tokens per second, the generation speed is relatively slow. In the next section, 
we will implement a caching technique that speeds up the generation process 5–6 fold.
````

### PDF page 70 · printed page 45 · b09

````text
Text generation and inference terminology
````

### PDF page 70 · printed page 45 · b10

````text
When reading LLM literature or software documentation, you will often see the term 
inference used where you might expect text generation. In a neural network context, 
inference means something very specific, namely, taking a model whose parameters 
are already learned and fixed, running a forward pass, and producing a prediction (for 
example, generating the next token). Nothing is being estimated or learned during 
this stage. In the forward pass, we are simply applying a function. 
````

### PDF page 70 · printed page 45 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=70|View original page]]

### PDF page 71 · printed page 46 · b01

````text
46
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 71 · printed page 46 · b02

````text
(continued)
````

### PDF page 71 · printed page 46 · b03

````text
This is different from inference in statistics, where the goal is to learn unknown infor­
mation from data. Statistical inference involves estimating parameters, quantifying 
uncertainty, or testing hypotheses about a population or data-generating process. 
````

### PDF page 71 · printed page 46 · b04

````text
Note that, while in large language model contexts the model is computing the next-­
token distribution, and people sometimes say the model is “estimating” or “inferring” 
the next token, this is not estimation in the statistical sense. At this stage, the model 
is a fixed function and its parameters are already learned. 
````

### PDF page 71 · printed page 46 · b05

````text
So when we call the generate_text_basic_stream function, we are not performing 
statistical inference. We are performing neural network inference, which is just the 
forward application of a trained model to produce the next-token distribution and 
select the next generated token from this distribution. 
````

### PDF page 71 · printed page 46 · b06

````text
2.8	
Faster inference via KV caching
````

### PDF page 71 · printed page 46 · b07

````text
Now that we have a basic text generation function in place, we can turn our attention 
to what happens when we actually run it in practice. As you may have noticed, the text 
generation in the previous section can be a bit slow. That slowdown points us to a key 
concern: performance during inference.
````

### PDF page 71 · printed page 46 · b08

````text
When running inference with LLMs, which in this context means generating text 
from a prompt, runtime performance (efficiency) quickly becomes important, espe­
cially for long sequences. While the code in this book emphasizes clarity over speed, 
real-world systems often use engineering tricks to make inference more efficient.
````

### PDF page 71 · printed page 46 · b09

````text
This is useful for the later chapters as well, because evaluation and reasoning work­
flows often require generating many tokens or many candidate answers, so small speed­
ups here compound quickly.
````

### PDF page 71 · printed page 46 · b10

````text
In the remaining two sections, we will cover two fundamental techniques, KV cach­
ing and model compilation, as shown in the overview in figure 2.15, to speed up the text 
generation.
````

### PDF page 71 · printed page 46 · b11

````text
As mentioned in figure 2.15, one engineering trick that increases the text generation 
speed is KV caching, where KV refers to the keys and values used in the model’s attention 
mechanism. If you are not familiar with these terms, that’s okay. The key idea is that we 
can cache certain intermediate values and reuse them at each step of text generation, as 
shown in figure 2.16, which helps speed up inference.
````

### PDF page 71 · printed page 46 · b12

````text
The key idea of KV caching, as shown in figure 2.16, is to store intermediate values 
computed in each iteration in a cache. Previously, each new token generated by the 
network was concatenated to the entire input sequence and fed back into the model 
repeatedly (indicated by crossed-out boxes in the diagram). This approach was inef­
ficient because all tokens, except the newly generated one, remained identical in sub­
sequent iterations. By using a KV cache, we avoid redundant computation and instead 
directly retrieve stored intermediate representations.
````

### PDF page 71 · printed page 46 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=71|View original page]]

### PDF page 72 · printed page 47 · b01

````text
	
47
Faster inference via KV caching
````

### PDF page 72 · printed page 47 · b02

````text
Stage 4: Reasoning
````

### PDF page 72 · printed page 47 · b03

````text
Stage 2: Measuring
````

### PDF page 72 · printed page 47 · b04

````text
performance
````

### PDF page 72 · printed page 47 · b05

````text
with training
(chapters 6 to 8)
````

### PDF page 72 · printed page 47 · b06

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 72 · printed page 47 · b07

````text
Stage 1: LLM basics
````

### PDF page 72 · printed page 47 · b08

````text
4
````

### PDF page 72 · printed page 47 · b09

````text
2
````

### PDF page 72 · printed page 47 · b10

````text
without training
(chapters 4 and 5)
````

### PDF page 72 · printed page 47 · b11

````text
(chapter 2)
````

### PDF page 72 · printed page 47 · b12

````text
Evaluation
````

### PDF page 72 · printed page 47 · b13

````text
Training
techniques
````

### PDF page 72 · printed page 47 · b14

````text
3
````

### PDF page 72 · printed page 47 · b15

````text
1
````

### PDF page 72 · printed page 47 · b16

````text
Conventional
````

### PDF page 72 · printed page 47 · b17

````text
LLM
````

### PDF page 72 · printed page 47 · b18

````text
Inference
techniques
````

### PDF page 72 · printed page 47 · b19

````text
Reinforcement
````

### PDF page 72 · printed page 47 · b20

````text
Benchmark-based
````

### PDF page 72 · printed page 47 · b21

````text
learning
````

### PDF page 72 · printed page 47 · b22

````text
evaluation
````

### PDF page 72 · printed page 47 · b23

````text
Loading pretrained
````

### PDF page 72 · printed page 47 · b24

````text
weights
````

### PDF page 72 · printed page 47 · b25

````text
Advanced text
generation and voting
````

### PDF page 72 · printed page 47 · b26

````text
Judgment-based
````

### PDF page 72 · printed page 47 · b27

````text
Distillation
````

### PDF page 72 · printed page 47 · b28

````text
evaluation
````

### PDF page 72 · printed page 47 · b29

````text
Text generation
````

### PDF page 72 · printed page 47 · b30

````text
Self-refinement
````

### PDF page 72 · printed page 47 · b31

````text
★ KV caching
````

### PDF page 72 · printed page 47 · b32

````text
Model compilation
````

### PDF page 72 · printed page 47 · b33

````text
In the remainder of this chapter, we will use
two techniques to increase the execution
speed; this section focuses on KV caching.
````

### PDF page 72 · printed page 47 · b34

````text
Figure 2.15  An overview of the four key stages in developing a reasoning model in this book. This section builds 
on pretrained LLM and the basic text generation function we coded earlier and applies KV caching to speed up 
execution.
````

### PDF page 72 · printed page 47 · b35

````text
An intermediate representation of
“Explain large language models.” is
stored in the KV cache.
````

### PDF page 72 · printed page 47 · b36

````text
The LLM stores a representation for the
next token (here, “Large”) and retrieves
a representation from previous steps.
````

### PDF page 72 · printed page 47 · b37

````text
KV cache
````

### PDF page 72 · printed page 47 · b38

````text
Large
are
````

### PDF page 72 · printed page 47 · b39

````text
language
models
````

### PDF page 72 · printed page 47 · b40

````text
...
````

### PDF page 72 · printed page 47 · b41

````text
LLM
iteration 1
````

### PDF page 72 · printed page 47 · b42

````text
LLM
iteration 2
````

### PDF page 72 · printed page 47 · b43

````text
LLM
iteration 3
````

### PDF page 72 · printed page 47 · b44

````text
LLM
iteration 4
````

### PDF page 72 · printed page 47 · b45

````text
Explain large language
````

### PDF page 72 · printed page 47 · b46

````text
Explain large language
````

### PDF page 72 · printed page 47 · b47

````text
Explain large language
````

### PDF page 72 · printed page 47 · b48

````text
Explain large language
models. Large language
````

### PDF page 72 · printed page 47 · b49

````text
models. Large
````

### PDF page 72 · printed page 47 · b50

````text
models.
````

### PDF page 72 · printed page 47 · b51

````text
models. Large
````

### PDF page 72 · printed page 47 · b52

````text
models
````

### PDF page 72 · printed page 47 · b53

````text
language
````

### PDF page 72 · printed page 47 · b54

````text
The concatenated inputs
are not needed anymore.
````

### PDF page 72 · printed page 47 · b55

````text
Figure 2.16  Illustration of how a KV cache improves efficiency during autoregressive text generation. Instead of 
reprocessing the entire input sequence at each step, the KV cache stores intermediate representations so that the 
LLM can reuse them to generate the next token. This eliminates the need to concatenate the generated token with 
prior inputs in each subsequent iteration.
````

### PDF page 72 · printed page 47 · visual evidence

Page inventory records 0 embedded image placements and 127 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=72|View original page]]

### PDF page 73 · printed page 48 · b01

````text
48
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 73 · printed page 48 · b02

````text
In rough terms, generating n new tokens without KV caching requires repeatedly 
recomputing work over an increasingly long sequence, which adds up to about O(n2) 
total decoding work. Here, O(n2) means the total work grows roughly with the square 
of the output length. With KV caching, after the initial pass, each new step processes 
only the newly added token, reducing this to roughly O(n), which means the total 
work grows approximately in direct proportion to the number of generated tokens.
````

### PDF page 73 · printed page 48 · b03

````text
As mentioned earlier, the nonreasoning focused LLM details like KV caching, which 
we used to improve the token generation speed, are outside the scope of this book, and 
they are not required for the topics covered later in this book. However, interested read­
ers can find more information on the mechanics of KV caching in my freely available 
article: Understanding and Coding the KV Cache in LLMs from Scratch (https://magazine
.sebastianraschka.com/p/coding-the-kv-cache-in-llms).
````

### PDF page 73 · printed page 48 · b04

````text
Following is a modified version of the generate_text_basic_stream function that 
incorporates a KV cache, which is almost identical to the basic text generation function 
in listing 2.2, except for the KV cache-related change highlighted via the comments:
````

### PDF page 73 · printed page 48 · b05

````text
Listing 2.4  A basic text generation function with KV cache
````

### PDF page 73 · printed page 48 · b06

````text
Initialize the KV cache.
````

### PDF page 73 · printed page 48 · b07

````text
In the first round, 
the whole input is 
provided to the 
model as before.
````

### PDF page 73 · printed page 48 · b08

````text
Consequent iterations 
only feed the next_token 
to the input.
````

### PDF page 73 · printed page 48 · b09

````text
from reasoning_from_scratch.qwen3 import KVCache
 
@torch.inference_mode()
def generate_text_basic_stream_cache(
    model,
    token_ids,
    max_new_tokens,
    eos_token_id=None
):
 
    model.eval()
    cache = KVCache(n_layers=model.cfg["n_layers"])  
    model.reset_kv_cache()                           
 
    out = model(token_ids, cache=cache)[:, -1]       
    for _ in range(max_new_tokens):
        next_token = torch.argmax(out, dim=-1, keepdim=True)
 
        if (eos_token_id is not None
                and torch.all(next_token == eos_token_id)):
            break
 
        yield next_token
        out = model(next_token, cache=cache)[:, -1]  
````

### PDF page 73 · printed page 48 · b10

````text
The generate_text_basic_stream_cache function in listing 2.4 differs only slightly 
from the generate_text_basic_stream function in listing 2.2. The main difference is 
the introduction of a KVCache object.
````

### PDF page 73 · printed page 48 · b11

````text
During the first iteration, the model is given the full input token sequence as before, 
using model(token_ids, cache=cache). Behind the scenes, the KV cache stores the 
````

### PDF page 73 · printed page 48 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=73|View original page]]

### PDF page 74 · printed page 49 · b01

````text
	
49
Faster inference via KV caching
````

### PDF page 74 · printed page 49 · b02

````text
attention keys and values computed for all these input tokens, so they do not need to be 
recomputed in later iterations.
````

### PDF page 74 · printed page 49 · b03

````text
In the following iterations, we no longer need to pass the entire sequence. Instead, 
we only provide the next_token to the model using model(next_token, cache=cache). 
The model then retrieves the necessary context from the previously stored KV cache.
````

### PDF page 74 · printed page 49 · b04

````text
Let’s time this function to see whether it provides any performance benefits:
````

### PDF page 74 · printed page 49 · b05

````text
start_time = time.time()
generated_ids = []
 
for token in generate_text_basic_stream_cache(
    model=model,
    token_ids=input_token_ids_tensor,
    max_new_tokens=max_new_tokens,
    eos_token_id=tokenizer.eos_token_id
):
    token_id = token.squeeze(0).tolist()
    print(
        tokenizer.decode(token_id),
        end="",
        flush=True
    )
    next_token_id = token.squeeze(0)
    generated_ids.append(next_token_id)
 
end_time = time.time()
 
output_token_ids_tensor = torch.cat(generated_ids, dim=0)
generate_stats(output_token_ids_tensor, tokenizer, start_time, end_time)
````

### PDF page 74 · printed page 49 · b06

````text
The output is
````

### PDF page 74 · printed page 49 · b07

````text
Time: 1.40 sec
29 tokens/sec
 
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
````

### PDF page 74 · printed page 49 · b08

````text
As we can see, this approach is significantly faster, generating 29 tokens per second 
compared to just 5 tokens per second previously (measured on a Mac Mini M4 CPU).
We also see that the generated text is the same as before, which is an important sanity 
check to ensure that the KV cache is implemented and used correctly.
````

### PDF page 74 · printed page 49 · b09

````text
In the next section, we will learn about another technique we can use to further 
improve the generation speed, which will come in handy when we evaluate the model 
in the upcoming chapters. Faster generation allows us to run more evaluations in less 
time and makes it easier to compare different models or settings efficiently.
````

### PDF page 75 · printed page 50 · b01

````text
50
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 75 · printed page 50 · b02

````text
2.9	
Faster inference via PyTorch model compilation
````

### PDF page 75 · printed page 50 · b03

````text
In the previous section, we covered KV caching as a technique to improve runtime effi­
ciency as shown in the overview in figure 2.17.
````

### PDF page 75 · printed page 50 · b04

````text
Stage 4: Reasoning
````

### PDF page 75 · printed page 50 · b05

````text
Stage 2: Measuring
````

### PDF page 75 · printed page 50 · b06

````text
performance
````

### PDF page 75 · printed page 50 · b07

````text
with training
(chapters 6 to 8)
````

### PDF page 75 · printed page 50 · b08

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 75 · printed page 50 · b09

````text
Stage 1: LLM basics
````

### PDF page 75 · printed page 50 · b10

````text
4
````

### PDF page 75 · printed page 50 · b11

````text
2
````

### PDF page 75 · printed page 50 · b12

````text
without training
(chapters 4 and 5)
````

### PDF page 75 · printed page 50 · b13

````text
(chapter 2)
````

### PDF page 75 · printed page 50 · b14

````text
Evaluation
````

### PDF page 75 · printed page 50 · b15

````text
Training
techniques
````

### PDF page 75 · printed page 50 · b16

````text
3
````

### PDF page 75 · printed page 50 · b17

````text
1
````

### PDF page 75 · printed page 50 · b18

````text
Conventional
````

### PDF page 75 · printed page 50 · b19

````text
LLM
````

### PDF page 75 · printed page 50 · b20

````text
Inference
techniques
````

### PDF page 75 · printed page 50 · b21

````text
Reinforcement
````

### PDF page 75 · printed page 50 · b22

````text
Benchmark-based
````

### PDF page 75 · printed page 50 · b23

````text
learning
````

### PDF page 75 · printed page 50 · b24

````text
evaluation
````

### PDF page 75 · printed page 50 · b25

````text
Loading pretrained
````

### PDF page 75 · printed page 50 · b26

````text
weights
````

### PDF page 75 · printed page 50 · b27

````text
Advanced text
generation and voting
````

### PDF page 75 · printed page 50 · b28

````text
Judgment-based
````

### PDF page 75 · printed page 50 · b29

````text
Distillation
````

### PDF page 75 · printed page 50 · b30

````text
evaluation
````

### PDF page 75 · printed page 50 · b31

````text
Text generation
````

### PDF page 75 · printed page 50 · b32

````text
Self-refinement
````

### PDF page 75 · printed page 50 · b33

````text
 KV caching
````

### PDF page 75 · printed page 50 · b34

````text
Model compilation
````

### PDF page 75 · printed page 50 · b35

````text
★
````

### PDF page 75 · printed page 50 · b36

````text
In this last section of the chapter, we
will increase the execution speed even
further by compiling the LLM.
````

### PDF page 75 · printed page 50 · b37

````text
SPEED UP EXECUTION
````

### PDF page 75 · printed page 50 · b38

````text
Figure 2.17  An overview of the four key stages in developing a reasoning model in this book. This section builds 
on pretrained LLM and the basic text generation function we coded earlier, including KV caching, and adds model 
compilation to speed up the execution speed even further.
````

### PDF page 75 · printed page 50 · b39

````text
As shown in figure 2.17, in this remaining section of this chapter, we will apply another 
technique that can substantially speed up model inference: model compilation using 
````

### PDF page 75 · printed page 50 · b40

````text
torch.compile. In simple terms, torch.compile analyzes the model’s internal com­
putation graph and tries to turn groups of operations into more optimized kernels, 
which reduces Python overhead and other execution inefficiencies. This can improve 
runtime performance during text generation, especially when we call the same model 
code repeatedly in a loop.
````

### PDF page 75 · printed page 50 · b41

````text
That will matter later when we run larger evaluations and more elaborate reasoning 
workflows, where even modest per-step speedups can save substantial total runtime. We 
can compile the model as follows:
````

### PDF page 75 · printed page 50 · b42

````text
major, minor = map(int, torch.__version__.split(".")[:2])
if (major, minor) >= (2, 8):
    # This avoids retriggering model recompilations 
    # in PyTorch 2.8 and newer
    # if the model contains code like self.pos = self.pos + 1
    torch._dynamo.config.allow_unspec_int_on_nn_module = True
 
model_compiled = torch.compile(model)
````

### PDF page 75 · printed page 50 · visual evidence

Page inventory records 0 embedded image placements and 42 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=75|View original page]]

### PDF page 76 · printed page 51 · b01

````text
	
51
Faster inference via PyTorch model compilation
````

### PDF page 76 · printed page 51 · b02

````text
If you are using a Mac with Apple Silicon and encounter an InductorError, please 
make sure to use PyTorch 2.9 or newer.
````

### PDF page 76 · printed page 51 · b03

````text
It is worth noting that the first execution using the compiled model may be slower 
than usual due to the initial compilation and optimization steps. To better measure the 
performance improvement, we will repeat the text generation process multiple times.
````

### PDF page 76 · printed page 51 · b04

````text
To begin, we will test this using the noncached version of the generation function. 
The code in listing 2.5 is similar to what we used before except that we run it three times 
in a row. The code execution may take a few minutes to finish, depending on the system.
````

### PDF page 76 · printed page 51 · b05

````text
Listing 2.5  Generating text with the compiled model
````

### PDF page 76 · printed page 51 · b06

````text
We run the token 
generation three times. 
````

### PDF page 76 · printed page 51 · b07

````text
The first run is labeled 
as “Warm-up run.”
````

### PDF page 76 · printed page 51 · b08

````text
for i in range(3):            
 
    start_time = time.time()
 
    generated_ids = []
    
    for token in generate_text_basic_stream(
        model=model_compiled,
        token_ids=input_token_ids_tensor,
        max_new_tokens=max_new_tokens,
        eos_token_id=tokenizer.eos_token_id
 
    ):
        token_id = token.squeeze(0).tolist()
        print(
            tokenizer.decode(token_id),
            end="",
            flush=True
        )
    
        next_token_id = token.squeeze(0)
        generated_ids.append(next_token_id)
    
    end_time = time.time()
    
 
    if i == 0:                
        print("\n\nWarm-up run")  
    else:
        print(f"\n\nTimed run {i}:")
 
    output_token_ids_tensor = torch.cat(generated_ids, dim=0)
    generate_stats(output_token_ids_tensor, tokenizer, start_time, end_time)
 
    print(f"\n{30*'-'}\n")
````

### PDF page 76 · printed page 51 · b09

````text
The output is as follows:
````

### PDF page 76 · printed page 51 · b10

````text
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
````

### PDF page 76 · printed page 51 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=76|View original page]]

### PDF page 77 · printed page 52 · b01

````text
52
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 77 · printed page 52 · b02

````text
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
 
Warm-up run
 
Time: 11.68 sec
3 tokens/sec
 
------------------------------
 
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
 
Timed run 1:
 
Time: 6.78 sec
6 tokens/sec
 
------------------------------
 
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
 
Timed run 2:
 
Time: 6.80 sec
6 tokens/sec
 
------------------------------
````

### PDF page 77 · printed page 52 · b03

````text
As we can see from the results, the compiled model achieves a slight improvement 
in speed, with around 6 tokens per second compared to the previous 5 tokens per 
second.
````

### PDF page 77 · printed page 52 · b04

````text
Next, let’s see how the KV cache version performs in comparison, using the same 
code as before except for swapping generate_text_basic_stream with generate_text_
````

### PDF page 77 · printed page 52 · b05

````text
basic_stream_cache.
````

### PDF page 77 · printed page 52 · b06

````text
Listing 2.6  Generating text with the compiled model using a KV cache
````

### PDF page 77 · printed page 52 · b07

````text
for i in range(3):
    start_time = time.time()
    generated_ids = []
    
    for token in generate_text_basic_stream_cache(
        model=model_compiled,
        token_ids=input_token_ids_tensor,
        max_new_tokens=max_new_tokens,
        eos_token_id=tokenizer.eos_token_id
 
````

### PDF page 77 · printed page 52 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=77|View original page]]

### PDF page 78 · printed page 53 · b01

````text
	
53
Faster inference via PyTorch model compilation
````

### PDF page 78 · printed page 53 · b02

````text
    ):
        token_id = token.squeeze(0).tolist()
        print(
            tokenizer.decode(token_id),
            end="",
            flush=True
        )
    
        next_token_id = token.squeeze(0)
        generated_ids.append(next_token_id)
    
    end_time = time.time()
 
    if i == 0:
        print("\n\nWarm-up run")
    else:
        print(f"\n\nTimed run {i}:")
 
    output_token_ids_tensor = torch.cat(generated_ids, dim=0)
    generate_stats(
        output_token_ids_tensor, tokenizer, start_time, end_time
    )
 
    print(f"\n{30*'-'}\n")
````

### PDF page 78 · printed page 53 · b03

````text
The output is as follows:
````

### PDF page 78 · printed page 53 · b04

````text
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
 
Warm-up run
 
Time: 8.07 sec
5 tokens/sec
 
------------------------------
 
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
 
Timed run 1:
 
Time: 0.60 sec
68 tokens/sec
 
------------------------------
 
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
````

### PDF page 79 · printed page 54 · b01

````text
54
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 79 · printed page 54 · b02

````text
articles, and even creating creative content.
 
Timed run 2:
 
Time: 0.60 sec
68 tokens/sec
 
------------------------------
````

### PDF page 79 · printed page 54 · b03

````text
As we can see based on the outputs, the model generation speed improved from 29 
tokens per second for the uncompiled model with KV cache to 68 tokens per second 
when the same model is compiled (on a Mac Mini M4 CPU), which is more than a two-
fold speed-up.
````

### PDF page 79 · printed page 54 · b04

````text
If you don’t see any improvement, try running torch.compile with the "max
````

### PDF page 79 · printed page 54 · b05

````text
-autotune" mode instead of the default settings. For instance, replace
````

### PDF page 79 · printed page 54 · b06

````text
model = torch.compile(model)
````

### PDF page 79 · printed page 54 · b07

````text
with
````

### PDF page 79 · printed page 54 · b08

````text
model = torch.compile(model, mode="max-autotune")
````

### PDF page 79 · printed page 54 · b09

````text
Exercise 2.2: Rerunning code on non-CPU devices
````

### PDF page 79 · printed page 54 · b10

````text
If you have access to a GPU, rerun the code in this chapter on a GPU device and com­
pare the runtimes to the CPU runtimes. 
````

### PDF page 79 · printed page 54 · b11

````text
In case you are curious about how the different model configurations compare on an 
Apple Silicon GPU and a high-end NVIDIA GPU, see table 2.1.
````

### PDF page 79 · printed page 54 · b12

````text
Table 2.1  Token generation speeds and GPU memory usage for different model configurations on 
different hardware
````

### PDF page 79 · printed page 54 · b13

````text
Mode
Hardware
Tokens/sec
GPU memory
````

### PDF page 79 · printed page 54 · b14

````text
Regular
Mac Mini M4 CPU
5
-
````

### PDF page 79 · printed page 54 · b15

````text
Regular compiled
Mac Mini M4 CPU
6
-
````

### PDF page 79 · printed page 54 · b16

````text
KV cache
Mac Mini M4 CPU
28
-
````

### PDF page 79 · printed page 54 · b17

````text
KV cache compiled
Mac Mini M4 CPU
68
-
````

### PDF page 79 · printed page 54 · b18

````text
Regular
Mac Mini M4 GPU
27
-
````

### PDF page 79 · printed page 54 · b19

````text
Regular compiled
Mac Mini M4 GPU
43
-
````

### PDF page 79 · printed page 54 · b20

````text
KV cache
Mac Mini M4 GPU
41
-
````

### PDF page 79 · printed page 54 · visual evidence

Page inventory records 0 embedded image placements and 38 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=79|View original page]]

### PDF page 80 · printed page 55 · b01

````text
	
55
Faster inference via PyTorch model compilation
````

### PDF page 80 · printed page 55 · b02

````text
Table 2.1  Token generation speeds and GPU memory usage for different model configurations on 
different hardware (continued)
````

### PDF page 80 · printed page 55 · b03

````text
Mode
Hardware
Tokens/sec
GPU memory
````

### PDF page 80 · printed page 55 · b04

````text
KV cache compiled
Mac Mini M4 GPU
71
-
````

### PDF page 80 · printed page 55 · b05

````text
Regular
NVIDIA H100 GPU
51
1.55 GB
````

### PDF page 80 · printed page 55 · b06

````text
Regular compiled
NVIDIA H100 GPU
164
1.81 GB
````

### PDF page 80 · printed page 55 · b07

````text
KV cache
NVIDIA H100 GPU
48
1.52 GB
````

### PDF page 80 · printed page 55 · b08

````text
KV cache compiled
NVIDIA H100 GPU
141
1.81 GB
````

### PDF page 80 · printed page 55 · b09

````text
As shown in table 2.1, the NVIDIA GPU delivers the best performance, which is 
expected. The CPU still performs surprisingly well once a KV cache and a compiled 
model are enabled. However, there are a few important details that explain why the 
GPU gains are not larger for this particular setup.
````

### PDF page 80 · printed page 55 · b10

````text
First, the model in this chapter is not optimized for GPUs. The implementation aims 
for a good balance between memory usage and compute speed because memory is the 
main bottleneck for most readers. A GPU-optimized variant would preallocate the full 
K and V tensors up to the maximum context length (in this case, 40 thousand tokens). 
This preallocation avoids repeated concatenation via torch.cat, but it also increases 
memory consumption.
````

### PDF page 80 · printed page 55 · b11

````text
With a large context size, preallocating, for example, 40 thousand entries for both 
K and V adds a noticeable footprint. Another approach would be to let users specify a 
fixed context size at construction time, but that introduces extra configuration over­
head. The KV cache here grows on demand via torch.cat, which is simpler and more 
memory friendly, although concatenating non-preallocated tensors is a bit slower on 
GPUs.
````

### PDF page 80 · printed page 55 · b12

````text
I included a GPU-optimized version in the bonus materials, where the KV cache vari­
ant is slightly faster than the regular version, but it uses more memory (see https://
github.com/rasbt/reasoning-from-scratch/tree/main/ch02/03_optimized-LLM).
````

### PDF page 80 · printed page 55 · b13

````text
Second, the model used for benchmarking is small. Larger models benefit much 
more from KV caching and from GPU-optimized memory layouts. The same holds for 
batched inference, where GPUs can better saturate their compute units. With a larger 
model or a GPU-focused implementation, the performance gap in favor of the NVIDIA 
GPU would be more pronounced.
````

### PDF page 80 · printed page 55 · b14

````text
All examples were run using a single prompt (i.e., a batch size of 1). For readers 
interested in how performance scales with multiple inputs, batched inference is dis­
cussed in appendix E.
````

### PDF page 80 · printed page 55 · visual evidence

Page inventory records 0 embedded image placements and 34 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=80|View original page]]

### PDF page 81 · printed page 56 · b01

````text
56
Chapter 2  Generating text with a pretrained LLM
````

### PDF page 81 · printed page 56 · b02

````text
Summary
````

### PDF page 81 · printed page 56 · b03

````text
¡ Using LLMs to generate text involves multiple key steps:
````

### PDF page 81 · printed page 56 · b04

````text
–	 Setting up the coding environment to run LLM code and install necessary 
````

### PDF page 81 · printed page 56 · b05

````text
dependencies
–	 Loading a pretrained base LLM (such as Qwen3 0.6B), which will be extended 
````

### PDF page 81 · printed page 56 · b06

````text
with reasoning capabilities in later chapters
–	 Initializing and using a tokenizer, which converts text input into token IDs and 
````

### PDF page 81 · printed page 56 · b07

````text
decodes output back to human-readable form
````

### PDF page 81 · printed page 56 · b08

````text
¡ Text generation in LLMs follows a sequential (autoregressive) process, where the 
````

### PDF page 81 · printed page 56 · b09

````text
model generates one token at a time by predicting the next most likely token.
````

### PDF page 81 · printed page 56 · b10

````text
¡ The speed and efficiency of text generation can be improved through
````

### PDF page 81 · printed page 56 · b11

````text
–	 KV caching, which stores intermediate states to avoid recomputing previously 
````

### PDF page 81 · printed page 56 · b12

````text
encountered input tokens at each step
–	 Model compilation using torch.compile, which optimizes runtime performance
````

### PDF page 81 · printed page 56 · b13

````text
¡ This chapter lays the technical foundation for reasoning capabilities in upcom­
````

### PDF page 81 · printed page 56 · b14

````text
ing chapters by implementing a functional, efficient text generation pipeline 
using a pretrained base LLM.
````
