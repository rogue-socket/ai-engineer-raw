# Using larger LLMs

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|Original PDF pages 383–389]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Using larger LLMs

### PDF page 383 · printed page 358 · b01

````text
appendix D
Using larger LLMs
````

### PDF page 383 · printed page 358 · b02

````text
This book uses the 0.6-billion-parameter (0.6B) Qwen3 base model because it is the 
smallest model in the Qwen3 family and therefore the easiest to run on consumer 
hardware. But the same Qwen3Model implementation from appendix C is not limited 
to the 0.6B checkpoint. We can also use it to load larger Qwen3 checkpoints with 
the same PyTorch code we built from scratch. 
````

### PDF page 383 · printed page 358 · b03

````text
In practice, this means that once we understand how to work with the 0.6B model, 
moving to a larger model mainly involves three changes:
````

### PDF page 383 · printed page 358 · b04

````text
¡ Selecting the matching configuration dictionary
````

### PDF page 383 · printed page 358 · b05

````text
¡ Downloading the larger checkpoint from Hugging Face
````

### PDF page 383 · printed page 358 · b06

````text
¡ Loading the appropriate tokenizer for the base or reasoning variant
````

### PDF page 383 · printed page 358 · b07

````text
This appendix illustrates this process using the Qwen3 4B model as an example 
because it is meaningfully stronger than the 0.6B model while still being easier to 
handle than the larger 8B, 14B, and 32B variants.
````

### PDF page 383 · printed page 358 · b08

````text
D.1	
Larger dense Qwen3 configurations
````

### PDF page 383 · printed page 358 · b09

````text
The book’s repository includes configuration dictionaries for several larger Qwen3 
models in the reasoning_from_scratch.appendix_c Python library, listed in table 
D.1. You can also view the source code directly at https://github.com/rasbt/
reasoning-from-scratch/blob/main/reasoning_from_scratch/appendix_c.py.
````

### PDF page 383 · printed page 358 · b10

````text
358
````

### PDF page 383 · printed page 358 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=383|View original page]]

### PDF page 384 · printed page 359 · b01

````text
	
359
Larger dense Qwen3 configurations
````

### PDF page 384 · printed page 359 · b02

````text
Table D.1  Qwen3 configurations (larger than 0.6B)
````

### PDF page 384 · printed page 359 · b03

````text
Model size
Configuration Python dictionary
````

### PDF page 384 · printed page 359 · b04

````text
1.7B
QWEN3_CONFIG_1_7B
````

### PDF page 384 · printed page 359 · b05

````text
4B
QWEN3_CONFIG_4B
````

### PDF page 384 · printed page 359 · b06

````text
8B
QWEN3_CONFIG_8B
````

### PDF page 384 · printed page 359 · b07

````text
14B
QWEN3_CONFIG_14B
````

### PDF page 384 · printed page 359 · b08

````text
32B
QWEN3_CONFIG_32B
````

### PDF page 384 · printed page 359 · b09

````text
The models listed in table D.1 are the dense Qwen3 variants, similar to the Qwen3 
0.6B model used in the book and discussed in appendix C. Here, “dense” means these 
are not the sparse mixture-of-experts (MoE) variants of Qwen3. MoE models are not 
supported by this book’s code, but a from-scratch implementation is available here: 
https://github.com/rasbt/LLMs-from-scratch/tree/main/ch05/11_qwen3.
````

### PDF page 384 · printed page 359 · b10

````text
Figure D.1 summarizes the differences between the models in table D.1 more visu­
ally. As you can see, the different Qwen3 size variants all use the same overall archi­
tecture pattern as the 0.6B model from appendix C. They still use token embeddings, 
grouped-query attention, rotary position embeddings, feedforward layers, and RMS 
normalization. The differences involve the model dimensions, such as the embedding 
size, the number of layers, the number of attention heads, and the feedforward hidden 
dimension.
````

### PDF page 384 · printed page 359 · b11

````text
Table D.2 lists the estimated memory requirements for loading the models into RAM 
(and GPU RAM). As a rough lower bound, storing weights in bfloat16 precision (the 
common default for LLMs) requires about 2 bytes per parameter.
````

### PDF page 384 · printed page 359 · b12

````text
Table D.2  Qwen3 model sizes
````

### PDF page 384 · printed page 359 · b13

````text
Model size
Approximate memory for weights in bfloat16
````

### PDF page 384 · printed page 359 · b14

````text
1.7B
About 3.4 GB
````

### PDF page 384 · printed page 359 · b15

````text
4B
About 8 GB
````

### PDF page 384 · printed page 359 · b16

````text
8B
About 16 GB
````

### PDF page 384 · printed page 359 · b17

````text
14B
About 28 GB
````

### PDF page 384 · printed page 359 · b18

````text
32B
About 64 GB
````

### PDF page 384 · printed page 359 · b19

````text
The numbers in table D.2 are only approximate lower bounds for the weights themselves. 
Actual runtime memory use is higher because we also need memory for activations, 
temporary buffers, the KV cache, and so on. In addition, model loading can temporar­
ily increase memory use because tensors may exist in more than one place while they 
are being copied into the Qwen3Model instance. See the supplementary materials for my 
Build A Large Language Model (From Scratch) book for more details: https://github.com/
rasbt/LLMs-from-scratch/tree/main/ch05/08_memory_efficient_weight_loading.
````

### PDF page 384 · printed page 359 · visual evidence

Page inventory records 0 embedded image placements and 26 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=384|View original page]]

### PDF page 385 · printed page 360 · b01

````text
360
Appendix D  Using larger LLMs
````

### PDF page 385 · printed page 360 · b02

````text
Qwen3 (Dense)
````

### PDF page 385 · printed page 360 · b03

````text
Vocabulary size
of 151,000
````

### PDF page 385 · printed page 360 · b04

````text
Linear output layer
````

### PDF page 385 · printed page 360 · b05

````text
Linear layer
````

### PDF page 385 · printed page 360 · b06

````text
Final RMSNorm
````

### PDF page 385 · printed page 360 · b07

````text
×
````

### PDF page 385 · printed page 360 · b08

````text
Linear layer
````

### PDF page 385 · printed page 360 · b09

````text
SiLU activation
````

### PDF page 385 · printed page 360 · b10

````text
+
````

### PDF page 385 · printed page 360 · b11

````text
Linear layer
````

### PDF page 385 · printed page 360 · b12

````text
Feedforward
````

### PDF page 385 · printed page 360 · b13

````text
RMSNorm 2
````

### PDF page 385 · printed page 360 · b14

````text
Hidden layer dimension
````

### PDF page 385 · printed page 360 · b15

````text
Recommended
native context
length of 32,000
tokens
````

### PDF page 385 · printed page 360 · b16

````text
QKNorm
````

### PDF page 385 · printed page 360 · b17

````text
+
````

### PDF page 385 · printed page 360 · b18

````text
Attention heads
````

### PDF page 385 · printed page 360 · b19

````text
Masked
grouped-query
````

### PDF page 385 · printed page 360 · b20

````text
RoPE
````

### PDF page 385 · printed page 360 · b21

````text
attention
````

### PDF page 385 · printed page 360 · b22

````text
0.6B:  3,072
1.7B:  6,144
4B:  9,728
8B: 12,288
14B: 17,408
32B: 25,600
````

### PDF page 385 · printed page 360 · b23

````text
RMSNorm 1
````

### PDF page 385 · printed page 360 · b24

````text
0.6B: 16
1.7B:  16
4B:  32
8B: 32
14B: 40
32B: 64
````

### PDF page 385 · printed page 360 · b25

````text
Positional embedding layer
````

### PDF page 385 · printed page 360 · b26

````text
Token embedding layer
````

### PDF page 385 · printed page 360 · b27

````text
Embedding dimension
````

### PDF page 385 · printed page 360 · b28

````text
Number of
transformer blocks
````

### PDF page 385 · printed page 360 · b29

````text
Tokenized text
````

### PDF page 385 · printed page 360 · b30

````text
Sample input text
````

### PDF page 385 · printed page 360 · b31

````text
0.6B: 1,024
1.7B: 2,048
   4B: 2,560
   8B: 4,096
````

### PDF page 385 · printed page 360 · b32

````text
0.6B: 28 ×
1.7B: 28 ×
4B: 32 ×
8B: 28 ×
14B: 40 ×
32B: 64 ×
````

### PDF page 385 · printed page 360 · b33

````text
14B: 5,120
32B: 5,120
````

### PDF page 385 · printed page 360 · b34

````text
Figure D.1  Comparison of different Qwen3 variants, from 0.6 billion to 32 billion parameters
````

### PDF page 385 · printed page 360 · b35

````text
D.2	
Downloading larger checkpoints overview
````

### PDF page 385 · printed page 360 · b36

````text
Unlike the 0.6B checkpoints used in this book, which I converted into PyTorch check­
points to minimize external code dependencies, larger official Qwen3 models are typi­
cally distributed as safetensors files, sometimes split across multiple shards.
````

### PDF page 385 · printed page 360 · b37

````text
The reasoning-from-scratch Python library provides a helper function, download_
````

### PDF page 385 · printed page 360 · b38

````text
from_huggingface_from_snapshots, to handle this. This function, which we’ll use in the 
````

### PDF page 385 · printed page 360 · visual evidence

Page inventory records 0 embedded image placements and 93 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=385|View original page]]

### PDF page 386 · printed page 361 · b01

````text
	
361
Loading a larger base model
````

### PDF page 386 · printed page 361 · b02

````text
next section, downloads the Hugging Face snapshot into a local directory and then 
loads either a single model.safetensors file or multiple shards referenced via a model
````

### PDF page 386 · printed page 361 · b03

````text
.safetensors.index.json file.
````

### PDF page 386 · printed page 361 · b04

````text
Because this helper function relies on additional packages that were not required in 
the earlier chapters, you may need to install them first:
````

### PDF page 386 · printed page 361 · b05

````text
uv add huggingface_hub safetensors
````

### PDF page 386 · printed page 361 · b06

````text
or
````

### PDF page 386 · printed page 361 · b07

````text
pip install huggingface_hub safetensors
````

### PDF page 386 · printed page 361 · b08

````text
Once these packages are installed, loading a larger checkpoint follows the same broad 
pattern as before. You’ll need to download the files, instantiate the model, load the 
weights, prepare the tokenizer, and then run the text generation, as you’ll see in the 
next section.
````

### PDF page 386 · printed page 361 · b09

````text
D.3	
Loading a larger base model
````

### PDF page 386 · printed page 361 · b10

````text
We will now walk through a complete example using the official Qwen3 4B base model. 
The first step, shown in listing D.1, is to download the model snapshot from the Hug­
ging Face Model hub (https://huggingface.co/Qwen/Qwen3-4B-Base).
````

### PDF page 386 · printed page 361 · b11

````text
Listing D.1  Downloading model weights
````

### PDF page 386 · printed page 361 · b12

````text
from pathlib import Path
from reasoning_from_scratch.ch02 import get_device
from reasoning_from_scratch.appendix_c import (
    download_from_huggingface_from_snapshots,
)
 
 
device = get_device()
local_dir = Path("qwen3-4b-base")
 
weights = download_from_huggingface_from_snapshots(
    repo_id="Qwen/Qwen3-4B-Base",
    local_dir=local_dir,
)
````

### PDF page 386 · printed page 361 · b13

````text
The local_dir path specifies where the snapshot should be stored on disk. In this 
example, we keep the 4B base model in a dedicated qwen3-4b-base folder so that it 
stays separate from the smaller qwen3 directory used throughout the book.
````

### PDF page 386 · printed page 361 · b14

````text
Next, we use the code in listing D.2 to instantiate the 4B model and load the Hug­
ging Face weights into the from-scratch Qwen3Model implementation.
````

### PDF page 386 · printed page 361 · b15

````text
Listing D.2  Loading weights into Qwen3Model
````

### PDF page 386 · printed page 361 · b16

````text
from reasoning_from_scratch.qwen3 import (
    Qwen3Model,
````

### PDF page 386 · printed page 361 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=386|View original page]]

### PDF page 387 · printed page 362 · b01

````text
362
Appendix D  Using larger LLMs
````

### PDF page 387 · printed page 362 · b02

````text
    load_hf_weights_into_qwen,
)
from reasoning_from_scratch.appendix_c import QWEN3_CONFIG_4B
 
 
model = Qwen3Model(QWEN3_CONFIG_4B)
load_hf_weights_into_qwen(
    model,
    param_config={
        "n_layers": QWEN3_CONFIG_4B["n_layers"],
        "hidden_dim": QWEN3_CONFIG_4B["hidden_dim"],
    },
    params=weights,
)
model.to(device)
model.eval()
````

### PDF page 387 · printed page 362 · b03

````text
The QWEN3_CONFIG_4B dictionary defines the architecture dimensions for the 4B model. 
The load_hf_weights_into_qwen helper then maps the Hugging Face parameter 
names into the parameter names used by our own implementation. After that, model
````

### PDF page 387 · printed page 362 · b04

````text
.to(device) moves the model to the selected device, and model.eval() switches the 
model into inference mode.
````

### PDF page 387 · printed page 362 · b05

````text
After the model is loaded, we prepare the tokenizer.
````

### PDF page 387 · printed page 362 · b06

````text
Listing D.3  Loading the base tokenizer
````

### PDF page 387 · printed page 362 · b07

````text
from reasoning_from_scratch.qwen3 import Qwen3Tokenizer
import shutil
 
tokenizer_src = local_dir / "tokenizer.json"
tokenizer_path = local_dir / "tokenizer-base.json"
 
if not tokenizer_path.exists():
    shutil.copyfile(tokenizer_src, tokenizer_path)
 
tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
````

### PDF page 387 · printed page 362 · b08

````text
The Hugging Face snapshot stores the tokenizer under the generic name tokenizer
````

### PDF page 387 · printed page 362 · b09

````text
.json. In listing D.3, we copy it to tokenizer-base.json so that it is easy to distinguish 
from the reasoning tokenizer that we’ll use in the next section.
````

### PDF page 387 · printed page 362 · b10

````text
We can now use the model for generation exactly as we did with the smaller 0.6B 
model in chapter 2.
````

### PDF page 387 · printed page 362 · b11

````text
Listing D.4  Generating text
````

### PDF page 387 · printed page 362 · b12

````text
import torch
from reasoning_from_scratch.ch02 import (
    generate_text_basic_stream_cache,
)
 
prompt = "Explain large language models in two sentences."
````

### PDF page 387 · printed page 362 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=387|View original page]]

### PDF page 388 · printed page 363 · b01

````text
	
363
Loading a larger reasoning variant
````

### PDF page 388 · printed page 363 · b02

````text
input_ids = torch.tensor(
    tokenizer.encode(prompt),
    device=device,
).unsqueeze(0)
 
for token in generate_text_basic_stream_cache(
    model=model,
    token_ids=input_ids,
    max_new_tokens=64,
    eos_token_id=tokenizer.eos_token_id,
):
    print(tokenizer.decode(token.squeeze(0).tolist()), end="", flush=True)
````

### PDF page 388 · printed page 363 · b03

````text
As in chapter 2, we encode the input prompt, add a batch dimension via unsqueeze(0), 
and then stream the generated tokens one by one.
````

### PDF page 388 · printed page 363 · b04

````text
The output is as follows:
````

### PDF page 388 · printed page 363 · b05

````text
 Large language models are artificial intelligence systems that use deep learning 
techniques to understand and generate human-like text. They are trained on vast 
amounts of data and can perform a wide range of natural language processing tasks, 
such as translation, summarization, and question answering.
````

### PDF page 388 · printed page 363 · b06

````text
This is a nice property of reusing the same Qwen3Model abstraction across model sizes. 
Once the checkpoint and tokenizer are set up correctly, the inference code looks 
essentially the same.
````

### PDF page 388 · printed page 363 · b07

````text
D.4	
Loading a larger reasoning variant
````

### PDF page 388 · printed page 363 · b08

````text
The same idea also works for larger reasoning-style Qwen3 models. The architecture 
for a given model size stays the same. Compared to the previous section, only the 
checkpoint and tokenizer settings change.
````

### PDF page 388 · printed page 363 · b09

````text
For example, to load the 4B reasoning variant instead of the 4B base variant, we 
would
````

### PDF page 388 · printed page 363 · b10

````text
¡ Switch the repository ID from Qwen/Qwen3-4B-Base to Qwen/Qwen3-4B
````

### PDF page 388 · printed page 363 · b11

````text
¡ Copy or rename the tokenizer.json file to tokenizer-reasoning.json
````

### PDF page 388 · printed page 363 · b12

````text
¡ Initialize the tokenizer using the code in listing D.5
````

### PDF page 388 · printed page 363 · b13

````text
Listing D.5  Loading the reasoning tokenizer
````

### PDF page 388 · printed page 363 · b14

````text
tokenizer = Qwen3Tokenizer(
    tokenizer_file_path=tokenizer_path,
    apply_chat_template=True,
    add_generation_prompt=True,
    add_thinking=True,
)
````

### PDF page 388 · printed page 363 · b15

````text
These three tokenizer settings match the chat-style prompt formatting used by the rea­
soning models, as discussed in chapters 2 and 8. In other words, we still use the same 
````

### PDF page 388 · printed page 363 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=388|View original page]]

### PDF page 389 · printed page 364 · b01

````text
364
Appendix D  Using larger LLMs
````

### PDF page 389 · printed page 364 · b02

````text
4B architecture configuration (QWEN3_CONFIG_4B), but we pair it with the reasoning 
checkpoint and the reasoning-style tokenizer behavior.
````

### PDF page 389 · printed page 364 · b03

````text
The rest of the model-loading and model-use code stays the same. We still download 
the snapshot, instantiate Qwen3Model(QWEN3_CONFIG_4B), load the weights via load_hf_
````

### PDF page 389 · printed page 364 · b04

````text
weights_into_qwen, move the model to the target device, and generate text using the 
same streaming function from chapter 2.
````

### PDF page 389 · printed page 364 · b05

````text
D.5	
Practical recommendations
````

### PDF page 389 · printed page 364 · b06

````text
The main point of this appendix is that the same from-scratch model code from appen­
dix C can be reused across larger official Qwen3 checkpoints, provided that you select 
the matching configuration dictionary and tokenizer setup. This means moving to a 
larger model is mostly a matter of loading a different checkpoint and configuration 
rather than learning an entirely new concept.
````

### PDF page 389 · printed page 364 · b07

````text
If you want to experiment beyond the 4B example shown here, the 1.7B and 8B 
variants are natural next steps. The 1.7B model is a modest step up from 0.6B if 4B is 
too resource intensive for your hardware. The 8B model is substantially larger and may 
produce stronger outputs if your hardware can handle it. 
````
