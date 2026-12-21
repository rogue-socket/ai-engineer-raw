# Building a chat interface

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|Original PDF pages 422–433]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appg|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Building a chat interface

### PDF page 422 · printed page 397 · b01

````text
appendix G
Building a chat interface
````

### PDF page 422 · printed page 397 · b02

````text
The supplementary code repository for this book includes a small browser-based 
chat interface, built with the open source Chainlit Python package (https://github
.com/Chainlit/chainlit). This ChatGPT-like interface allows us to interact with the 
various LLMs and reasoning models in this book, as shown in the screenshot in fig­
ure G.1. This interface can be useful when we want a more convenient way to inter­
act with the models than typing prompts into a notebook cell or terminal.
````

### PDF page 422 · printed page 397 · b03

````text
Building upon the Chainlit library, the implementation of this interface is rela­
tively straightforward. Instead of printing tokens to the terminal, we wrap the same 
model-loading and generation functions from the earlier chapters inside a small web 
application, which stays local on the computer and runs in a browser. In practice, 
this means that we can reuse the from-scratch Qwen3Model implementation and the 
chapter 2 streaming helper while letting Chainlit handle the browser UI and mes­
sage events.
````

### PDF page 422 · printed page 397 · b04

````text
The book’s supplementary materials contain two variants of the interface in 
````

### PDF page 422 · printed page 397 · b05

````text
chG/01_main-chapter-code (https://github.com/rasbt/reasoning-from-scratch/tree/
main/chG/01_main-chapter-code):
````

### PDF page 422 · printed page 397 · b06

````text
¡ qwen3_chat_interface.py is a single-turn interface.
````

### PDF page 422 · printed page 397 · b07

````text
¡ qwen3_chat_interface_multiturn.py stores conversation history and supports 
````

### PDF page 422 · printed page 397 · b08

````text
multi-turn interactions.
````

### PDF page 422 · printed page 397 · b09

````text
397
````

### PDF page 422 · printed page 397 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=422|View original page]]

### PDF page 423 · printed page 398 · b01

````text
398
Appendix G  Building a chat interface
````

### PDF page 423 · printed page 398 · b02

````text
A ChatGPT-like interface that runs
locally in the web browser
````

### PDF page 423 · printed page 398 · b03

````text
Figure G.1  Chainlit interface for the Qwen3 model, which mimics the ChatGPT interface
````

### PDF page 423 · printed page 398 · b04

````text
In this appendix, we’ll walk through both versions. We’ll also discuss how to install 
Chainlit and how to download the scripts via the download_from_github helper from 
chapter 7.
````

### PDF page 423 · printed page 398 · b05

````text
G.1	
Installing Chainlit
````

### PDF page 423 · printed page 398 · b06

````text
Before running the chat interface, we first need to install Chainlit. This is the simplest 
option:
````

### PDF page 423 · printed page 398 · b07

````text
pip install chainlit
````

### PDF page 423 · printed page 398 · b08

````text
If you are using uv, this is the equivalent command:
````

### PDF page 423 · printed page 398 · b09

````text
uv add chainlit
````

### PDF page 423 · printed page 398 · b10

````text
If you are working directly inside the reasoning-from-scratch repository, Chainlit is 
also listed as an optional dependency in the project’s pyproject.toml. In that case, this 
is a convenient alternative:
````

### PDF page 423 · printed page 398 · b11

````text
uv sync --extra extra
````

### PDF page 423 · printed page 398 · visual evidence

Page inventory records 7 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=423|View original page]]

### PDF page 424 · printed page 399 · b01

````text
	
399
The regular single-turn script
````

### PDF page 424 · printed page 399 · b02

````text
or
````

### PDF page 424 · printed page 399 · b03

````text
pip install -e ".[extra]"
````

### PDF page 424 · printed page 399 · b04

````text
G.2	
Running the code as a script
````

### PDF page 424 · printed page 399 · b05

````text
Chainlit runs ordinary Python scripts. This is important, because Chainlit imports the 
script as a module and looks for special functions decorated with @chainlit.on_chat_
````

### PDF page 424 · printed page 399 · b06

````text
start and @chainlit.on_message, as you’ll see later.
````

### PDF page 424 · printed page 399 · b07

````text
This means that if you want to reuse the code shown in this appendix, you should 
place it into a .py file such as
````

### PDF page 424 · printed page 399 · b08

````text
qwen3_chat_interface.py
````

### PDF page 424 · printed page 399 · b09

````text
or
````

### PDF page 424 · printed page 399 · b10

````text
app.py
````

### PDF page 424 · printed page 399 · b11

````text
Then launch it from the terminal as follows:
````

### PDF page 424 · printed page 399 · b12

````text
chainlit run app.py
````

### PDF page 424 · printed page 399 · b13

````text
Or, if you are using uv, the command is
````

### PDF page 424 · printed page 399 · b14

````text
uv run chainlit run app.py
````

### PDF page 424 · printed page 399 · b15

````text
In other words, while you can inspect the code in a notebook, the actual Chainlit appli­
cation is expected to live in a standalone Python script.
````

### PDF page 424 · printed page 399 · b16

````text
G.3	
Downloading the scripts
````

### PDF page 424 · printed page 399 · b17

````text
If you cloned the repository, the files are already present in chG/01_main-chapter
````

### PDF page 424 · printed page 399 · b18

````text
-code, and you can skip this section. Otherwise, as discussed in chapter 7, you can use 
````

### PDF page 424 · printed page 399 · b19

````text
download_from_github(...) to fetch the two scripts.
````

### PDF page 424 · printed page 399 · b20

````text
Listing G.1  Downloading Chainlit scripts
````

### PDF page 424 · printed page 399 · b21

````text
from reasoning_from_scratch.ch07 import download_from_github
 
download_from_github(
    "chG/01_main-chapter-code/qwen3_chat_interface.py"
)
download_from_github(
    "chG/01_main-chapter-code/qwen3_chat_interface_multiturn.py"
)
````

### PDF page 424 · printed page 399 · b22

````text
G.4	
The regular single-turn script
````

### PDF page 424 · printed page 399 · b23

````text
The regular single-turn version of the interface, in qwen3_chat_interface.py, is inten­
tionally compact. It reuses the LLM and inference code from chapter 2 almost directly 
````

### PDF page 424 · printed page 399 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=424|View original page]]

### PDF page 425 · printed page 400 · b01

````text
400
Appendix G  Building a chat interface
````

### PDF page 425 · printed page 400 · b02

````text
and wraps it in the minimum amount of Chainlit-specific logic. Here, “single-turn” 
means that we can submit multiple queries, but each query is independent of the oth­
ers and doesn’t know about the previous query.
````

### PDF page 425 · printed page 400 · b03

````text
The code, which is relatively short, is shown here in its entirety.
````

### PDF page 425 · printed page 400 · b04

````text
Listing G.2  Chainlit script for single-turn queries
````

### PDF page 425 · printed page 400 · b05

````text
Configuration sections
````

### PDF page 425 · printed page 400 · b06

````text
import os
from pathlib import Path
 
import torch
import chainlit
 
from reasoning_from_scratch.ch02 import (
    get_device,
)
from reasoning_from_scratch.ch02 import generate_text_basic_stream_cache
from reasoning_from_scratch.ch03 import (
    load_model_and_tokenizer,
    load_tokenizer_only
)
from reasoning_from_scratch.qwen3 import Qwen3Model, QWEN_CONFIG_06_B
 
 
````

### PDF page 425 · printed page 400 · b07

````text
Change to “base” for the base model.
````

### PDF page 425 · printed page 400 · b08

````text
Optionally load the trained 
checkpoint from chapter 7 or 8.
````

### PDF page 425 · printed page 400 · b09

````text
WHICH_MODEL = "reasoning"  
MAX_NEW_TOKENS = 38912
LOCAL_DIR = "qwen3"
CHECKPOINT_PATH = os.getenv("CHECKPOINT_PATH")
COMPILE = False
 
 
DEVICE = get_device()
 
 
def load_app_model_and_tokenizer():
    if CHECKPOINT_PATH is None:
        return load_model_and_tokenizer(
            which_model=WHICH_MODEL,
            device=DEVICE,
            use_compile=COMPILE,
            local_dir=LOCAL_DIR,
        )
 
    checkpoint_path = Path(CHECKPOINT_PATH)  
    if not checkpoint_path.exists():
        raise FileNotFoundError(
            f"Checkpoint file not found: {checkpoint_path}"
        )
 
    tokenizer = load_tokenizer_only(
        which_model=WHICH_MODEL, local_dir=LOCAL_DIR
````

### PDF page 425 · printed page 400 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=425|View original page]]

### PDF page 426 · printed page 401 · b01

````text
	
401
The regular single-turn script
````

### PDF page 426 · printed page 401 · b02

````text
Initialize per-session state and seed 
````

### PDF page 426 · printed page 401 · b03

````text
it with a default system prompt.
````

### PDF page 426 · printed page 401 · b04

````text
    )
    model = Qwen3Model(QWEN_CONFIG_06_B)
    model.load_state_dict(
        torch.load(checkpoint_path, map_location="cpu")
    )
    model.to(DEVICE)
 
    if COMPILE:
        torch._dynamo.config.allow_unspec_int_on_nn_module = True
        model = torch.compile(model)
 
    return model, tokenizer
 
 
MODEL, TOKENIZER = load_app_model_and_tokenizer()
 
EOS_TOKEN_IDS = (
    TOKENIZER.encode("<|im_end|>")[0],
    TOKENIZER.encode("<|endoftext|>")[0]
)
 
````

### PDF page 426 · printed page 401 · b05

````text
@chainlit.on_chat_start
async def on_start():
    chainlit.user_session.set("history", [])
    chainlit.user_session.get("history").append(
        {"role": "system", "content": "You are a helpful assistant."}
    )
 
````

### PDF page 426 · printed page 401 · b06

````text
Handle one user message and stream 
the model response into the Chainlit UI.
````

### PDF page 426 · printed page 401 · b07

````text
Encode input.
````

### PDF page 426 · printed page 401 · b08

````text
Start an outgoing message 
we can stream into.
````

### PDF page 426 · printed page 401 · b09

````text
Stream generation.
````

### PDF page 426 · printed page 401 · b10

````text
Finalize the streamed message.
````

### PDF page 426 · printed page 401 · b11

````text
@chainlit.on_message
async def main(message: chainlit.Message):
    
    input_ids = TOKENIZER.encode(message.content)
    input_ids_tensor = torch.tensor(input_ids, device=DEVICE).unsqueeze(0)
 
    
    out_msg = chainlit.Message(content="")
    await out_msg.send()
 
    
    for tok in generate_text_basic_stream_cache(
        model=MODEL,
        token_ids=input_ids_tensor,
        max_new_tokens=MAX_NEW_TOKENS,
    ):
        token_id = tok.squeeze(0).item()
        if token_id in EOS_TOKEN_IDS:
            break
        piece = TOKENIZER.decode([token_id])
        await out_msg.stream_token(piece)
 
    
    await out_msg.update()
````

### PDF page 426 · printed page 401 · visual evidence

Page inventory records 0 embedded image placements and 10 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=426|View original page]]

### PDF page 427 · printed page 402 · b01

````text
402
Appendix G  Building a chat interface
````

### PDF page 427 · printed page 402 · b02

````text
The CHECKPOINT_PATH environment variable in listing G.2 is optional. If it is set, the 
script loads that custom .pth checkpoint instead of the default official weights. The 
````

### PDF page 427 · printed page 402 · b03

````text
load_app_model_and_tokenizer() helper handles these two cases. If no custom check­
point is provided, it delegates to load_model_and_tokenizer(...) from chapter 3. If a 
custom checkpoint path is provided, it loads only the tokenizer via load_tokenizer_
````

### PDF page 427 · printed page 402 · b04

````text
only(...), constructs a fresh Qwen3Model(QWEN_CONFIG_06_B), and then loads the 
weights from the custom state dictionary.
````

### PDF page 427 · printed page 402 · b05

````text
This is useful because it means the single-turn Chainlit interface can also be used to 
inspect chapter 6, 7, and 8 checkpoints interactively, provided that the tokenizer setting 
remains aligned with the checkpoint. The next section explains exactly how the custom 
checkpoint can be provided as input from the command line.
````

### PDF page 427 · printed page 402 · b06

````text
The @chainlit.on_chat_start function initializes a history object and inserts a 
default system message, which is a common convention:
````

### PDF page 427 · printed page 402 · b07

````text
{"role": "system", "content": "You are a helpful assistant."}
````

### PDF page 427 · printed page 402 · b08

````text
But the single-turn script does not actually use that stored history when generating 
the response. Inside main(...), the prompt is built only from the current message
````

### PDF page 427 · printed page 402 · b09

````text
.content:
````

### PDF page 427 · printed page 402 · b10

````text
input_ids = TOKENIZER.encode(message.content)
````

### PDF page 427 · printed page 402 · b11

````text
So even though the browser UI looks like a chat application, the single-turn version 
behaves more like a prompt box that shows earlier messages visually, without the model 
actually remembering earlier conversations. In other words, the model itself sees only 
the current user message and treats each turn independently.
````

### PDF page 427 · printed page 402 · b12

````text
The rest of the generation logic is very similar to what you saw in chapter 2.
````

### PDF page 427 · printed page 402 · b13

````text
G.5	
Running the single-turn script
````

### PDF page 427 · printed page 402 · b14

````text
If you are inside the supplementary code repository, the most convenient command to 
launch the user interface is usually the following:
````

### PDF page 427 · printed page 402 · b15

````text
uv run chainlit run chG/01_main-chapter-code/qwen3_chat_interface.py
````

### PDF page 427 · printed page 402 · b16

````text
If you saved the code under another filename, such as app.py, you can simply replace 
the path accordingly:
````

### PDF page 427 · printed page 402 · b17

````text
uv run chainlit run app.py
````

### PDF page 427 · printed page 402 · b18

````text
After launching the server, Chainlit usually opens a browser tab automatically. If it 
doesn’t, you can copy the local address shown in the terminal to the browser manually. 
Typically this is http: //localhost: 8000.
````

### PDF page 427 · printed page 402 · b19

````text
Figure G.2 shows some example output in the Chainlit interface.
````

### PDF page 428 · printed page 403 · b01

````text
	
403
Running the single-turn script
````

### PDF page 428 · printed page 403 · b02

````text
Truncated response to a simple prompt like “What is
1+1?” to demo the user interface
````

### PDF page 428 · printed page 403 · b03

````text
Figure G.2  Example response in the Chainlit interface
````

### PDF page 428 · printed page 403 · b04

````text
By default, the script initializes the Qwen3 reasoning variant I briefly introduced in 
chapter 3, which produced the response shown in figure G.2. To run the same script 
with a custom checkpoint, you can pass the path via the CHECKPOINT_PATH environment 
variable. Here’s an example:
````

### PDF page 428 · printed page 403 · b05

````text
CHECKPOINT_PATH=path/to/qwen3-0.6B-distill-step06682-epoch1.pth \
uv run chainlit run chG/01_main-chapter-code/qwen3_chat_interface.py
````

### PDF page 428 · printed page 403 · b06

````text
When doing so, WHICH_MODEL must remain aligned with the tokenizer expected by the 
checkpoint. The chapter 8 distillation checkpoints use the reasoning tokenizer, so in 
that case you should keep WHICH_MODEL = "reasoning". For the chapter 6 checkpoints, 
for example, you would change it to WHICH_MODEL = "base".
````

### PDF page 428 · printed page 403 · b07

````text
Editing the configuration directly in the script may seem a bit cumbersome. The 
reason for doing this, rather than using command-line arguments, is that Chainlit itself 
launches and manages the application entry point via chainlit run .... As a result, the 
script does not behave like a normal standalone Python program where we can freely 
define and parse custom command-line arguments with the Python argparse library, 
````

### PDF page 428 · printed page 403 · visual evidence

Page inventory records 7 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=428|View original page]]

### PDF page 429 · printed page 404 · b01

````text
404
Appendix G  Building a chat interface
````

### PDF page 429 · printed page 404 · b02

````text
for example. For simple options such as model choice, generation length, or check­
point paths, it is more convenient to keep the settings in the script or pass them via 
environment variables.
````

### PDF page 429 · printed page 404 · b03

````text
Downloading model checkpoints
````

### PDF page 429 · printed page 404 · b04

````text
If you want to explore some of the model checkpoints from chapters 6, 7, or 8 
but don’t have the compute capacity to train them yourself, you can find informa­
tion on how to download them in the supplementary materials at https://github
.com/rasbt/reasoning-from-scratch/tree/main/ch07/04_download_trainining_
checkpoints and https://github.com/rasbt/reasoning-from-scratch/tree/main/
ch08/05_download_training_checkpoints.
````

### PDF page 429 · printed page 404 · b05

````text
G.6	
The multi-turn interface
````

### PDF page 429 · printed page 404 · b06

````text
The second script, qwen3_chat_interface_multiturn.py, extends the basic Chainlit 
interface so that the model can condition on earlier turns in the same conversation. 
The following subsections explain what multi-turn means in practice, how the script 
implements it, and when it is appropriate to use.
````

### PDF page 429 · printed page 404 · b07

````text
G.6.1	
What multi-turn means
````

### PDF page 429 · printed page 404 · b08

````text
In a single-turn setup, the model only sees the current input. For illustration purposes, 
suppose the interaction looks like this:
````

### PDF page 429 · printed page 404 · b09

````text
User: What is 1 + 1?
Assistant: 2
User: What did I just ask?
````

### PDF page 429 · printed page 404 · b10

````text
In the regular single-turn script, when the model receives the second message, "What 
````

### PDF page 429 · printed page 404 · b11

````text
did I just ask?", it might respond with "I don't know what you are asking". The earlier 
question and answer are visible in the browser, but they are not included in the model 
input, so the model does not truly have conversational memory.
````

### PDF page 429 · printed page 404 · b12

````text
In a multi-turn setup (qwen3_chat_interface_multiturn.py), we explicitly include, 
or more specifically prepend, the earlier messages in the prompt, similar to what 
ChatGPT and other chat assistants do. In this case, the model might answer the ques­
tion "What did I just ask?" with "You asked me what 1+1 is".
````

### PDF page 429 · printed page 404 · b13

````text
G.6.2	
The multi-turn variant
````

### PDF page 429 · printed page 404 · b14

````text
The multi-turn script begins in the same way as the regular version, but it adds two 
helper functions and uses the stored session history during generation.
````

### PDF page 429 · printed page 404 · b15

````text
The first helper, in the following listing, turns the stored message history into the 
Qwen chat format we require.
````

### PDF page 429 · printed page 404 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=429|View original page]]

### PDF page 430 · printed page 405 · b01

````text
	
405
The multi-turn interface
````

### PDF page 430 · printed page 405 · b02

````text
Listing G.3  Building a prompt from conversation history
````

### PDF page 430 · printed page 405 · b03

````text
def build_prompt_from_history(history, add_assistant_header=True):
    parts = []
    for m in history:
        role = m["role"]
        content = m["content"]
        parts.append(f"<|im_start|>{role}\n{content}<|im_end|>\n")
 
    if add_assistant_header:
        parts.append("<|im_start|>assistant\n")
    return "".join(parts)
````

### PDF page 430 · printed page 405 · b04

````text
The build_prompt_from_history function in the preceding listing serializes the mes­
sage list into the chat-template style that the Qwen reasoning model expects. Concep­
tually, the resulting prompt looks like this:
````

### PDF page 430 · printed page 405 · b05

````text
<|im_start|>system
You are a helpful assistant.<|im_end|>
<|im_start|>user
What is 1 + 1?<|im_end|>
<|im_start|>assistant
2<|im_end|>
<|im_start|>user
What did I just ask?<|im_end|>
<|im_start|>assistant
````

### PDF page 430 · printed page 405 · b06

````text
The model then continues generating from that final assistant header.
````

### PDF page 430 · printed page 405 · b07

````text
The second helper, shown next, trims the messages if they exceed the context length, 
since multi-turn conversations can grow very long.
````

### PDF page 430 · printed page 405 · b08

````text
Listing G.4  Trimming the prompt to fit the context window
````

### PDF page 430 · printed page 405 · b09

````text
If the prompt 
is too long, left-
truncate to 
keep_len.
````

### PDF page 430 · printed page 405 · b10

````text
def trim_input_tensor(input_ids_tensor, context_len, max_new_tokens):
    assert max_new_tokens < context_len
    keep_len = max(1, context_len - max_new_tokens)
 
    if input_ids_tensor.shape[1] > keep_len: 
        input_ids_tensor = input_ids_tensor[:, -keep_len:]
 
    return input_ids_tensor
````

### PDF page 430 · printed page 405 · b11

````text
This trim_input_tensor helper function ensures that enough room remains in the 
context window for the new tokens. If the conversation becomes too long, the oldest 
tokens are discarded first via left truncation. (Other, more sophisticated options also 
exist, such as summarizing the previous context, but that isn’t implemented here for 
the sake of simplicity.)
````

### PDF page 430 · printed page 405 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=430|View original page]]

### PDF page 431 · printed page 406 · b01

````text
406
Appendix G  Building a chat interface
````

### PDF page 431 · printed page 406 · b02

````text
G.6.3	
How the multi-turn script uses history
````

### PDF page 431 · printed page 406 · b03

````text
The multi-turn behavior appears inside the message handler. At the beginning of 
each turn, the script retrieves the current session history and appends the new user 
message:
````

### PDF page 431 · printed page 406 · b04

````text
history = chainlit.user_session.get("history")
history.append({"role": "user", "content": message.content})
````

### PDF page 431 · printed page 406 · b05

````text
It then builds the full prompt from that history, tokenizes it, optionally trims it, and 
streams the answer in the same way as before. At the end of generation, it stores the 
model reply back into the same history list:
````

### PDF page 431 · printed page 406 · b06

````text
history.append({"role": "assistant", "content": out_msg.content})
chainlit.user_session.set("history", history)
````

### PDF page 431 · printed page 406 · b07

````text
This is the multi-turn script’s core difference from the single-turn script. The multi-
turn version does not merely display a chat transcript in the browser; it feeds the earlier 
turns back into the model so future responses can condition on them.
````

### PDF page 431 · printed page 406 · b08

````text
The launch command is analogous to the single-turn case:
````

### PDF page 431 · printed page 406 · b09

````text
uv run chainlit run chG/01_main-chapter-code/qwen3_chat_interface_multiturn.py
````

### PDF page 431 · printed page 406 · b10

````text
Operationally, the script behaves just like the regular Chainlit interface, as shown in 
figure G.3. The only difference is in how the prompt is constructed internally.
````

### PDF page 431 · printed page 406 · b11

````text
The second response in figure G.3 indicates that the model remembers the first 
question through the provided context.
````

### PDF page 431 · printed page 406 · b12

````text
G.6.4	
Recommendations
````

### PDF page 431 · printed page 406 · b13

````text
The multi-turn Chainlit script is intended for the official Qwen3 reasoning variant. 
It is not a good fit for the chapter 8 distillation checkpoints, for example, because 
the distillation checkpoints were trained on prompt-response style supervision 
rather than on persistent multi-turn chat histories. They were not trained to con­
tinue a conversation over several turns in the same way as the official reasoning 
checkpoint.
````

### PDF page 431 · printed page 406 · b14

````text
As a consequence, the multi-turn script should not be expected to work reliably with 
the distillation checkpoints. I recommend you use them as follows:
````

### PDF page 431 · printed page 406 · b15

````text
¡ Use the single-turn Chainlit script for quick interactive tests, including custom 
````

### PDF page 431 · printed page 406 · b16

````text
checkpoints for chapters 6, 7, and 8.
````

### PDF page 431 · printed page 406 · b17

````text
¡ Use the multi-turn Chainlit script with the official reasoning checkpoint when 
````

### PDF page 431 · printed page 406 · b18

````text
you want conversation memory.
````

### PDF page 432 · printed page 407 · b01

````text
	
407
The multi-turn interface
````

### PDF page 432 · printed page 407 · b02

````text
The second LLM response shows that the
LLM is remembering the first question.
````

### PDF page 432 · printed page 407 · b03

````text
Figure G.3  Example response in the Chainlit interface with multiple prompts and responses
````

### PDF page 432 · printed page 407 · visual evidence

Page inventory records 9 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=432|View original page]]

### PDF page 433 · printed page unmarked · visual evidence

Page inventory records 0 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=433|View original page]]
