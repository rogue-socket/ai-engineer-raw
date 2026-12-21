# Exercise solutions

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|Original PDF pages 339–360]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Exercise solutions

### PDF page 339 · printed page 314 · b01

````text
appendix B
Exercise solutions
````

### PDF page 339 · printed page 314 · b02

````text
The complete code examples for the exercise solutions can be found in the supple­
mentary GitHub repository at https://github.com/rasbt/reasoning-from-scratch.
````

### PDF page 339 · printed page 314 · b03

````text
B.1	
Chapter 2
````

### PDF page 339 · printed page 314 · b04

````text
Exercise 2.1: Encoding unknown words
````

### PDF page 339 · printed page 314 · b05

````text
We can use a prompt similar to “Hello, Ardwarklethyrx. Haus und Garten.”, which 
contains a made-up word ("Ardwarklethyrx") and three words in a non-English lan­
guage (German):
````

### PDF page 339 · printed page 314 · b06

````text
prompt = "Hello, Ardwarklethyrx. Haus und Garten."
input_token_ids_list = tokenizer.encode(prompt)
for i in input_token_ids_list:
    print(f"{[i]} --> {tokenizer.decode([i])}")
````

### PDF page 339 · printed page 314 · b07

````text
The output is:
````

### PDF page 339 · printed page 314 · b08

````text
[9707] --> Hello
[11] --> ,
[1644] -->  Ar
[29406] --> dw
[838] --> ark
[273] --> le
[339] --> th
[10920] --> yr
````

### PDF page 339 · printed page 314 · b09

````text
314
````

### PDF page 339 · printed page 314 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=339|View original page]]

### PDF page 340 · printed page 315 · b01

````text
	
315
Chapter 3
````

### PDF page 340 · printed page 315 · b02

````text
[87] --> x
[13] --> .
[47375] -->  Haus
[2030] -->  und
[93912] -->  Garten
[13] --> .
````

### PDF page 340 · printed page 315 · b03

````text
As you can see, unknown words are broken into smaller subwords or even single 
tokens; this allows the tokenizer and LLM to handle any input.
````

### PDF page 340 · printed page 315 · b04

````text
German words are not broken down into characters or even subwords here, suggest­
ing that the tokenizer has seen German texts during training. This also suggests that the 
LLM was likely trained on German texts too and should be able to handle at least some 
non-English languages well.
````

### PDF page 340 · printed page 315 · b05

````text
Exercise 2.2: Rerun code on non-CPU devices
````

### PDF page 340 · printed page 315 · b06

````text
We can simply delete the line device = torch.device("cpu") in listing 2.1 and then 
rerun the rest of the code in chapter 2 as is. Reference numbers for the hardware I 
used to run the code are provided in table 2.1 at the end of chapter 2.
````

### PDF page 340 · printed page 315 · b07

````text
B.2	
Chapter 3
````

### PDF page 340 · printed page 315 · b08

````text
Exercise 3.1: Adding more test cases
````

### PDF page 340 · printed page 315 · b09

````text
There are endlessly many test cases we can add. This is a selection of some interesting 
ones:
````

### PDF page 340 · printed page 315 · b10

````text
Different bracket types
````

### PDF page 340 · printed page 315 · b11

````text
Scientific notation
````

### PDF page 340 · printed page 315 · b12

````text
Algebraic simplification 
with caret exponent
````

### PDF page 340 · printed page 315 · b13

````text
from reasoning_from_scratch.ch03 import (
    run_demos_table
)
 
more_tests = [
    ("check_17", "[1, 2]", "(1, 2)", True),  
    ("check_18", "1e-3", "0.001", True),  
    ("check_19", "(-3)^2", "9", True),  
    ("check_20", "−1", "-1", True),  
 
]
run_demos_table(more_tests)
````

### PDF page 340 · printed page 315 · b14

````text
Unicode minus (U+2212) vs. 
ASCII hyphen-minus
````

### PDF page 340 · printed page 315 · b15

````text
The output follows:
````

### PDF page 340 · printed page 315 · b16

````text
Test     | Expect | Got   | Status
check_17 | True   | True  | PASS
check_18 | True   | True  | PASS
check_19 | True   | True  | PASS
check_20 | True   | False | FAIL
````

### PDF page 340 · printed page 315 · b17

````text
As you can see, the tests pass in all cases except for check_20, which swaps the regular 
minus sign with a Unicode version of a minus sign that looks indistinguishable to the 
````

### PDF page 340 · printed page 315 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=340|View original page]]

### PDF page 341 · printed page 316 · b01

````text
316
Appendix B  Exercise solutions
````

### PDF page 341 · printed page 316 · b02

````text
human eye (depending on the font or editor you are using). We could fix this test case 
by adding one of the following lines anywhere in the normalize_text function:
````

### PDF page 341 · printed page 316 · b03

````text
text = text.replace("−", "-")
````

### PDF page 341 · printed page 316 · b04

````text
or
````

### PDF page 341 · printed page 316 · b05

````text
text = text.replace("\u2212", "-")
````

### PDF page 341 · printed page 316 · b06

````text
Here is another interesting test:
````

### PDF page 341 · printed page 316 · b07

````text
extra_tests_1 = [
    ("check_21", "Text around answer 3.", "3", True)
]
````

### PDF page 341 · printed page 316 · b08

````text
You can run it with the following code:
````

### PDF page 341 · printed page 316 · b09

````text
run_demos_table(extra_tests_1)
````

### PDF page 341 · printed page 316 · b10

````text
But it fails the test:
````

### PDF page 341 · printed page 316 · b11

````text
Test     | Expect | Got   | Status
check_21 | True   | False | FAIL  
 
Passed 0/1
````

### PDF page 341 · printed page 316 · b12

````text
While it may seem that the code cannot handle cases that contain text, this is actually a 
poorly designed test. In practice, the run_demos_table function is intended specifically 
to test the grade_answer function; nothing more, nothing less.
````

### PDF page 341 · printed page 316 · b13

````text
The grade_answer function would never receive the entire answer in this text form 
because the answer would have been extracted from the text before being passed to it. 
If we want to test text answers, we need to call the test as follows:
````

### PDF page 341 · printed page 316 · b14

````text
from reasoning_from_scratch.ch03 import (
    extract_final_candidate
)
extra_tests_2 = [
    ("check_21",
     extract_final_candidate("Text around answer 3."),
     "3", True)
]
run_demos_table(extra_tests_2)
````

### PDF page 341 · printed page 316 · b15

````text
As you can see from the output, it now passes the test:
````

### PDF page 341 · printed page 316 · b16

````text
Test     | Expect | Got  | Status
check_21 | True   | True | PASS  
 
Passed 1/1
````

### PDF page 342 · printed page 317 · b01

````text
	
317
Chapter 3
````

### PDF page 342 · printed page 317 · b02

````text
Exercise 3.2: Calculating the average response length
````

### PDF page 342 · printed page 317 · b03

````text
There are two options for calculating the average response length. The first is to mod­
ify the evaluate_math500_stream function (listing 3.13) by adding the following lines:
````

### PDF page 342 · printed page 317 · b04

````text
# ...
# below `num_correct = 0`
total_len = 0
 
# ...
# inside for i, row in enumerate(math_data, start=1):
# anywhere below `gen_text = ...`
total_len += len(tokenizer.encode(gen_text))
 
# ...
# anywhere at the bottom before the return statement
avg_len = total_len / num_examples
print(f"Average length: {avg_len:.2f} tokens")
````

### PDF page 342 · printed page 317 · b05

````text
Alternatively, the second option is to calculate the response lengths from the .jsonl 
files created when we ran the evaluate_math500_stream function in the main chapter. 
This way, we avoid having to rerun the evaluation.
````

### PDF page 342 · printed page 317 · b06

````text
First, we load the .jsonl file as follows:
````

### PDF page 342 · printed page 317 · b07

````text
You may need to 
adjust this path.
````

### PDF page 342 · printed page 317 · b08

````text
import json
from pathlib import Path
 
WHICH_MODEL = "base"
dev_name = "mps"
 
local_path = Path(f"math500-{dev_name}.jsonl")  
if not local_path.exists():
    raise FileNotFoundError(
        f"{local_path} not found. Run ch03_main.ipynb to create it."
    )
 
results = []
with open(local_path, "r") as f:
    for line in f:
        if line.strip():
            results.append(json.loads(line))
 
print("Number of entries:", len(results))
````

### PDF page 342 · printed page 317 · b09

````text
Let’s print the dictionary keys to get a better idea of how the results dataset is 
structured:
````

### PDF page 342 · printed page 317 · b10

````text
print(results[0].keys())
````

### PDF page 342 · printed page 317 · b11

````text
This prints the following:
````

### PDF page 342 · printed page 317 · b12

````text
dict_keys(['index', 'problem', 'gtruth_answer', 'generated_text', 
'extracted', 'correct'])
````

### PDF page 342 · printed page 317 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=342|View original page]]

### PDF page 343 · printed page 318 · b01

````text
318
Appendix B  Exercise solutions
````

### PDF page 343 · printed page 318 · b02

````text
Each entry has multiple keys, but we are interested only in the generated_text key, 
which contains the model’s full answer. 
````

### PDF page 343 · printed page 318 · b03

````text
Next, we need to load the tokenizer so we can tokenize the answer text before calcu­
lating the number of tokens. This is similar to the code we used in listing 3.1:
````

### PDF page 343 · printed page 318 · b04

````text
from reasoning_from_scratch.qwen3 import (
    download_qwen3_small,
    Qwen3Tokenizer
)
 
if WHICH_MODEL == "base":
 
    download_qwen3_small(
        kind="base", tokenizer_only=True, out_dir="qwen3"
    )
    tokenizer_path = Path("qwen3") / "tokenizer-base.json"
    tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
 
elif WHICH_MODEL == "reasoning":
 
    download_qwen3_small(
        kind="reasoning", tokenizer_only=True, out_dir="qwen3"
    )
    tokenizer_path = Path("qwen3") / "tokenizer-reasoning.json"
    tokenizer = Qwen3Tokenizer(
        tokenizer_file_path=tokenizer_path,
        apply_chat_template=True,
        add_generation_prompt=True,
        add_thinking=True,
    )
````

### PDF page 343 · printed page 318 · b05

````text
Now we can calculate the average length as follows, which is similar to how we could 
have modified the evaluate_math500_stream function:
````

### PDF page 343 · printed page 318 · b06

````text
total_len = 0
 
for item in results:
    num_tokens = len(tokenizer.encode(item["generated_text"]))
    total_len += num_tokens
 
avg_len = total_len / len(results)
print(f"Average length: {avg_len:.2f} tokens")
````

### PDF page 343 · printed page 318 · b07

````text
The resulting average length is as follows:
````

### PDF page 343 · printed page 318 · b08

````text
Average length: 98.00 tokens
````

### PDF page 343 · printed page 318 · b09

````text
Table B.1 lists the average lengths for the different models and subsets.
````

### PDF page 344 · printed page 319 · b01

````text
	
319
Chapter 3
````

### PDF page 344 · printed page 319 · b02

````text
Table B.1  Average number of tokens on MATH-500
````

### PDF page 344 · printed page 319 · b03

````text
Model
Device
Average length
MATH-500 size
````

### PDF page 344 · printed page 319 · b04

````text
Base
CPU
97.30
10
````

### PDF page 344 · printed page 319 · b05

````text
Base
CUDA
96.74
500
````

### PDF page 344 · printed page 319 · b06

````text
Reasoning
CPU
891.80
10
````

### PDF page 344 · printed page 319 · b07

````text
Reasoning
CUDA
1361.21
500
````

### PDF page 344 · printed page 319 · b08

````text
As you can see from the results in table B.1, and as expected, the reasoning model gen­
erates much longer responses (in this case, approximately 10 times longer).
````

### PDF page 344 · printed page 319 · b09

````text
Exercise 3.3: Extending or changing the evaluation dataset
````

### PDF page 344 · printed page 319 · b10

````text
To evaluate the model on a larger dataset, you can simply change math_data[:10] to a 
different slice or larger number (up to 500) in the following function call:
````

### PDF page 344 · printed page 319 · b11

````text
num_correct, num_examples, acc = evaluate_math500_stream(
    model, tokenizer, device, 
    math_data=math_data[:10],
    max_new_tokens=2048,
    verbose=False
)
````

### PDF page 344 · printed page 319 · b12

````text
Table B.2 shows the accuracy values for different dataset sizes. (Since the MATH-500 
test set is already shuffled, no additional shuffling was applied.) As you can see, the first 
10 examples are not very representative of MATH-500 performance on the full set of 
500 examples.
````

### PDF page 344 · printed page 319 · b13

````text
Table B.2  Accuracies for different MATH-500 dataset sizes
````

### PDF page 344 · printed page 319 · b14

````text
Model
Device
Accuracy
MATH-500 size
````

### PDF page 344 · printed page 319 · b15

````text
Base
CUDA
30.0%
10
````

### PDF page 344 · printed page 319 · b16

````text
Base
CUDA
34.0%
50
````

### PDF page 344 · printed page 319 · b17

````text
Base
CUDA
27.0%
100
````

### PDF page 344 · printed page 319 · b18

````text
Base
CUDA
15.3%
500
````

### PDF page 344 · printed page 319 · b19

````text
Reasoning
CUDA
90.0%
10
````

### PDF page 344 · printed page 319 · b20

````text
Reasoning
CUDA
58.0%
50
````

### PDF page 344 · printed page 319 · b21

````text
Reasoning
CUDA
56.0%
100
````

### PDF page 344 · printed page 319 · b22

````text
Reasoning
CUDA
48.2%
500
````

### PDF page 344 · printed page 319 · b23

````text
We can also create an entirely new dataset in a style similar to MATH-500. For example, 
this book’s repository includes a dataset in MATH-500 style; we can use it by changing 
the filename from math500_test.json to math_new50_exercise.json in the chapter’s 
````

### PDF page 344 · printed page 319 · visual evidence

Page inventory records 0 embedded image placements and 68 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=344|View original page]]

### PDF page 345 · printed page 320 · b01

````text
320
Appendix B  Exercise solutions
````

### PDF page 345 · printed page 320 · b02

````text
code (this dataset is included in the book’s GitHub repository at https://github.com/
rasbt/reasoning-from-scratch/tree/main/ch03/01_main-chapter-code).
````

### PDF page 345 · printed page 320 · b03

````text
The performance of the models is as follows:
````

### PDF page 345 · printed page 320 · b04

````text
¡ Base: 36.0% (18/50)
````

### PDF page 345 · printed page 320 · b05

````text
¡ Reasoning: 80.0% (40/50)
````

### PDF page 345 · printed page 320 · b06

````text
On the new 50-example dataset, the base model reaches 36.0% accuracy, which is close 
to its 34.0% accuracy on the 50-example MATH-500 subset shown in table B.2. The 
reasoning model reaches 80.0% accuracy on the new dataset, which is higher than 
its 58.0% accuracy on the same MATH-500 subset. This suggests that the reasoning 
model’s strong performance is not limited to the original MATH-500 examples. While 
possible overlap with Qwen3’s training data cannot be ruled out, these results do not 
show signs of extensive overfitting to MATH-500.
````

### PDF page 345 · printed page 320 · b07

````text
Exercise 3.4: Experimenting with different prompt templates
````

### PDF page 345 · printed page 320 · b08

````text
We could use an alternative prompt, similar to the one suggested in the chapter, that 
uses the word “problem” instead of “question”:
````

### PDF page 345 · printed page 320 · b09

````text
def render_prompt(prompt):
    template = (
        "You are a helpful math assistant.\n"
        "Solve the problem and write the final "
        "result on a new line as:\n"
        "\\boxed{ANSWER}\n\n"
        f"Problem:\n{prompt}\n\nAnswer:"
    )
    return template
````

### PDF page 345 · printed page 320 · b10

````text
On the 500 examples, using this prompt improves the base model’s performance from 
15.3% to 31.2%. It also improves the reasoning model’s performance from 48.2% to 
50.0%.
From these observations, we may conclude that the base model is much more sensitive 
to the prompt format (likely due to memorizing some prompt-formatted MATH-500 exam­
ples from the training set) than the reasoning model. The latter seems largely unaffected.
````

### PDF page 345 · printed page 320 · b11

````text
B.3	
Chapter 4
````

### PDF page 345 · printed page 320 · b12

````text
Exercise 4.1: Using chain-of-thought prompting on MATH-500
The modification only requires adding a prompt suffix such as "\n\nExplain step by 
````

### PDF page 345 · printed page 320 · b13

````text
step." after applying the prompt template. Only a very small portion of code in the 
MATH-500 evaluation function from chapter 3 needs to be updated, as follows:
````

### PDF page 345 · printed page 320 · b14

````text
def evaluate_math500_stream(...):
    # ...
        for i, row in enumerate(math_data, start=1):
            prompt = render_prompt(row["problem"])
            prompt += "\n\nExplain step by step."  # NEW
            gen_text = generate_text_stream_concat(
                model, tokenizer, prompt, device,
````

### PDF page 346 · printed page 321 · b01

````text
	
321
Chapter 4
````

### PDF page 346 · printed page 321 · b02

````text
                max_new_tokens=max_new_tokens,
                verbose=verbose,
            )
 
     # ...
````

### PDF page 346 · printed page 321 · b03

````text
The improvements are shown in row 3 of table 4.1.
````

### PDF page 346 · printed page 321 · b04

````text
Exercise 4.2: Using temperature scaling and top-p filtering on MATH-500
Here, we replace the generate_text_stream_concat function with generate_text_
````

### PDF page 346 · printed page 321 · b05

````text
stream_concat_flex and pass in generate_text_top_p_stream_cache as its generation 
function. The updated MATH-500 evaluation function from chapter 3 follows, and the 
changes are marked with comments labeled # NEW:
````

### PDF page 346 · printed page 321 · b06

````text
def evaluate_math500_stream(
    model,
    tokenizer,
    device,
    math_data,
    out_path=None,
    max_new_tokens=512,
    verbose=False,
    temperature=1.0,  # NEW
    top_p=1.0,        # NEW
):
 
    # ...
 
    with open(out_path, "w", encoding="utf-8") as f:
        for i, row in enumerate(math_data, start=1):
            prompt = render_prompt(row["problem"])
            gen_text = generate_text_stream_concat_flex( # NEW
                model, tokenizer, prompt, device,
                max_new_tokens=max_new_tokens,
                verbose=verbose,
                generate_func=generate_text_top_p_stream_cache,  # NEW
                temperature=temperature,                         # NEW
                top_p=top_p                                      # NEW
            )
    # ...
````

### PDF page 346 · printed page 321 · b07

````text
The difference between this modified function and the baseline from chapter 3 can be 
seen in rows 1 and 4 of table 4.1.
````

### PDF page 346 · printed page 321 · b08

````text
Exercise 4.3: Using self-consistency sampling on MATH-500
Starting from the evaluate_math500_stream function in listing 3.15, the first modifica­
tion is to replace the line gen_text = generate_text_stream_concat(...) with a call to 
````

### PDF page 346 · printed page 321 · b09

````text
results = self_consistency_vote(...) from section 4.6. 
````

### PDF page 346 · printed page 321 · b10

````text
The second modification adds a simple tiebreaking rule that selects the first occur­
rence of the most frequent answer. For instance, if the sampled results are 1, 3, 5, 3, 5, 
the function would return 3 because it is the first member of the most frequent group.
````

### PDF page 347 · printed page 322 · b01

````text
322
Appendix B  Exercise solutions
````

### PDF page 347 · printed page 322 · b02

````text
Since the most frequent answers are stored in results["majority_winners"], 
one straightforward way to break ties is to take the first element of this list, that is, 
````

### PDF page 347 · printed page 322 · b03

````text
results["majority_winners"][0].
````

### PDF page 347 · printed page 322 · b04

````text
Those changes are illustrated in the following code excerpts:
````

### PDF page 347 · printed page 322 · b05

````text
def evaluate_math500_stream(
    model,
    tokenizer,
    device,
    math_data,
    out_path=None,
    max_new_tokens=2048,
    verbose=False,
    prompt_suffix="",    # NEW
    temperature=1.0,     # NEW
    top_p=1.0,           # NEW
    seed=None,           # NEW
    num_samples=10,      # NEW
):
 
    if out_path is None:
        dev_name = str(device).replace(":", "-")
        out_path = Path(f"math500-{dev_name}.jsonl")
 
    num_examples = len(math_data)
    num_correct = 0
    start_time = time.time()
 
    with open(out_path, "w", encoding="utf-8") as f:
        for i, row in enumerate(math_data, start=1):
            prompt = render_prompt(row["problem"])
 
            ##############################################################
            # NEW
            prompt += prompt_suffix
            results = self_consistency_vote(
                model=model,
                tokenizer=tokenizer,
                prompt=prompt,
                device=device,
                num_samples=num_samples,
                temperature=temperature,
                top_p=top_p,
                max_new_tokens=max_new_tokens,
                show_progress=False,
                show_long_answer=False,
                seed=seed,
            )
 
            # resolve ties
            if results["final_answer"] is None:
                extracted = results["majority_winners"][0]
            else:
                extracted = results["final_answer"]
 
````

### PDF page 348 · printed page 323 · b01

````text
	
323
Chapter 4
````

### PDF page 348 · printed page 323 · b02

````text
            # extracted = extract_final_candidate(
            #     gen_text
            # )
 
            # Optionally, get long answer
            if extracted is not None:
                for idx, s in enumerate(results["short_answers"]):
                    if s == extracted:
                        long_answer = results["full_answers"][idx]
                        break
            gen_text = long_answer
            ##############################################################
 
            is_correct = grade_answer(
                extracted, row["answer"]
            )
            num_correct += int(is_correct)
    # ...
````

### PDF page 348 · printed page 323 · b03

````text
The performance improvements from self-consistency sampling are summarized and 
discussed in table 4.1 (rows 5–7 and 9–12).
````

### PDF page 348 · printed page 323 · b04

````text
Exercise 4.4: Early stopping in self-consistency sampling
````

### PDF page 348 · printed page 323 · b05

````text
The early stopping check can be implemented by adding a few lines of code to see 
whether the given answer has already been counted multiple times, or, more specifi­
cally, whether the given answer count is greater than num_samples / 2:
````

### PDF page 348 · printed page 323 · b06

````text
if early_stop and counts[short] > num_samples / 2:
    majority_winners = [short]
    final_answer = short
    break
````

### PDF page 348 · printed page 323 · b07

````text
The following excerpt from the modified self_consistency_vote function illustrates 
where to insert this code:
````

### PDF page 348 · printed page 323 · b08

````text
def self_consistency_vote(
    # ...
    early_stop=True,   # NEW
):
    # ...
 
        if show_progress:
            print(f"[Sample {i+1}/{num_samples}] → {short!r}")
 
        #########################################################
        # NEW
        # Early stop if one answer already meets >= 50% majority
        if early_stop and counts[short] > num_samples / 2:
            majority_winners = [short]
            final_answer = short
            break
        #########################################################
 
````

### PDF page 349 · printed page 324 · b01

````text
324
Appendix B  Exercise solutions
````

### PDF page 349 · printed page 324 · b02

````text
    if final_answer is None:
        mc = counts.most_common()
        if mc:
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

### PDF page 349 · printed page 324 · b03

````text
B.4	
Chapter 5
````

### PDF page 349 · printed page 324 · b04

````text
Exercise 5.1: Using the heuristic scorer as a tiebreaker in self-consistency
````

### PDF page 349 · printed page 324 · b05

````text
There are many ways to implement this. Perhaps the easiest approach is to handle it 
outside the self-consistency function and work directly with the returned dictionary, sim­
ilar to what we did in exercise 4.4, where we implemented the tiebreaking logic directly 
inside the evaluate_math500_stream function. The relevant lines are shown here:
````

### PDF page 349 · printed page 324 · b06

````text
# ...
from reasoning_from_scratch.ch05 import heuristic_score
 
def evaluate_math500_stream(
    #...
    # ...
            results = self_consistency_vote(...)
            # Majority vote winner available
            if results["final_answer"] is not None:
                extracted = results["final_answer"]
 
            ### NEW: Break tie with heuristic_score
            else:
                best = None
                best_score = float("-inf")
                for cand in results["majority_winners"]:
                    scores = [
                        heuristic_score(results["full_answers"][idx],   
                                        prompt=prompt)
                        for idx in results["groups"][cand]
                    ]
                    score = max(scores)
                    if score > best_score:
                        best_score = score
                        best = cand
                extracted = best
            # ...
    # ...
    return num_correct, num_examples, acc
````

### PDF page 350 · printed page 325 · b01

````text
	
325
Chapter 5
````

### PDF page 350 · printed page 325 · b02

````text
The results are shown in table B.3. The accuracy values and runtimes were computed 
on all 500 samples in the MATH-500 test set using a "cuda" GPU (DGX Spark).
````

### PDF page 350 · printed page 325 · b03

````text
Table B.3  MATH-500 self-consistency score with different tiebreaking
````

### PDF page 350 · printed page 325 · b04

````text
Method
Model
Accuracy
Time
````

### PDF page 350 · printed page 325 · b05

````text
1
Baseline with chain-of-thought prompting
Base
33.4%
129.2 min
````

### PDF page 350 · printed page 325 · b06

````text
2
Self-consistency (n=3)
Base
43.2%
328.2 min
````

### PDF page 350 · printed page 325 · b07

````text
3
Self-consistency (n=3) + heuristic
Base
43.4%
326.5 min
````

### PDF page 350 · printed page 325 · b08

````text
4
Self-consistency (n=3) + avg. logprob
Base
44.8%
327.7 min
````

### PDF page 350 · printed page 325 · b09

````text
Row 1 in table B.3 is the baseline from chapter 4 without self-consistency. Row 2 doesn’t 
use a scorer for tiebreaking, so if there is a tie among the answers, it chooses the one 
that appears first. Using a heuristic scorer (row 3) as a tiebreaker results in a slight 
improvement. The best, though still minimal, improvement is achieved with the log­
prob scorer as a tiebreaker (row 4).
````

### PDF page 350 · printed page 325 · b10

````text
Exercise 5.2: Using the heuristic scorer in a best-of-N setup
````

### PDF page 350 · printed page 325 · b11

````text
Best-of-N is similar to self-consistency in that we generate multiple answers. But instead 
of selecting the final answer by majority vote, we score all generated answers using a 
scoring function, such as heuristic_score, and return the highest-scoring one. There 
are several ways to implement this behavior, but the simplest approach is to use the 
existing self-consistency function from chapter 4 as a template and swap in heuristic_
````

### PDF page 350 · printed page 325 · b12

````text
score, as follows:
````

### PDF page 350 · printed page 325 · b13

````text
# ...
from reasoning_from_scratch.ch05 import (
    heuristic_score
)
 
def self_consistency_vote( #...):
    full_answers, short_answers = [], []
    counts = Counter()
    groups = {}
    majority_winners, final_answer = [], None
    best_score, best_idx = float("-inf"), None
 
    for i in range(num_samples):
        if seed is not None:
            torch.manual_seed(seed + i + 1)
 
        answer = generate_text_stream_concat_flex(
            model=model,
            tokenizer=tokenizer,
            prompt=prompt,
            device=device,
            max_new_tokens=max_new_tokens,
            verbose=show_long_answer,
````

### PDF page 350 · printed page 325 · visual evidence

Page inventory records 0 embedded image placements and 36 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=350|View original page]]

### PDF page 351 · printed page 326 · b01

````text
326
Appendix B  Exercise solutions
````

### PDF page 351 · printed page 326 · b02

````text
            generate_func=generate_text_top_p_stream_cache,
            temperature=temperature,
            top_p=top_p,
        )
 
        short = extract_final_candidate(answer, fallback="number_then_full")
        full_answers.append(answer)
        short_answers.append(short)
        counts[short] += 1
 
        if short in groups:
            groups[short].append(i)
        else:
            groups[short] = [i]
 
        score = heuristic_score(answer, prompt=prompt)
 
        if score > best_score:
            best_score, best_idx = score, i
        # ...
````

### PDF page 351 · printed page 326 · b03

````text
Table B.4 compares the baseline with two best-of-N variants, one using the heuristic 
scorer and one using average log probability to select among three sampled answers. 
````

### PDF page 351 · printed page 326 · b04

````text
Table B.4  MATH-500 best-of-N scores with heuristic and average logprob scores
````

### PDF page 351 · printed page 326 · b05

````text
Method
Model
Accuracy
Time
````

### PDF page 351 · printed page 326 · b06

````text
1
Baseline with chain-of-thought prompting
Base
33.4%
129.2 min
````

### PDF page 351 · printed page 326 · b07

````text
2
Best-of-N (n=3) + heuristic
Base
40.6%
327.7 min
````

### PDF page 351 · printed page 326 · b08

````text
3
Best-of-N (n=3) + avg. logprob
Base
43.2%
330.2 min
````

### PDF page 351 · printed page 326 · b09

````text
The accuracy values and runtimes shown in the table were computed on all 500 sam­
ples in the MATH-500 test set using a "cuda" GPU (DGX Spark).
````

### PDF page 351 · printed page 326 · b10

````text
Exercise 5.3: Using the logprob scorer as a tiebreaker in self-consistency
````

### PDF page 351 · printed page 326 · b11

````text
The solution is similar to exercise 5.1, except that we swap heuristic_score with avg_
````

### PDF page 351 · printed page 326 · b12

````text
logprob_answer, as follows:
````

### PDF page 351 · printed page 326 · b13

````text
# ...
# from reasoning_from_scratch.ch05 import heuristic_score
from reasoning_from_scratch.ch05 import avg_logprob_answer
 
def evaluate_math500_stream(# ...)
    # ...
 
    # score = heuristic_score(
    #    candidate_full, prompt=prompt
    # )
    score = avg_logprob_answer(
        model=model,
````

### PDF page 351 · printed page 326 · visual evidence

Page inventory records 0 embedded image placements and 27 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=351|View original page]]

### PDF page 352 · printed page 327 · b01

````text
	
327
Chapter 5
````

### PDF page 352 · printed page 327 · b02

````text
        tokenizer=tokenizer,
        prompt=prompt,
        answer=candidate_full,
        device=device,
    )
   # ...
````

### PDF page 352 · printed page 327 · b03

````text
The results were included in table B.3 (exercise 5.1), in row 4.
````

### PDF page 352 · printed page 327 · b04

````text
Exercise 5.4: Using the logprob scorer in a best-of-N setup
````

### PDF page 352 · printed page 327 · b05

````text
To implement best-of-N with a logprob scorer, we can use the code from exercise 5.2 
and swap the heuristic_score with avg_logprob_answer, as follows:
````

### PDF page 352 · printed page 327 · b06

````text
from reasoning_from_scratch.ch05 import (
    avg_logprob_answer
)
# ...
            score = avg_logprob_answer(
                model=model,
                tokenizer=tokenizer,
                prompt=prompt,
                answer=answer,
                device=device
            )
        if score > best_score:
            best_score, best_idx = score, i
# ...
````

### PDF page 352 · printed page 327 · b07

````text
The resulting MATH-500 score is shown in table B.4 (exercise 5.2).
````

### PDF page 352 · printed page 327 · b08

````text
Exercise 5.5: Using the heuristic score for self-refinement
````

### PDF page 352 · printed page 327 · b09

````text
Using the heuristic_score is even simpler than using the logprob score; all we need to 
do is change the following code:
````

### PDF page 352 · printed page 327 · b10

````text
from functools import partial
 
avg_logprob_score = partial(
    avg_logprob_answer,
    model=model,
    tokenizer=tokenizer,
    device=device
)
torch.manual_seed(0)
 
results_logprob = self_refinement_loop(
    model=model,
    tokenizer=tokenizer,
    raw_prompt=raw_prompt,
    device=device,
    iterations=2,
    max_response_tokens=2048,
    max_critique_tokens=256,
    score_fn=avg_logprob_score,
````

### PDF page 353 · printed page 328 · b01

````text
328
Appendix B  Exercise solutions
````

### PDF page 353 · printed page 328 · b02

````text
    verbose=True,
    temperature=0.7,
    top_p=0.9,
)
````

### PDF page 353 · printed page 328 · b03

````text
The updated code is
````

### PDF page 353 · printed page 328 · b04

````text
torch.manual_seed(0)
results_logprob = self_refinement_loop(
    model=model,
    tokenizer=tokenizer,
    raw_prompt=raw_prompt,
    device=device,
    iterations=2,
    max_response_tokens=2048,
    max_critique_tokens=256,
    score_fn=heuristic_score,  # NEW
    verbose=True,
    temperature=0.7,
    top_p=0.9,
)
````

### PDF page 353 · printed page 328 · b05

````text
The improvements over the baseline in chapter 3 and the self-consistency results from 
chapter 4 are shown in table 5.1 (rows 4, 5, and 10).
````

### PDF page 353 · printed page 328 · b06

````text
B.5	
Chapter 6
````

### PDF page 353 · printed page 328 · b07

````text
Exercise 6.1: Adding format-aware reward shaping
````

### PDF page 353 · printed page 328 · b08

````text
We can assign a partial reward (score 0.5) if no "\boxed{}" answer is found, using the 
````

### PDF page 353 · printed page 328 · b09

````text
fallback="number_then_full" fallback we coded in chapter 3, as follows:
````

### PDF page 353 · printed page 328 · b10

````text
from reasoning_from_scratch.ch03 import (
    extract_final_candidate, grade_answer
)
 
def reward_rlvr(answer_text, ground_truth):
    
    # 1) Try to extract a boxed answer
    boxed = extract_final_candidate(
        answer_text, fallback=None
    )
    if boxed:
        correct = grade_answer(boxed, ground_truth)
        return 1.0 if correct else 0.0
 
    # 2) If no boxed answer is found, look for number
    unboxed = extract_final_candidate(
        answer_text, fallback="number_then_full"
    )
    if unboxed:
        correct = grade_answer(unboxed, ground_truth)
        return 0.5 if correct else 0.0
 
    return 0.0
````

### PDF page 354 · printed page 329 · b01

````text
	
329
Chapter 7
````

### PDF page 354 · printed page 329 · b02

````text
When plugged into the chapter 6 code and trained under the same settings, the 
partial-­reward variant achieves lower accuracy (37.8%) than the standard GRPO setup 
(47.4%), despite using a similar number of tokens on average, as shown in table B.5.
````

### PDF page 354 · printed page 329 · b03

````text
Table B.5  MATH-500 accuracies for strict and partial rewards
````

### PDF page 354 · printed page 329 · b04

````text
Method
Step
Max 
tokens
````

### PDF page 354 · printed page 329 · b05

````text
Num 
rollouts
Accuracy
Average 
````

### PDF page 354 · printed page 329 · b06

````text
tokens
````

### PDF page 354 · printed page 329 · b07

````text
1
GRPO (chapter 6)
50
512
8
47.4%
586.11
````

### PDF page 354 · printed page 329 · b08

````text
2
GRPO partial rewards (exercise 6.1)
50
512
8
37.8%
550.33
````

### PDF page 354 · printed page 329 · b09

````text
Exercise 6.2: Zero-advantage cases
````

### PDF page 354 · printed page 329 · b10

````text
If the rewards are all equal (for instance, they are all 0 or all 1), the advantages will all 
be 0 because subtracting the mean removes the shared reward value and leaves only 
zeros, as you can see here:
````

### PDF page 354 · printed page 329 · b11

````text
import torch
 
rollout_rewards = [0., 0., 0., 0.]
rewards = torch.tensor(rollout_rewards)
advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-4)
print(advantages)
````

### PDF page 354 · printed page 329 · b12

````text
This returns tensor([0., 0., 0., 0.]).
````

### PDF page 354 · printed page 329 · b13

````text
Similarly, if we change the rollout rewards to rollout_rewards = [0., 0., 0., 0.], 
we get the same all-zero tensor, tensor([0., 0., 0., 0.]).
````

### PDF page 354 · printed page 329 · b14

````text
In short, if all rewards in a group are identical, for example, all rewards are 0 or all 
rewards are 1, then 𝑟𝑖 - 𝜇𝑖 = 0 for all i rollouts. As a result, the policy gradient is zero, and 
the model parameters are not updated for that prompt.
````

### PDF page 354 · printed page 329 · b15

````text
This behavior is intentional. If all rollouts are equally bad or equally good, there is no 
relative signal to tell the model which behavior to reinforce or suppress. Intuitively, if 
the model answers all the questions correctly, there is no need to update it. Conversely, 
if the model answers all the questions incorrectly, we don’t want to update the model to 
reinforce that behavior.
````

### PDF page 354 · printed page 329 · b16

````text
B.6	
Chapter 7
````

### PDF page 354 · printed page 329 · b17

````text
Exercise 7.1: Testing the <think> format reward
````

### PDF page 354 · printed page 329 · b18

````text
The following code checks that the format reward is zero if the <think> tokens are used 
incorrectly:
````

### PDF page 354 · printed page 329 · b19

````text
from pathlib import Path
import torch
from reasoning_from_scratch.qwen3 import Qwen3Tokenizer
from reasoning_from_scratch.qwen3 import download_qwen3_small
from reasoning_from_scratch.ch07 import reward_format
 
````

### PDF page 354 · printed page 329 · visual evidence

Page inventory records 0 embedded image placements and 40 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=354|View original page]]

### PDF page 355 · printed page 330 · b01

````text
330
Appendix B  Exercise solutions
````

### PDF page 355 · printed page 330 · b02

````text
download_qwen3_small(
    kind="reasoning", tokenizer_only=True, out_dir="qwen3"
)
tokenizer_path = Path("qwen3") / "tokenizer-reasoning.json"
tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
 
prompt = "Calculate ..."
 
def check_case(name, rollout):
    token_ids = tokenizer.encode(prompt + rollout)
    prompt_len = len(tokenizer.encode(prompt))
    reward = reward_format(
        token_ids=torch.tensor(token_ids),
        prompt_len=prompt_len,
    )
    print(f"{name}: {reward}")
 
# 1) Correct case
check_case(
    "Correct order",
    "Let's ... <think> ... </think> ..."
)
# 2) Typo in tag
check_case(
    "Typo in <think>",
    "Let's ... <thnik> ... </think> ..."
)
# 3) Reversed order
check_case(
    "Reversed order",
    "Let's ... </think> ... <think> ..."
)
 
# 4) Missing one tag
check_case(
    "Missing </think>",
    "Let's ... <think> ..."
)
````

### PDF page 355 · printed page 330 · b03

````text
The output is as follows, indicating that the function requires correct <think>...
````

### PDF page 355 · printed page 330 · b04

````text
</think> tag usage to award a reward of 1.0:
````

### PDF page 355 · printed page 330 · b05

````text
Correct order: 1.0
Typo in <think>: 0.0
Reversed order: 0.0
Missing </think>: 0.0
````

### PDF page 355 · printed page 330 · b06

````text
Exercise 7.2: Making the format reward conditional
````

### PDF page 355 · printed page 330 · b07

````text
The implementation of the conditional reward is very simple; in the chapter, we dis­
cussed implementing the overall reward as follows:
````

### PDF page 355 · printed page 330 · b08

````text
reward = rlvr_reward + format_reward_weight * format_reward
````

### PDF page 356 · printed page 331 · b01

````text
	
331
Chapter 7
````

### PDF page 356 · printed page 331 · b02

````text
This is one way to disable the reward when the correctness reward (rlvr_reward) is 0.0:
````

### PDF page 356 · printed page 331 · b03

````text
if conditional_reward:
    format_reward *= rlvr_reward
reward = rlvr_reward + format_reward_weight * format_reward
````

### PDF page 356 · printed page 331 · b04

````text
To use this in practice, you can run the 7_6_plus_format_reward.py script, which we 
used in section 7.6, with the --conditional_reward flag enabled.
````

### PDF page 356 · printed page 331 · b05

````text
You can download the log file of this run (using settings similar to those in section 
7.6) and plot it as follows:
````

### PDF page 356 · printed page 331 · b06

````text
from reasoning_from_scratch.ch07 import download_from_github
from reasoning_from_scratch.ch07 import plot_grpo_metrics
download_from_github(
    "ch07/02_logs/7_6_plus_format_reward_conditional_metrics.csv"
)
plot_grpo_metrics(
    "7_6_plus_format_reward_conditional_metrics.csv",
    columns=["loss", "reward_avg", "avg_response_len", "eval_acc"],
)
````

### PDF page 356 · printed page 331 · b07

````text
Average reward
drops but recovers
````

### PDF page 356 · printed page 331 · b08

````text
Accuracy drops
but recovers
````

### PDF page 356 · printed page 331 · b09

````text
The average response length
is steadily decreasing.
````

### PDF page 356 · printed page 331 · b10

````text
Figure B.1  Basic metrics from a GRPO training run with a conditional format reward
````

### PDF page 356 · printed page 331 · b11

````text
The plots in figure B.1 show that the evaluation accuracy and reward average take a big 
hit but seem to recover. Overall, despite the performance crash, this looks more stable 
````

### PDF page 356 · printed page 331 · visual evidence

Page inventory records 0 embedded image placements and 238 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=356|View original page]]

### PDF page 357 · printed page 332 · b01

````text
332
Appendix B  Exercise solutions
````

### PDF page 357 · printed page 332 · b02

````text
than before, and the trend indicates that performance would improve further with 
longer training. 
````

### PDF page 357 · printed page 332 · b03

````text
The previous plot focused on the main training metrics. To inspect the effect of the 
conditional format reward more directly, we can plot additional metrics from the same 
run:
````

### PDF page 357 · printed page 332 · b04

````text
plot_grpo_metrics(
    "7_6_plus_format_reward_conditional_metrics.csv",
    columns=["reward_avg", "format_reward_avg", "adv_std", "entropy_avg"],
)
````

### PDF page 357 · printed page 332 · b05

````text
The average format reward curve
mimicks average reward curve.
````

### PDF page 357 · printed page 332 · b06

````text
The average entropy (randomness)
increases after the first 200 steps.
````

### PDF page 357 · printed page 332 · b07

````text
Figure B.2  Additional metrics from a GRPO training run with a conditional format reward
````

### PDF page 357 · printed page 332 · b08

````text
In figure B.2, we see the average format reward mimicking the average reward graph 
almost perfectly, which is a good sanity check that the conditional logic is working. The 
average format reward also shows how much of the total reward is coming from the 
format term on the subset of correct answers.
````

### PDF page 357 · printed page 332 · b09

````text
As we can see, though, since the average format reward graph echoes the average 
reward one, it’s mainly a bonus. It looks like it’s always awarded if the model is cor­
rect; this makes sense because the trained reasoning model already knows how to use 
````

### PDF page 357 · printed page 332 · b10

````text
<think>...</think> tags correctly, and we can see that it doesn’t unlearn this ability.
````

### PDF page 357 · printed page 332 · visual evidence

Page inventory records 0 embedded image placements and 262 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=357|View original page]]

### PDF page 358 · printed page 333 · b01

````text
	
333
Chapter 8
````

### PDF page 358 · printed page 333 · b02

````text
The entropy increase is still a bit troubling, though, and could hint at training insta­
bilities that could be addressed by other means (like tighter clipping with smaller 
````

### PDF page 358 · printed page 333 · b03

````text
clip_eps).
````

### PDF page 358 · printed page 333 · b04

````text
B.7	
Chapter 8
````

### PDF page 358 · printed page 333 · b05

````text
Exercise 8.1: Training and validation set lengths
````

### PDF page 358 · printed page 333 · b06

````text
To calculate the training and validation answer length statistics, you can add the fol­
lowing commands at the end of listing 8.7 in section 8.4.3, following the partitioning:
````

### PDF page 358 · printed page 333 · b07

````text
compute_length(train_examples)
# Prints
# Average: 1180 tokens
# Shortest: 236 tokens (index 5730)
# Longest: 2048 tokens (index 1319)
````

### PDF page 358 · printed page 333 · b08

````text
As you can see, the average token length (1180 versus 1106) is fairly similar, and the 
datasets should be relatively balanced.
````

### PDF page 358 · printed page 333 · b09

````text
As a bonus, we can plot histograms to visualize the distributions:
````

### PDF page 358 · printed page 333 · b10

````text
import matplotlib.pyplot as plt
 
train_lengths = [len(ex["token_ids"]) for ex in train_examples]
val_lengths = [len(ex["token_ids"]) for ex in val_examples]
 
# Normalize counts because the validation split is much smaller
bins = range(0, max(train_lengths + val_lengths) + 64, 64)
 
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(train_lengths, bins=bins, density=True, alpha=0.6, label="Train")
ax.hist(val_lengths, bins=bins, density=True, alpha=0.6, label="Validation")
ax.set_xlabel("Token length")
ax.set_ylabel("Density")
ax.legend()
plt.tight_layout()
plt.show()
````

### PDF page 358 · printed page 333 · b11

````text
The resulting plot is shown in figure B.3.
````

### PDF page 358 · printed page 333 · b12

````text
There are far fewer validation samples, which is why the validation histogram seems a 
bit jagged, but as you can see, it still provides good coverage of the distribution.
````

### PDF page 358 · printed page 333 · b13

````text
Exercise 8.2: Distilling without <think> tokens
````

### PDF page 358 · printed page 333 · b14

````text
We can replicate the runs without <think></think> tokens in the script execution 
command:
````

### PDF page 358 · printed page 333 · b15

````text
uv run distill.py \
--data_path deepseek-r1-math-train.json \
--validation_size 25 \
--epochs 3 \
--lr 1e-5 \
````

### PDF page 359 · printed page 334 · b01

````text
334
Appendix B  Exercise solutions
````

### PDF page 359 · printed page 334 · b02

````text
--max_seq_len 2048 \
--grad_clip 1.0
````

### PDF page 359 · printed page 334 · b03

````text
Figure B.3  Distribution of training and validation set lengths
````

### PDF page 359 · printed page 334 · b04

````text
For the evaluation, we can use the base instead of reasoning model:
````

### PDF page 359 · printed page 334 · b05

````text
uv run evaluate_math500.py \
--dataset_size 500 \
--which_model base \
--max_new_tokens 4096 \
--checkpoint_path \
run_11/checkpoints/distill/qwen3-0.6B-distill-step05746-epoch1.pth
````

### PDF page 359 · printed page 334 · b06

````text
The results are shown in table B.6, where the new results (without <think> tokens) 
are shown first, with the corresponding think-token results (from the chapter) in 
parentheses.
````

### PDF page 359 · printed page 334 · b07

````text
Table B.6  MATH-500 task accuracy with and without <think> tokens
````

### PDF page 359 · printed page 334 · b08

````text
Method
Epoch
Final validation loss
MATH-500 accuracy
````

### PDF page 359 · printed page 334 · b09

````text
1
Base Qwen3 0.6B (chapter 3)
-
-
15.2%
````

### PDF page 359 · printed page 334 · b10

````text
2
Reasoning Qwen3 0.6B (chapter 3)
-
-
48.2%
````

### PDF page 359 · printed page 334 · b11

````text
3
DeepSeek-R1
1
0.5436 (0.5404)
31.8% (30.6%)
````

### PDF page 359 · printed page 334 · b12

````text
4
DeepSeek-R1
2
0.5349 (0.5339)
31.8% (32.4%)
````

### PDF page 359 · printed page 334 · visual evidence

Page inventory records 0 embedded image placements and 236 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=359|View original page]]

### PDF page 360 · printed page 335 · b01

````text
	
335
Chapter 8
````

### PDF page 360 · printed page 335 · b02

````text
Table B.6  MATH-500 task accuracy with and without <think> tokens (continued)
````

### PDF page 360 · printed page 335 · b03

````text
Method
Epoch
Final validation loss
MATH-500 accuracy
````

### PDF page 360 · printed page 335 · b04

````text
5
DeepSeek-R1
3
0.5343 (0.5306)
30.2% (33.6%)
````

### PDF page 360 · printed page 335 · b05

````text
6
Qwen3 235B-A22B
1
0.4043 (0.3130)
44.8% (45.0%)
````

### PDF page 360 · printed page 335 · b06

````text
7
Qwen3 235B-A22B
2
0.3963 (0.3087)
39.4% (43.8%)
````

### PDF page 360 · printed page 335 · b07

````text
8
Qwen3 235B-A22B
3
0.3948 (0.3078)
39.8% (44.2%)
````

### PDF page 360 · printed page 335 · b08

````text
Interestingly, the Qwen3 model has a lower validation loss when <think></think> 
tokens are omitted, but this doesn’t translate into better modeling performance. The 
omission of <think> makes the results slightly worse in almost all cases.
````

### PDF page 360 · printed page 335 · visual evidence

Page inventory records 0 embedded image placements and 36 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=360|View original page]]
