# Qwen3 LLM source code

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=361|Original PDF pages 361–382]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Qwen3 LLM source code

### PDF page 361 · printed page 336 · b01

````text
appendix C
Qwen3 LLM source code
````

### PDF page 361 · printed page 336 · b02

````text
Although this is a “from scratch” book, that part of the title refers to the reason­
ing techniques, not to the LLM itself. Implementing an LLM entirely from scratch 
would require a separate book, such as my Build a Large Language Model (From 
Scratch), also available from Manning (http://mng.bz/orYv).
````

### PDF page 361 · printed page 336 · b03

````text
If you’re interested in the Qwen3 implementation used in this book, this appen­
dix lists the source code for the Qwen3Model model that I implemented and that we 
import from the book’s reasoning_from_scratch Python package:
````

### PDF page 361 · printed page 336 · b04

````text
from reasoning_from_scratch.qwen3 import Qwen3Model, Qwen3Tokenizer
````

### PDF page 361 · printed page 336 · b05

````text
As shown in figure C.1, the Qwen3 architecture is very similar to GPT-2, which I 
cover in my Build A Large Language Model (From Scratch) book. While familiarity with 
GPT-2 is not required for this book, this appendix includes comparisons to GPT-2 
for readers who are familiar with it. In fact, I wrote the Qwen3 implementation by 
porting the GPT-2 model from my other book, piece by piece, into the Qwen3 archi­
tecture so that it follows similar style conventions and is easier to read.
````

### PDF page 361 · printed page 336 · b06

````text
As shown in figure C.1, Qwen3 (released in 2025) and GPT-2 (released in 2019) 
are broadly similar in that they are both based on the decoder submodule of the 
original Transformer architecture. But some design choices have evolved since 2019. 
Note that most of the design choices found in Qwen3 are not unique to Qwen3 
but are found in many other contemporary LLMs, as I discussed in “The Big LLM 
````

### PDF page 361 · printed page 336 · b07

````text
336
````

### PDF page 361 · printed page 336 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=361|View original page]]

### PDF page 362 · printed page 337 · b01

````text
	
337
﻿
````

### PDF page 362 · printed page 337 · b02

````text
Appendix C  Qwen3 LLM source code
````

### PDF page 362 · printed page 337 · b03

````text
Qwen3 (2025)
````

### PDF page 362 · printed page 337 · b04

````text
GPT-2 (2019)
````

### PDF page 362 · printed page 337 · b05

````text
Sample output text
````

### PDF page 362 · printed page 337 · b06

````text
Sample output text
````

### PDF page 362 · printed page 337 · b07

````text
Output processing steps
````

### PDF page 362 · printed page 337 · b08

````text
Output processing steps
````

### PDF page 362 · printed page 337 · b09

````text
Linear output layer
````

### PDF page 362 · printed page 337 · b10

````text
Linear output layer
````

### PDF page 362 · printed page 337 · b11

````text
Final RMSNorm
````

### PDF page 362 · printed page 337 · b12

````text
Final LayerNorm
````

### PDF page 362 · printed page 337 · b13

````text
Feedforward is a
mini neural network
composed of linear
layer and nonlinear
activation functions.
````

### PDF page 362 · printed page 337 · b14

````text
+
````

### PDF page 362 · printed page 337 · b15

````text
+
````

### PDF page 362 · printed page 337 · b16

````text
Dropout
````

### PDF page 362 · printed page 337 · b17

````text
Feedforward
````

### PDF page 362 · printed page 337 · b18

````text
Feedforward
````

### PDF page 362 · printed page 337 · b19

````text
A type of data
normalization layer
````

### PDF page 362 · printed page 337 · b20

````text
RMSNorm 2
````

### PDF page 362 · printed page 337 · b21

````text
LayerNorm 2
````

### PDF page 362 · printed page 337 · b22

````text
QKNorm
````

### PDF page 362 · printed page 337 · b23

````text
+
````

### PDF page 362 · printed page 337 · b24

````text
+
````

### PDF page 362 · printed page 337 · b25

````text
Dropout
````

### PDF page 362 · printed page 337 · b26

````text
Grouped-query
````

### PDF page 362 · printed page 337 · b27

````text
RoPE
````

### PDF page 362 · printed page 337 · b28

````text
attention
````

### PDF page 362 · printed page 337 · b29

````text
Multihead
````

### PDF page 362 · printed page 337 · b30

````text
Additional
normalization
````

### PDF page 362 · printed page 337 · b31

````text
attention
````

### PDF page 362 · printed page 337 · b32

````text
RMSNorm 1
````

### PDF page 362 · printed page 337 · b33

````text
LayerNorm 1
````

### PDF page 362 · printed page 337 · b34

````text
28 ×
````

### PDF page 362 · printed page 337 · b35

````text
12 ×
Dropout
````

### PDF page 362 · printed page 337 · b36

````text
This block is
repeated 28 times.
````

### PDF page 362 · printed page 337 · b37

````text
Positional embedding layer
````

### PDF page 362 · printed page 337 · b38

````text
Positional embedding layer
````

### PDF page 362 · printed page 337 · b39

````text
Token embedding layer
````

### PDF page 362 · printed page 337 · b40

````text
Token embedding layer
````

### PDF page 362 · printed page 337 · b41

````text
Tokenized text
````

### PDF page 362 · printed page 337 · b42

````text
Tokenized text
````

### PDF page 362 · printed page 337 · b43

````text
Arrows depict how
the data flows
through the LLM.
````

### PDF page 362 · printed page 337 · b44

````text
Sample input text
````

### PDF page 362 · printed page 337 · b45

````text
Sample input text
````

### PDF page 362 · printed page 337 · b46

````text
Figure C.1  Architectural comparison between Qwen3 and GPT-2. Both models process text through embedding 
layers and stacked transformer blocks, but they differ in certain design choices.
````

### PDF page 362 · printed page 337 · b47

````text
Architecture Comparison” (https://magazine.sebastianraschka.com/p/the-big-llm
-architecture-comparison).
````

### PDF page 362 · printed page 337 · b48

````text
If you’re new to LLMs and want to understand how these architectures are imple­
mented, I recommend starting with GPT-2. Its design is simpler to implement, which 
makes it an easier entry point before exploring more modern variations.
````

### PDF page 362 · printed page 337 · visual evidence

Page inventory records 0 embedded image placements and 141 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=362|View original page]]

### PDF page 363 · printed page 338 · b01

````text
338
Appendix C  Qwen3 LLM source code
````

### PDF page 363 · printed page 338 · b02

````text
Since this book does not focus on architecture implementations, the rest of this 
appendix provides only a brief overview of Qwen3’s code.
````

### PDF page 363 · printed page 338 · b03

````text
C.1	
RMSNorm
````

### PDF page 363 · printed page 338 · b04

````text
In contrast to GPT-2, which used standard LayerNorm, the newer Qwen3 architecture 
uses root mean square layer normalization (RMSNorm). This trend has become increas­
ingly common in recent model architectures.
````

### PDF page 363 · printed page 338 · b05

````text
RMSNorm fulfills the same core function as LayerNorm: normalizing layer activa­
tions to stabilize and improve training. But it simplifies the computation by removing 
the mean-centering step, as shown in figure C.2. This means that activations are still 
normalized, but they are not centered at 0.
````

### PDF page 363 · printed page 338 · b06

````text
Mean and variance
in reasonable range
````

### PDF page 363 · printed page 338 · b07

````text
Zero-centered mean and unit
variance after normalization
````

### PDF page 363 · printed page 338 · b08

````text
0.25
0.63
0.00
1.54
1.71
0.50
````

### PDF page 363 · printed page 338 · b09

````text
-0.82
-0.22
-1.21
1.21
1.47
-0.43
````

### PDF page 363 · printed page 338 · b10

````text
Mean = 0.77
Variance = 0.41
````

### PDF page 363 · printed page 338 · b11

````text
Mean = 0.00
Variance = 1.00
````

### PDF page 363 · printed page 338 · b12

````text
Apply RMSNorm
````

### PDF page 363 · printed page 338 · b13

````text
Apply LayerNorm
````

### PDF page 363 · printed page 338 · b14

````text
5.61
14.32
0.00
34.88
38.70
11.29
````

### PDF page 363 · printed page 338 · b15

````text
 
5.61
14.32
0.00
34.88
38.70
11.29
````

### PDF page 363 · printed page 338 · b16

````text
Mean = 17.47
Variance = 207.91
````

### PDF page 363 · printed page 338 · b17

````text
Mean = 17.47
Variance = 207.91
````

### PDF page 363 · printed page 338 · b18

````text
Layer outputs
````

### PDF page 363 · printed page 338 · b19

````text
Layer inputs,
where the 5 values
represent a single
training example
````

### PDF page 363 · printed page 338 · b20

````text
2.09
-9.72
-7.55
3.24
-1.09
````

### PDF page 363 · printed page 338 · b21

````text
2.09
-9.72
-7.55
3.24
-1.09
````

### PDF page 363 · printed page 338 · b22

````text
Figure C.2  Comparison of LayerNorm (used in GPT-2) and RMSNorm (used in Qwen3). LayerNorm (right) 
normalizes activations so that their average value (mean) is exactly zero and their spread (variance) is exactly one. 
RMSNorm (left) instead scales activations based on their root mean square, which does not enforce zero mean or 
unit variance, but still keeps the mean and variance within a reasonable range for stable training.
````

### PDF page 363 · printed page 338 · b23

````text
As you can see in figure C.2, both LayerNorm and RMSNorm scale the layer outputs to 
a reasonable range.
````

### PDF page 363 · printed page 338 · b24

````text
LayerNorm subtracts the mean and divides by the standard deviation so that the 
layer outputs have zero mean and unit variance (a variance of one and a standard devia­
tion of one), which results in favorable gradient properties for stable training.
````

### PDF page 363 · printed page 338 · b25

````text
RMSNorm divides the inputs by the root mean square. This scales activations to a 
comparable magnitude without enforcing zero mean or unit variance. In the example 
shown in figure C.2, the mean is 0.77 and the variance is 0.41.
````

### PDF page 363 · printed page 338 · b26

````text
Both LayerNorm and RMSNorm stabilize activation scales and improve optimiza­
tion, but RMSNorm is often preferred in large-scale LLMs because it is computationally 
````

### PDF page 363 · printed page 338 · visual evidence

Page inventory records 0 embedded image placements and 261 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=363|View original page]]

### PDF page 364 · printed page 339 · b01

````text
	
339
Feedforward module
````

### PDF page 364 · printed page 339 · b02

````text
cheaper. Unlike LayerNorm, RMSNorm does not use a bias (shift) term by default, 
which reduces the number of trainable parameters. Moreover, RMSNorm reduces the 
expensive mean and variance computations to a single root-mean-square operation. 
This reduces the number of cross-feature reductions from two to one, which lowers 
communication overhead on GPUs and slightly improves training efficiency.
````

### PDF page 364 · printed page 339 · b03

````text
The following listing shows what RMSNorm looks like in code.
````

### PDF page 364 · printed page 339 · b04

````text
Listing C.1  RMSNorm
````

### PDF page 364 · printed page 339 · b05

````text
import torch.nn as nn
 
class RMSNorm(nn.Module):
 
    def __init__(
        self,
        emb_dim,
        eps=1e-6,
        bias=False,
        qwen3_compatible=True,
    ):
        super().__init__()
        self.eps = eps
        self.qwen3_compatible = qwen3_compatible
        self.scale = nn.Parameter(torch.ones(emb_dim))
        self.shift = nn.Parameter(torch.zeros(emb_dim)) if bias else None
 
    def forward(self, x):
        input_dtype = x.dtype
 
        if self.qwen3_compatible:
            x = x.to(torch.float32)
 
        variance = x.pow(2).mean(dim=-1, keepdim=True)
        norm_x = x * torch.rsqrt(variance + self.eps)
        norm_x = norm_x * self.scale
 
        if self.shift is not None:
            norm_x = norm_x + self.shift
 
        return norm_x.to(input_dtype)
````

### PDF page 364 · printed page 339 · b06

````text
Note that, for brevity, this appendix does not provide detailed code walk-throughs for 
each LLM component. Instead, in section C.6, we’ll integrate all the components into 
the Qwen3Model class, load the pretrained weights into it, and then use this model to 
generate text in section C.9.
````

### PDF page 364 · printed page 339 · b07

````text
C.2	
Feedforward module
````

### PDF page 364 · printed page 339 · b08

````text
The feedforward module (a small multilayer perceptron) is replaced with a gated linear 
unit (GLU) variant introduced in a 2020 paper, “GLU Variants Improve Transformer” 
(https://arxiv.org/abs/2002.05202). In this design, the standard two fully connected 
layers are replaced with three, as shown in figure C.3.
````

### PDF page 364 · printed page 339 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=364|View original page]]

### PDF page 365 · printed page 340 · b01

````text
340
Appendix C  Qwen3 LLM source code
````

### PDF page 365 · printed page 340 · b02

````text
GPT-2 (2019)
````

### PDF page 365 · printed page 340 · b03

````text
Linear output layer
````

### PDF page 365 · printed page 340 · b04

````text
Linear layer 2
````

### PDF page 365 · printed page 340 · b05

````text
Final LayerNorm
````

### PDF page 365 · printed page 340 · b06

````text
Activation function
````

### PDF page 365 · printed page 340 · b07

````text
+
````

### PDF page 365 · printed page 340 · b08

````text
Dropout
````

### PDF page 365 · printed page 340 · b09

````text
Linear layer 1
````

### PDF page 365 · printed page 340 · b10

````text
Feedforward
````

### PDF page 365 · printed page 340 · b11

````text
A mini neural network with two linear
(fully connected) layers and a nonlinear
activation function in between
````

### PDF page 365 · printed page 340 · b12

````text
Qwen3 (2025)
````

### PDF page 365 · printed page 340 · b13

````text
Product of two linear
components
````

### PDF page 365 · printed page 340 · b14

````text
Linear output layer
````

### PDF page 365 · printed page 340 · b15

````text
Linear layer 3
````

### PDF page 365 · printed page 340 · b16

````text
Final RMSNorm
````

### PDF page 365 · printed page 340 · b17

````text
×
````

### PDF page 365 · printed page 340 · b18

````text
Linear layer 2
````

### PDF page 365 · printed page 340 · b19

````text
Activation function
````

### PDF page 365 · printed page 340 · b20

````text
+
````

### PDF page 365 · printed page 340 · b21

````text
Linear layer 1
````

### PDF page 365 · printed page 340 · b22

````text
Feedforward
````

### PDF page 365 · printed page 340 · b23

````text
Figure C.3  In GPT-2 (top), the feedforward module consists of two fully connected (linear) layers separated by a 
nonlinear activation function. In Qwen3 (bottom), this module is a gated linear unit (GLU) variant that adds a third 
linear layer (linear layer 3) and multiplies its output elementwise with the activated output of linear layer 1.
````

### PDF page 365 · printed page 340 · b24

````text
Qwen3’s feedforward module, shown in figure C.3, can be implemented as shown in 
the next listing.
````

### PDF page 365 · printed page 340 · b25

````text
Listing C.2  Qwen3’s feedforward module
````

### PDF page 365 · printed page 340 · b26

````text
class FeedForward(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.fc1 = nn.Linear(
````

### PDF page 365 · printed page 340 · visual evidence

Page inventory records 0 embedded image placements and 106 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=365|View original page]]

### PDF page 366 · printed page 341 · b01

````text
	
341
Feedforward module
````

### PDF page 366 · printed page 341 · b02

````text
The non-linear activation 
function here is a SiLU function, 
which will be discussed later.
````

### PDF page 366 · printed page 341 · b03

````text
            cfg["emb_dim"], cfg["hidden_dim"], dtype=cfg["dtype"],
            bias=False
        )
        self.fc2 = nn.Linear(
            cfg["emb_dim"], cfg["hidden_dim"], dtype=cfg["dtype"],
            bias=False
        )
        self.fc3 = nn.Linear(
            cfg["hidden_dim"], cfg["emb_dim"], dtype=cfg["dtype"],
            bias=False
        )
 
    def forward(self, x):
        x_fc1 = self.fc1(x)
        x_fc2 = self.fc2(x)
        x = nn.functional.silu(x_fc1) * x_fc2  
        return self.fc3(x)
````

### PDF page 366 · printed page 341 · b04

````text
At first glance, it might seem that the GLU feedforward variant used in Qwen3 should 
outperform the standard feedforward variant in GPT-2, simply because it adds an extra 
linear layer (three instead of two) and therefore appears to have more parameters.
````

### PDF page 366 · printed page 341 · b05

````text
But this intuition is misleading. The fc1 and fc2 layers in the GLU variant are each 
half the width of the fc1 layer in a standard feedforward module, so the GLU variant 
has fewer parameters.
````

### PDF page 366 · printed page 341 · b06

````text
To illustrate this with a concrete example, suppose the input dimension to linear 
layer 1 in figure C.3 is 1,024. This corresponds to cfg["emb_dim"] in listing C.2. The out­
put dimension of fc1 is 3,072 (cfg["hidden_dim"]). These are the actual numbers used 
in the Qwen3 0.6B variant. In this case, we have the following parameter counts for the 
GLU variant in listing C.2:
````

### PDF page 366 · printed page 341 · b07

````text
¡ fc1: 1024 × 3,072 = 3,145,728
````

### PDF page 366 · printed page 341 · b08

````text
¡ fc2: 1024 × 3,072 = 3,145,728
````

### PDF page 366 · printed page 341 · b09

````text
¡ fc3: 1024 × 3,072 = 3,145,728
````

### PDF page 366 · printed page 341 · b10

````text
¡ Total: 3 × 3,145,728 = 9,437,184 parameters
````

### PDF page 366 · printed page 341 · b11

````text
If we assume that fc1 in this GLU variant has half the width typically chosen for fc1 in 
a standard feedforward module, the parameter counts of the standard feedforward 
module would be as follows:
````

### PDF page 366 · printed page 341 · b12

````text
¡ fc1: 1024 × 2 × 3,072 = 6,291,456
````

### PDF page 366 · printed page 341 · b13

````text
¡ fc2: 1024 × 2 × 3,072 = 6,291,456
````

### PDF page 366 · printed page 341 · b14

````text
¡ Total: 2 × 6,291,456 = 12,582,912 parameters
````

### PDF page 366 · printed page 341 · b15

````text
While GLU variants usually have fewer parameters than regular feedforward mod­
ules, they perform better. The improvement comes from the additional multiplicative 
interaction introduced by the gating mechanism, activation(x_fc1) * x_fc2, which 
increases the model’s expressivity. This is similar to how deeper, slimmer networks can 
outperform shallower, wider ones, given proper training.
````

### PDF page 366 · printed page 341 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=366|View original page]]

### PDF page 367 · printed page 342 · b01

````text
342
Appendix C  Qwen3 LLM source code
````

### PDF page 367 · printed page 342 · b02

````text
Before we proceed to the next section, there is one more thing to address. Note that the 
feedforward module shown in figure C.3 contains an element labeled “Activation func­
tion,” but we used an nn.functional.silu activation as a concrete example in listing C.2.
````

### PDF page 367 · printed page 342 · b03

````text
Historically, activation functions were a hot topic of debate until the deep learning 
community largely converged on the rectified linear unit (ReLU) more than a decade 
ago. ReLU is simple and computationally cheap, but it has a sharp kink at zero. This 
motivated researchers to explore smoother functions such as the Gaussian error linear 
unit (GELU) and the sigmoid linear unit (SiLU), as shown in figure C.4.
````

### PDF page 367 · printed page 342 · b04

````text
Linear layer 3
````

### PDF page 367 · printed page 342 · b05

````text
×
````

### PDF page 367 · printed page 342 · b06

````text
Linear layer 2
````

### PDF page 367 · printed page 342 · b07

````text
Activation function
````

### PDF page 367 · printed page 342 · b08

````text
Linear layer 1
````

### PDF page 367 · printed page 342 · b09

````text
Feedforward module
````

### PDF page 367 · printed page 342 · b10

````text
Activation
function
formulas
````

### PDF page 367 · printed page 342 · b11

````text
Activation function
output value
````

### PDF page 367 · printed page 342 · b12

````text
Activation function input value
````

### PDF page 367 · printed page 342 · b13

````text
Figure C.4  Different activation functions that can be used in a feedforward module (neural network). GELU and 
SiLU (Swish) offer smooth alternatives to ReLU, which has a sharp kink at input zero.
````

### PDF page 367 · printed page 342 · visual evidence

Page inventory records 1 embedded image placements and 37 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=367|View original page]]

### PDF page 368 · printed page 343 · b01

````text
	
343
Rotary position embeddings
````

### PDF page 368 · printed page 343 · b02

````text
GELU involves the Gaussian cumulative distribution function (CDF). Computing this 
CDF is slow because it uses piecewise logic and exponentials, which makes it hard to 
write fused, optimized GPU kernels, although a tanh approximation uses cheaper oper­
ations and runs faster with near-identical results. In short, while GELU produces smooth 
activation curves, it is overall computationally more expensive than simpler functions.
````

### PDF page 368 · printed page 343 · b03

````text
Newer models have largely replaced GELU with the SiLU (also known as Swish) func­
tion, which smoothly suppresses large negative inputs toward ~0 and is approximately 
linear for large positive inputs, as shown in figure C.4.
````

### PDF page 368 · printed page 343 · b04

````text
SiLU has similar smoothness, but it is slightly cheaper to compute than GELU and 
offers comparable modeling performance. In practice, SiLU is now used in most archi­
tectures, while GELU remains in use in only some models, such as Google’s Gemma 
open-weight LLM. In the implementation of the feedforward module in listing C.2, the 
SiLU function is called via nn.functional.silu. The feedforward module in listing C.2 
is also often called SwiGLU, an abbreviation derived from the terms Swish and GLU.
````

### PDF page 368 · printed page 343 · b05

````text
C.3	
Rotary position embeddings
````

### PDF page 368 · printed page 343 · b06

````text
In transformer-based LLMs, positional encoding is necessary because of the attention 
mechanism. By default, attention treats the input tokens as if they have no order. In the 
original GPT architecture, absolute positional embeddings addressed this by adding a 
learned embedding vector for each position in the sequence, which is then added to 
the token embeddings.
````

### PDF page 368 · printed page 343 · b07

````text
RoPE (short for rotary position embeddings) uses a different approach: instead of adding 
position information as separate embeddings, it encodes that information by rotating 
the query and key vectors in the attention mechanism in a way that depends on each 
token’s position (the attention mechanism is discussed in the next section). RoPE is an 
elegant idea, but it is also a large topic in itself. If you’re interested, you can find more 
information in the original RoPE paper, “RoFormer: Enhanced Transformer with Rotary 
Position Embedding,” at https://arxiv.org/abs/2104.09864. (RoPE was first introduced 
in 2021, and it became widely adopted with the release of the original Llama model in 
2023. It has since become a staple in modern LLMs, so it is not unique to Qwen3.)
RoPE can be implemented in two mathematically equivalent ways: the interleaved 
form, which pairs adjacent dimensions for rotation, or the two-halves form, which splits 
the dimension into cosine and sine halves for convenience. The next listing implements 
the two-halves variant, which can be easier to read.
````

### PDF page 368 · printed page 343 · b08

````text
Listing C.3  RoPE functions
````

### PDF page 368 · printed page 343 · b09

````text
import torch
 
 
def compute_rope_params(head_dim, theta_base=10_000, context_length=4096,
                        dtype=torch.float32):
    assert head_dim % 2 == 0, "Embedding dimension must be even"
    inv_freq = 1.0 / (theta_base ** (
````

### PDF page 368 · printed page 343 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=368|View original page]]

### PDF page 369 · printed page 344 · b01

````text
344
Appendix C  Qwen3 LLM source code
````

### PDF page 369 · printed page 344 · b02

````text
The shape is (batch_size, 
num_heads, seq_len, head_dim).
````

### PDF page 369 · printed page 344 · b03

````text
Split x into first half 
and second half.
````

### PDF page 369 · printed page 344 · b04

````text
It’s ok to use lower-precision after 
applying cos and sin rotation.
````

### PDF page 369 · printed page 344 · b05

````text
        torch.arange(0, head_dim, 2, dtype=dtype)[: (head_dim // 2)].float()
        / head_dim
    ))
    positions = torch.arange(context_length, dtype=dtype)
    angles = positions[:, None] * inv_freq[None, :]
    angles = torch.cat([angles, angles], dim=1)
 
    cos = torch.cos(angles)
    sin = torch.sin(angles)
 
    return cos, sin
 
 
def apply_rope(x, cos, sin, offset=0):
    batch_size, num_heads, seq_len, head_dim = x.shape    
    assert head_dim % 2 == 0, "Head dimension must be even"
 
    x1 = x[..., : head_dim // 2]  # First half    
    x2 = x[..., head_dim // 2:]  # Second half    
 
    
    cos = cos[offset:offset + seq_len, :].unsqueeze(0).unsqueeze(0)
    sin = sin[offset:offset + seq_len, :].unsqueeze(0).unsqueeze(0)
    # Shape after:  (1, 1, seq_len, head_dim)
 
    rotated = torch.cat((-x2, x1), dim=-1)
    x_rotated = (x * cos) + (rotated * sin)
 
    return x_rotated.to(dtype=x.dtype)    
````

### PDF page 369 · printed page 344 · b06

````text
The RoPE code in listing C.3 will be used in the grouped query attention mechanism 
discussed in section C.4.
````

### PDF page 369 · printed page 344 · b07

````text
RoPE implementation variants
````

### PDF page 369 · printed page 344 · b08

````text
If you’re familiar with the original RoPE paper (https://arxiv.org/abs/2104.09864), 
you may be wondering about the particular implementation I have chosen. There are 
two common styles for implementing RoPE, which are mathematically equivalent. The 
implementations mainly differ in how the rotation matrix pairs dimensions. I chose 
the split-halves style because it is a bit easier to read and implement.
````

### PDF page 369 · printed page 344 · b09

````text
1) Split-halves style (this book, Hugging Face Transformers):
      [ x0   x1   x2   x3   x4   x5   x6   x7 ]
        │    │    │    │    │    │    │    │
        ▼    ▼    ▼    ▼    ▼    ▼    ▼    ▼
       cos  cos  cos  cos  sin  sin  sin  sin
````

### PDF page 369 · printed page 344 · b10

````text
This is the rotation matrix:
````

### PDF page 369 · printed page 344 · b11

````text
      [ cosθ   -sinθ    0      0   ... ]
      [ sinθ    cosθ    0      0   ... ]
      [  0       0    cosθ   -sinθ ... ]
      [  0       0    sinθ    cosθ ... ]
````

### PDF page 369 · printed page 344 · visual evidence

Page inventory records 0 embedded image placements and 17 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=369|View original page]]

### PDF page 370 · printed page 345 · b01

````text
	
345
Grouped query attention
````

### PDF page 370 · printed page 345 · b02

````text
Here, the embedding dimensions are split into two halves, and each one is rotated in 
blocks.
````

### PDF page 370 · printed page 345 · b03

````text
The interleaved (even/odd) RoPE style from the original paper (and the official Llama 
code repository) looks like this:
````

### PDF page 370 · printed page 345 · b04

````text
      [ x0   x1   x2   x3   x4   x5   x6   x7 ]
        │    │    │    │    │    │    │    │
        ▼    ▼    ▼    ▼    ▼    ▼    ▼    ▼
       cos  sin  cos  sin  cos  sin  cos  sin
````

### PDF page 370 · printed page 345 · b05

````text
This is the rotation matrix:
````

### PDF page 370 · printed page 345 · b06

````text
      [ cosθ  -sinθ    0      0   ... ]
      [ sinθ   cosθ    0      0   ... ]
      [  0      0    cosθ   -sinθ ... ]
      [  0      0    sinθ    cosθ ... ]
````

### PDF page 370 · printed page 345 · b07

````text
Here, embedding dimensions are interleaved as even/odd cosine/sine pairs.
````

### PDF page 370 · printed page 345 · b08

````text
Both layouts encode the same relative positions. The only difference is in how the 
dimensions are paired.
````

### PDF page 370 · printed page 345 · b09

````text
C.4	
Grouped query attention
````

### PDF page 370 · printed page 345 · b10

````text
Grouped query attention (GQA) has become the standard, more compute- and parameter-­
efficient alternative to the original multihead attention (MHA) mechanism. Unlike MHA, 
where each head has its own set of keys and values, GQA reduces memory usage by group­
ing multiple heads to share the same key and value projections, as shown in figure C.5.
````

### PDF page 370 · printed page 345 · b11

````text
Multihead attention (MHA)
````

### PDF page 370 · printed page 345 · b12

````text
Grouped query attention (GQA)
````

### PDF page 370 · printed page 345 · b13

````text
Values
````

### PDF page 370 · printed page 345 · b14

````text
v
v
v
v
````

### PDF page 370 · printed page 345 · b15

````text
v
v
````

### PDF page 370 · printed page 345 · b16

````text
Sharing the
same key and
value heads for
multiple query
heads
````

### PDF page 370 · printed page 345 · b17

````text
Keys
````

### PDF page 370 · printed page 345 · b18

````text
k
k
k
k
````

### PDF page 370 · printed page 345 · b19

````text
k
k
````

### PDF page 370 · printed page 345 · b20

````text
Queries
````

### PDF page 370 · printed page 345 · b21

````text
q
q
q
q
````

### PDF page 370 · printed page 345 · b22

````text
q
q
q
q
````

### PDF page 370 · printed page 345 · b23

````text
Head 1 Head 2
Head 3
Head 4
Head 1
Head 2
Head 3
Head 4
````

### PDF page 370 · printed page 345 · b24

````text
Figure C.5  A comparison of MHA and GQA. Here, the group size is 2, meaning that a key-value pair is 
shared by 2 queries.
````

### PDF page 370 · printed page 345 · visual evidence

Page inventory records 0 embedded image placements and 69 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=370|View original page]]

### PDF page 371 · printed page 346 · b01

````text
346
Appendix C  Qwen3 LLM source code
````

### PDF page 371 · printed page 346 · b02

````text
The core idea behind GQA is to reduce the number of key and value heads by shar­
ing them across multiple query heads. This both lowers the model’s parameter count 
and reduces memory bandwidth use for key and value tensors during inference, since 
fewer keys and values need to be stored and retrieved from the KV cache (discussed in 
section C.7).
````

### PDF page 371 · printed page 346 · b03

````text
While GQA is primarily a computational efficiency workaround for MHA, abla­
tion studies presented in the original GQA paper, “GQA: Training Generalized 
Multi-Query Transformer Models from Multi-Head Checkpoints” (https://arxiv.org/
abs/2305.13245), show that it performs comparably to standard MHA in LLM model­
ing performance.
````

### PDF page 371 · printed page 346 · b04

````text
The next listing implements the GQA mechanism with KV cache support.
````

### PDF page 371 · printed page 346 · b05

````text
Listing C.4  Grouped query attention
````

### PDF page 371 · printed page 346 · b06

````text
class GroupedQueryAttention(nn.Module):
    def __init__(self, d_in, num_heads, num_kv_groups, head_dim=None,
                 qk_norm=False, dtype=None):
        super().__init__()
        assert num_heads % num_kv_groups == 0
 
        self.num_heads = num_heads
        self.num_kv_groups = num_kv_groups
        self.group_size = num_heads // num_kv_groups
 
        if head_dim is None:
            assert d_in % num_heads == 0
            head_dim = d_in // num_heads
 
        self.head_dim = head_dim
        self.d_out = num_heads * head_dim
 
        self.W_query = nn.Linear(
            d_in, self.d_out, bias=False, dtype=dtype
        )
        self.W_key = nn.Linear(
            d_in, num_kv_groups * head_dim, bias=False,dtype=dtype
        )
        self.W_value = nn.Linear(
            d_in, num_kv_groups * head_dim, bias=False, dtype=dtype
        )
 
        self.out_proj = nn.Linear(self.d_out, d_in, bias=False, dtype=dtype)
 
        if qk_norm:
            self.q_norm = RMSNorm(head_dim, eps=1e-6)
            self.k_norm = RMSNorm(head_dim, eps=1e-6)
        else:
            self.q_norm = self.k_norm = None
 
    def forward(self, x, mask, cos, sin, start_pos=0, cache=None):
        b, num_tokens, _ = x.shape
 
````

### PDF page 371 · printed page 346 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=371|View original page]]

### PDF page 372 · printed page 347 · b01

````text
	
347
Grouped query attention
````

### PDF page 372 · printed page 347 · b02

````text
The shapes are (b, num_tokens, 
num_kv_groups * head_dim).
````

### PDF page 372 · printed page 347 · b03

````text
The shape is 
(b, num_tokens, 
num_heads * 
head_dim).
````

### PDF page 372 · printed page 347 · b04

````text
Reset RoPE.
````

### PDF page 372 · printed page 347 · b05

````text
Expand K and V to match 
the number of heads.
````

### PDF page 372 · printed page 347 · b06

````text
        queries = self.W_query(x)            
        keys = self.W_key(x)                 
        values = self.W_value(x)             
 
        queries = queries.view(b, num_tokens, self.num_heads,
                               self.head_dim).transpose(1, 2)
        keys_new = keys.view(b, num_tokens, self.num_kv_groups,
                             self.head_dim).transpose(1, 2)
        values_new = values.view(b, num_tokens, self.num_kv_groups,
                                 self.head_dim).transpose(1, 2)
 
        if self.q_norm:
            queries = self.q_norm(queries)
        if self.k_norm:
            keys_new = self.k_norm(keys_new)
 
        queries = apply_rope(queries, cos, sin, offset=start_pos)
        keys_new = apply_rope(keys_new, cos, sin, offset=start_pos)
 
        if cache is not None:
            prev_k, prev_v = cache
            keys = torch.cat([prev_k, keys_new], dim=2)
            values = torch.cat([prev_v, values_new], dim=2)
        else:
            start_pos = 0                    
            keys, values = keys_new, values_new            
        next_cache = (keys, values)
 
        
        keys = keys.repeat_interleave(       
            self.group_size, dim=1           
        )                                    
        values = values.repeat_interleave(   
            self.group_size, dim=1           
        )                                    
 
        attn_scores = queries @ keys.transpose(2, 3)
        attn_scores = attn_scores.masked_fill(mask, -torch.inf)
        attn_weights = torch.softmax(
            attn_scores / self.head_dim**0.5, dim=-1
        )
 
        context = (attn_weights @ values).transpose(1, 2)
        context = context.reshape(b, num_tokens, self.d_out)
        return self.out_proj(context), next_cache
````

### PDF page 372 · printed page 347 · b07

````text
You may have noticed that the GQA mechanism in listing C.4 also includes a qk_norm 
parameter that is not part of the standard GQA design. When qk_norm=True, the model 
applies RMSNorm separately to the query and key vectors before computing attention 
scores. This variant is often called QKNorm because it normalizes the query (Q) and 
key (K) representations. In other words, QKNorm uses the same RMSNorm operation 
introduced in section C.1, but applies it inside the attention mechanism rather than as 
a general normalization layer around the transformer block. In Qwen3, this query/key 
````

### PDF page 372 · printed page 347 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=372|View original page]]

### PDF page 373 · printed page 348 · b01

````text
348
Appendix C  Qwen3 LLM source code
````

### PDF page 373 · printed page 348 · b02

````text
normalization is used (in addition to the regular RMSNorm layers) to help stabilize 
the attention scores during training.
````

### PDF page 373 · printed page 348 · b03

````text
C.5	
Transformer block
````

### PDF page 373 · printed page 348 · b04

````text
The transformer block is the central component of an LLM, combining all the individual 
elements covered in this appendix so far. As shown in figure C.6, it is repeated multiple 
times; in the 0.6B-parameter version of Qwen3, it appears 28 times.
````

### PDF page 373 · printed page 348 · b05

````text
Qwen3 0.6B
````

### PDF page 373 · printed page 348 · b06

````text
Sample output text
````

### PDF page 373 · printed page 348 · b07

````text
Output processing steps
````

### PDF page 373 · printed page 348 · b08

````text
Linear output layer
````

### PDF page 373 · printed page 348 · b09

````text
Final RMSNorm
````

### PDF page 373 · printed page 348 · b10

````text
The transformer block
is the central element
of an LLM.
````

### PDF page 373 · printed page 348 · b11

````text
+
````

### PDF page 373 · printed page 348 · b12

````text
Feedforward
````

### PDF page 373 · printed page 348 · b13

````text
RMSNorm 2
````

### PDF page 373 · printed page 348 · b14

````text
QKNorm
````

### PDF page 373 · printed page 348 · b15

````text
+
````

### PDF page 373 · printed page 348 · b16

````text
Grouped-query
````

### PDF page 373 · printed page 348 · b17

````text
RoPE
````

### PDF page 373 · printed page 348 · b18

````text
attention
````

### PDF page 373 · printed page 348 · b19

````text
RMSNorm 1
````

### PDF page 373 · printed page 348 · b20

````text
28 ×
````

### PDF page 373 · printed page 348 · b21

````text
Positional embedding layer
````

### PDF page 373 · printed page 348 · b22

````text
Token embedding layer
````

### PDF page 373 · printed page 348 · b23

````text
The transformer block
is repeated 28 times in
Qwen3 0.6B.
````

### PDF page 373 · printed page 348 · b24

````text
Tokenized text
````

### PDF page 373 · printed page 348 · b25

````text
Figure C.6  The structure 
of the transformer block 
in Qwen3. Each block 
includes RMSNorm, 
RoPE, masked grouped-
query attention, and a 
feedforward module, and 
it’s repeated 28 times in 
the 0.6B-parameter model.
````

### PDF page 373 · printed page 348 · b26

````text
Sample input text
````

### PDF page 373 · printed page 348 · b27

````text
Listing C.5 implements the transformer block shown in figure C.6.
````

### PDF page 373 · printed page 348 · visual evidence

Page inventory records 0 embedded image placements and 66 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=373|View original page]]

### PDF page 374 · printed page 349 · b01

````text
	
349
Main model code
````

### PDF page 374 · printed page 349 · b02

````text
Listing C.5  Transformer block
````

### PDF page 374 · printed page 349 · b03

````text
The shape is (batch_size, 
num_tokens, emb_size).
````

### PDF page 374 · printed page 349 · b04

````text
class TransformerBlock(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.att = GroupedQueryAttention(
            d_in=cfg["emb_dim"],
            num_heads=cfg["n_heads"],
            head_dim=cfg["head_dim"],
            num_kv_groups=cfg["n_kv_groups"],
            qk_norm=cfg["qk_norm"],
            dtype=cfg["dtype"]
        )
        self.ff = FeedForward(cfg)
        self.norm1 = RMSNorm(cfg["emb_dim"], eps=1e-6)
        self.norm2 = RMSNorm(cfg["emb_dim"], eps=1e-6)
 
    def forward(self, x, mask, cos, sin, start_pos=0, cache=None):
        shortcut = x
        x = self.norm1(x)
        x, next_cache = self.att(
            x, mask, cos, sin, start_pos=start_pos,cache=cache
        )  
        x = x + shortcut
 
        shortcut = x
        x = self.norm2(x)
        x = self.ff(x)
        x = x + shortcut
 
        return x, next_cache
````

### PDF page 374 · printed page 349 · b05

````text
As you can see in the listing, the transformer block simply connects the various ele­
ments we implemented in previous sections.
````

### PDF page 374 · printed page 349 · b06

````text
C.6	
Main model code
````

### PDF page 374 · printed page 349 · b07

````text
In this section, we’ll define the Qwen3Model class that we imported and used in chapter 2.
````

### PDF page 374 · printed page 349 · b08

````text
To implement the Qwen3Model class, the following listing follows the architecture 
shown in figure C.6, with the transformer block at the heart of the LLM.
````

### PDF page 374 · printed page 349 · b09

````text
Listing C.6  Main Qwen3Model code
````

### PDF page 374 · printed page 349 · b10

````text
class Qwen3Model(nn.Module):
    def __init__(self, cfg):
        super().__init__()
 
        # Main model parameters
        self.tok_emb = nn.Embedding(cfg["vocab_size"], cfg["emb_dim"],
                                    dtype=cfg["dtype"])
 
        self.trf_blocks = nn.ModuleList(
            [TransformerBlock(cfg) for _ in range(cfg["n_layers"])]
````

### PDF page 374 · printed page 349 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=374|View original page]]

### PDF page 375 · printed page 350 · b01

````text
350
Appendix C  Qwen3 LLM source code
````

### PDF page 375 · printed page 350 · b02

````text
Prefill: Shape (1, 1, T, T) to broadcast across 
batch and heads. Cached: Shape (1, 1, T, K+T) 
where T=new tokens, K=cached keys.
````

### PDF page 375 · printed page 350 · b03

````text
        )
        self.final_norm = RMSNorm(cfg["emb_dim"])
        self.out_head = nn.Linear(
            cfg["emb_dim"], cfg["vocab_size"],
            bias=False, dtype=cfg["dtype"]
        )
 
        # Reusable utilities
        if cfg["head_dim"] is None:
            head_dim = cfg["emb_dim"] // cfg["n_heads"]
        else:
            head_dim = cfg["head_dim"]
        cos, sin = compute_rope_params(
            head_dim=head_dim,
            theta_base=cfg["rope_base"],
            context_length=cfg["context_length"]
        )
        self.register_buffer("cos", cos, persistent=False)
        self.register_buffer("sin", sin, persistent=False)
        self.cfg = cfg
        self.current_pos = 0  # Track current position in KV cache
 
    def forward(self, in_idx, cache=None):
        tok_embeds = self.tok_emb(in_idx)
        x = tok_embeds
 
        num_tokens = x.shape[1]
        if cache is not None:
            pos_start = self.current_pos
            pos_end = pos_start + num_tokens
            self.current_pos = pos_end
            mask = torch.triu(
                torch.ones(
                    pos_end, pos_end, device=x.device, dtype=torch.bool
                ),
                diagonal=1
            )[pos_start:pos_end, :pos_end]
        else:
            pos_start = 0  # Not strictly necessary but helps torch.compile
            mask = torch.triu(
                torch.ones(num_tokens, num_tokens, device=x.device,
                           dtype=torch.bool),
                diagonal=1
            )
        
        mask = mask[None, None, :, :]                 
 
        for i, block in enumerate(self.trf_blocks):
            blk_cache = cache.get(i) if cache else None
            x, new_blk_cache = block(x, mask, self.cos, self.sin,
                                     start_pos=pos_start,
                                     cache=blk_cache)
            if cache is not None:
                cache.update(i, new_blk_cache)
 
        x = self.final_norm(x)
````

### PDF page 375 · printed page 350 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=375|View original page]]

### PDF page 376 · printed page 351 · b01

````text
	
351
Main model code
````

### PDF page 376 · printed page 351 · b02

````text
        logits = self.out_head(x.to(self.cfg["dtype"]))
        return logits
 
    def reset_kv_cache(self):
        self.current_pos = 0
````

### PDF page 376 · printed page 351 · b03

````text
We already have all the main ingredients, so the Qwen3Model class in listing C.6 only 
adds a few more components around the transformer block, namely, the embedding 
and output layers, including one more RMSNorm layer. The code may still appear 
somewhat complicated because of the KV cache option.
````

### PDF page 376 · printed page 351 · b04

````text
As discussed in chapter 2, the KV cache can speed up the text generation process, 
but it is outside the scope of this book. If you are interested, you can learn more about 
KV caching in my “Understanding and Coding the KV Cache in LLMs from Scratch” 
article at https://magazine.sebastianraschka.com/p/coding-the-kv-cache-in-llms.
````

### PDF page 376 · printed page 351 · b05

````text
Note that the Qwen3Model class, as implemented in listing C.6, supports various model 
sizes (as discussed in appendix D). In chapter 2, we use the 0.6B-parameter model 
because it is the least resource-intensive model in the Qwen3 model family. The config­
uration of this model is shown in figure C.7.
````

### PDF page 376 · printed page 351 · b06

````text
To use the 0.6B model shown in figure C.7 via the Qwen3Model class, we can define the 
following configuration and provide it as input (cfg=QWEN_CONFIG_06_B) when instanti­
ating a new Qwen3Model instance.
````

### PDF page 376 · printed page 351 · b07

````text
Listing C.7  Qwen3 0.6B configuration
````

### PDF page 376 · printed page 351 · b08

````text
QWEN_CONFIG_06_B = {
    "vocab_size": 151_936,     # Vocabulary size
    "context_length": 40_960,  # Length originally used during training
    "emb_dim": 1024,           # Embedding dimension
    "n_heads": 16,             # Number of attention heads
    "n_layers": 28,            # Number of layers
    "hidden_dim": 3072,        # Size of intermediate dim in FeedForward
    "head_dim": 128,           # Size of the heads in GQA
    "qk_norm": True,           # Whether to normalize queries & keys in GQA
    "n_kv_groups": 8,          # Key-Value groups for GQA
    "rope_base": 1_000_000.0,  # The base in RoPE's "theta"
    "dtype": torch.bfloat16,   # Lower-precision dtype to reduce memory
}
````

### PDF page 376 · printed page 351 · b09

````text
We will use the QWEN_CONFIG_06_B configuration from listing C.7 to instantiate the 
Qwen3 0.6B model in section C.9.
````

### PDF page 376 · printed page 351 · b10

````text
More precise context-length information
````

### PDF page 376 · printed page 351 · b11

````text
For Qwen3 0.6B, the default maximum supported context length is 40,960 tokens. 
But the model itself was trained with only 32,768 tokens. The 40,960-token allo­
cation reserves 32,768 tokens for model outputs (the generated text) and 8,192 
tokens for typical prompts (the user’s question or instruction). To put this in perspec­
tive, 40,000 tokens correspond to roughly half of the first Harry Potter book.
````

### PDF page 376 · printed page 351 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=376|View original page]]

### PDF page 377 · printed page 352 · b01

````text
352
Appendix C  Qwen3 LLM source code
````

### PDF page 377 · printed page 352 · b02

````text
(continued)
````

### PDF page 377 · printed page 352 · b03

````text
Since this length is sufficient for most reasoning tasks, the developers note that 
context-­extension methods (such as Yarn) are not recommended unless the average 
context regularly exceeds 32,000 tokens, because enabling them in shorter contexts 
can slightly degrade performance.
````

### PDF page 377 · printed page 352 · b04

````text
Qwen3 0.6B
````

### PDF page 377 · printed page 352 · b05

````text
Sample output text
````

### PDF page 377 · printed page 352 · b06

````text
Output processing steps
````

### PDF page 377 · printed page 352 · b07

````text
Vocabulary size
of 151,000
````

### PDF page 377 · printed page 352 · b08

````text
Linear output layer
````

### PDF page 377 · printed page 352 · b09

````text
Linear layer 3
````

### PDF page 377 · printed page 352 · b10

````text
Final RMSNorm
````

### PDF page 377 · printed page 352 · b11

````text
×
````

### PDF page 377 · printed page 352 · b12

````text
Linear layer 2
````

### PDF page 377 · printed page 352 · b13

````text
Activation function
````

### PDF page 377 · printed page 352 · b14

````text
+
````

### PDF page 377 · printed page 352 · b15

````text
Linear layer 1
````

### PDF page 377 · printed page 352 · b16

````text
Feedforward
````

### PDF page 377 · printed page 352 · b17

````text
RMSNorm 2
````

### PDF page 377 · printed page 352 · b18

````text
QKNorm
````

### PDF page 377 · printed page 352 · b19

````text
Supported context
length of up to
41,000 tokens
Input size: 1,024
Intermediate projection size
3 × 1,024 = 3,072
````

### PDF page 377 · printed page 352 · b20

````text
+
````

### PDF page 377 · printed page 352 · b21

````text
Grouped-query
````

### PDF page 377 · printed page 352 · b22

````text
RoPE
````

### PDF page 377 · printed page 352 · b23

````text
attention
````

### PDF page 377 · printed page 352 · b24

````text
16 heads
````

### PDF page 377 · printed page 352 · b25

````text
RMSNorm 1
````

### PDF page 377 · printed page 352 · b26

````text
28 ×
````

### PDF page 377 · printed page 352 · b27

````text
Positional embedding layer
````

### PDF page 377 · printed page 352 · b28

````text
Token embedding layer
````

### PDF page 377 · printed page 352 · b29

````text
Embedding dimension
of 1,024
````

### PDF page 377 · printed page 352 · b30

````text
Tokenized text
````

### PDF page 377 · printed page 352 · b31

````text
Sample input text
````

### PDF page 377 · printed page 352 · b32

````text
Figure C.7  Architecture of the Qwen3 0.6B model. The model consists of a token-embedding layer followed by 28 
transformer blocks, each containing RMSNorm, RoPE, QKNorm, masked grouped-query attention with 16 heads, 
and a feedforward module with an intermediate size of 3,072.
````

### PDF page 377 · printed page 352 · visual evidence

Page inventory records 0 embedded image placements and 103 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=377|View original page]]

### PDF page 378 · printed page 353 · b01

````text
	
353
Tokenizer
````

### PDF page 378 · printed page 353 · b02

````text
C.7	
KV cache
````

### PDF page 378 · printed page 353 · b03

````text
The KV-cache-related heavy lifting is mostly done in the Qwen3Model (listing C.6) and 
````

### PDF page 378 · printed page 353 · b04

````text
GroupedQueryAttention (listing C.4) code. The KVCache, shown in the following listing, 
stores the key-value pairs during text generation, which results in the speedup we expe­
rienced when enabling KV caching in chapter 2.
````

### PDF page 378 · printed page 353 · b05

````text
Listing C.8  KV cache
````

### PDF page 378 · printed page 353 · b06

````text
class KVCache:
    def __init__(self, n_layers):
        self.cache = [None] * n_layers
 
    def get(self, layer_idx):
        return self.cache[layer_idx]
 
    def update(self, layer_idx, value):
        self.cache[layer_idx] = value
 
    def get_all(self):
        return self.cache
 
    def reset(self):
        for i in range(len(self.cache)):
            self.cache[i] = None
````

### PDF page 378 · printed page 353 · b07

````text
This KVCache class is used inside the generate_text_basic_stream_cache function that 
we implemented in chapter 2.
````

### PDF page 378 · printed page 353 · b08

````text
C.8	
Tokenizer
````

### PDF page 378 · printed page 353 · b09

````text
The tokenizer code is somewhat complicated because it supports a variety of special 
tokens, in addition to the base model and the so-called “thinking” model variant of 
Qwen3, which is a reasoning model. The full reimplementation of the tokenizer is 
shown next.
````

### PDF page 378 · printed page 353 · b10

````text
Listing C.9  Tokenizer
````

### PDF page 378 · printed page 353 · b11

````text
import re
from tokenizers import Tokenizer
 
class Qwen3Tokenizer:
    _SPECIALS = [
        "<|endoftext|>",
        "<|im_start|>", "<|im_end|>",
        "<|object_ref_start|>", "<|object_ref_end|>",
        "<|box_start|>", "<|box_end|>",
        "<|quad_start|>", "<|quad_end|>",
        "<|vision_start|>", "<|vision_end|>",
        "<|vision_pad|>", "<|image_pad|>", "<|video_pad|>",
    ]
````

### PDF page 378 · printed page 353 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=378|View original page]]

### PDF page 379 · printed page 354 · b01

````text
354
Appendix C  Qwen3 LLM source code
````

### PDF page 379 · printed page 354 · b02

````text
Match HF behavior: chat model: 
<|im_end|>, base model: 
<|endoftext|>.
````

### PDF page 379 · printed page 354 · b03

````text
    _SPLIT_RE = re.compile(r"(<\|[^>]+?\|>)")
 
    def __init__(self,
                 tokenizer_file_path="tokenizer-base.json",
                 apply_chat_template=False,
                 add_generation_prompt=False,
                 add_thinking=False):
 
        self.apply_chat_template = apply_chat_template
        self.add_generation_prompt = add_generation_prompt
        self.add_thinking = add_thinking
 
        tok_path = Path(tokenizer_file_path)
        if not tok_path.is_file():
            raise FileNotFoundError(
                f"Tokenizer file '{tok_path}' not found. "
            )
 
        self._tok = Tokenizer.from_file(str(tok_path))
        self._special_to_id = {t: self._tok.token_to_id(t) 
                               for t in self._SPECIALS}
 
        self.pad_token = "<|endoftext|>"
        self.pad_token_id = self._special_to_id.get(self.pad_token)
 
        f = tok_path.name.lower()                      
        if "base" in f and "reasoning" not in f:       
            self.eos_token = "<|endoftext|>"           
        else:                                          
            self.eos_token = "<|im_end|>"              
        self.eos_token_id = self._special_to_id.get(self.eos_token)
 
    def encode(self, prompt, chat_wrapped=None):
        if chat_wrapped is None:
            chat_wrapped = self.apply_chat_template
 
        stripped = prompt.strip()
        if stripped in self._special_to_id and "\n" not in stripped:
            return [self._special_to_id[stripped]]
 
        if chat_wrapped:
            prompt = self._wrap_chat(prompt)
 
        ids = []
        for part in filter(None, self._SPLIT_RE.split(prompt)):
            if part in self._special_to_id:
                ids.append(self._special_to_id[part])
            else:
                ids.extend(self._tok.encode(part).ids)
        return ids
 
    def decode(self, token_ids):
        return self._tok.decode(token_ids, skip_special_tokens=False)
 
    def _wrap_chat(self, user_msg):
````

### PDF page 379 · printed page 354 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=379|View original page]]

### PDF page 380 · printed page 355 · b01

````text
	
355
Using the model
````

### PDF page 380 · printed page 355 · b02

````text
Insert no <think> tag, 
just a new line.
````

### PDF page 380 · printed page 355 · b03

````text
        s = f"<|im_start|>user\n{user_msg}<|im_end|>\n"
        if self.add_generation_prompt:
            s += "<|im_start|>assistant"
            if self.add_thinking:
                s += "\n"          
            else:
                s += "\n<think>\n\n</think>\n\n"
        return s
````

### PDF page 380 · printed page 355 · b04

````text
My Qwen3Tokenizer reimplementation in listing C.9 may appear somewhat compli­
cated because it aims to replicate the behavior of the official tokenizer released by the 
Qwen3 team in the Hugging Face Transformers library.
````

### PDF page 380 · printed page 355 · b05

````text
At first glance, it appears to have a few quirks. For example, when add_thinking=True, 
no "\n<think>\n\n</think>\n\n" tokens are inserted (where \n is a newline charac­
ter), but when add_thinking=False, these tokens are added. This is intentional because 
the non-base Qwen3 0.6B model is a hybrid that supports both reasoning (“thinking”) 
and standard modes.
````

### PDF page 380 · printed page 355 · b06

````text
C.9	
Using the model
````

### PDF page 380 · printed page 355 · b07

````text
Let’s now instantiate and use the model to confirm that the code works by reusing the 
text generation approach from chapter 2.
````

### PDF page 380 · printed page 355 · b08

````text
First, we’ll instantiate the model using the pretrained model weights:
````

### PDF page 380 · printed page 355 · b09

````text
Optional: Uncomment to use 
automatic device picker.
````

### PDF page 380 · printed page 355 · b10

````text
from pathlib import Path
import torch
 
from reasoning_from_scratch.ch02 import get_device
from reasoning_from_scratch.qwen3 import download_qwen3_small
 
# device = get_device()         
device = torch.device("cpu")
 
download_qwen3_small(kind="base", tokenizer_only=False, out_dir="qwen3")
 
tokenizer_file_path = Path("qwen3") / "tokenizer-base.json"
model_file = Path("qwen3") / "qwen3-0.6B-base.pth"
 
tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_file_path)
model = Qwen3Model(QWEN_CONFIG_06_B)
model.load_state_dict(torch.load(model_file))
 
model.to(device)
````

### PDF page 380 · printed page 355 · b11

````text
The following output prints the instantiated model architecture. In particular, it shows 
that the model object was created with the same settings specified in listing C.7, such 
as the number of layers, attention heads, key-value heads, embedding size, and feed-­
forward dimensions:
````

### PDF page 380 · printed page 355 · b12

````text
✓ qwen3/qwen3-0.6B-base.pth already up-to-date
✓ qwen3/tokenizer-base.json already up-to-date
````

### PDF page 380 · printed page 355 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=380|View original page]]

### PDF page 381 · printed page 356 · b01

````text
356
Appendix C  Qwen3 LLM source code
````

### PDF page 381 · printed page 356 · b02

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

### PDF page 381 · printed page 356 · b03

````text
Next, we’ll reuse the text generation functions from chapter 2 to generate text:
````

### PDF page 381 · printed page 356 · b04

````text
import time
 
from reasoning_from_scratch.ch02 import (
   generate_text_basic_stream_cache,
   generate_stats
)
 
prompt = "Explain large language models in a single sentence."
input_token_ids_tensor = torch.tensor(
    tokenizer.encode(prompt),
    device=device
    ).unsqueeze(0)
max_new_tokens = 200
 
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
````

### PDF page 382 · printed page 357 · b01

````text
	
357
Using the model
````

### PDF page 382 · printed page 357 · b02

````text
        flush=True
    )
 
    next_token_id = token.squeeze(0)
    generated_ids.append(next_token_id)  # Collect generated tokens
 
end_time = time.time()
 
output_token_ids_tensor = torch.cat(generated_ids, dim=0)
generate_stats(output_token_ids_tensor, tokenizer, start_time, end_time)
````

### PDF page 382 · printed page 357 · b03

````text
Since the preceding code uses the same prompt as in chapter 2, the generated text 
matches the text from chapter 2 exactly:
````

### PDF page 382 · printed page 357 · b04

````text
Time: 1.46 sec
28 tokens/sec
 
 Large language models are artificial intelligence systems that can
understand, generate, and process human language, enabling them to
perform a wide range of tasks, from answering questions to writing
articles, and even creating creative content.
````

### PDF page 382 · printed page 357 · b05

````text
While we use the 0.6B-parameter variant of Qwen3 in the chapter discussions to keep 
this book’s resource requirements lower, you can find more information on using the 
larger models in appendix D.
````
