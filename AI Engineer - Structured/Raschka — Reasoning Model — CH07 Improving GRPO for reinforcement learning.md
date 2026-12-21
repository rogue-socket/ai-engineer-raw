# Improving GRPO for reinforcement learning

[[AI Engineer - Knowledge Graph/Graph/Books/Raschka — Build a Reasoning Model|Book and coverage index]]

[[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=250|Original PDF pages 250–291]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Improving GRPO for reinforcement learning

### PDF page 250 · printed page 225 · b01

````text
Improving GRPO for 
reinforcement learning
````

### PDF page 250 · printed page 225 · b02

````text
7
````

### PDF page 250 · printed page 225 · b03

````text
This chapter covers
````

### PDF page 250 · printed page 225 · b04

````text
¡ Interpreting training curves and evaluation 
````

### PDF page 250 · printed page 225 · b05

````text
metrics
````

### PDF page 250 · printed page 225 · b06

````text
¡ Preventing the model from exploiting the reward 
````

### PDF page 250 · printed page 225 · b07

````text
signal
````

### PDF page 250 · printed page 225 · b08

````text
¡ Extending task-correctness rewards with additional 
````

### PDF page 250 · printed page 225 · b09

````text
response-formatting rewards
````

### PDF page 250 · printed page 225 · b10

````text
Previously, we implemented the GRPO algorithm for reinforcement learning with 
verifiable rewards (RLVR) from end to end. Now, as shown in figure 7.1, we’ll pick 
up from that baseline and focus on what happens when we run longer training.
````

### PDF page 250 · printed page 225 · b11

````text
In particular, we’ll discuss which metrics are worth tracking (beyond reward and 
accuracy), how to spot failure modes early, and why training can become unstable 
even when the code is “correct.” As it turns out, basic GRPO can lead to training 
instability, so this chapter also introduces practical GRPO extensions and fixes that 
are used in reasoning-model training.
````

### PDF page 250 · printed page 225 · b12

````text
225
````

### PDF page 250 · printed page 225 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=250|View original page]]

### PDF page 251 · printed page 226 · b01

````text
226
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 251 · printed page 226 · b02

````text
Stage 2: Measuring
````

### PDF page 251 · printed page 226 · b03

````text
Stage 4: Reasoning
````

### PDF page 251 · printed page 226 · b04

````text
performance
````

### PDF page 251 · printed page 226 · b05

````text
(chapter 3)
Stage 3: Reasoning
````

### PDF page 251 · printed page 226 · b06

````text
with training
(chapters 6 to 8)
````

### PDF page 251 · printed page 226 · b07

````text
Stage 1: LLM basics
````

### PDF page 251 · printed page 226 · b08

````text
4
````

### PDF page 251 · printed page 226 · b09

````text
2
````

### PDF page 251 · printed page 226 · b10

````text
without training
(chapters 4 and 5)
````

### PDF page 251 · printed page 226 · b11

````text
(chapter 2)
````

### PDF page 251 · printed page 226 · b12

````text
Evaluation
````

### PDF page 251 · printed page 226 · b13

````text
Training
techniques
````

### PDF page 251 · printed page 226 · b14

````text
3
````

### PDF page 251 · printed page 226 · b15

````text
1
````

### PDF page 251 · printed page 226 · b16

````text
Conventional
````

### PDF page 251 · printed page 226 · b17

````text
LLM
````

### PDF page 251 · printed page 226 · b18

````text
Inference
techniques
````

### PDF page 251 · printed page 226 · b19

````text
Reinforcement
````

### PDF page 251 · printed page 226 · b20

````text
Benchmark-based
````

### PDF page 251 · printed page 226 · b21

````text
learning
````

### PDF page 251 · printed page 226 · b22

````text
evaluation
````

### PDF page 251 · printed page 226 · b23

````text
Loading pretrained
````

### PDF page 251 · printed page 226 · b24

````text
weights
````

### PDF page 251 · printed page 226 · b25

````text
Advanced text
generation and voting
````

### PDF page 251 · printed page 226 · b26

````text
Judgment-based
````

### PDF page 251 · printed page 226 · b27

````text
Distillation
````

### PDF page 251 · printed page 226 · b28

````text
evaluation
````

### PDF page 251 · printed page 226 · b29

````text
Text generation
````

### PDF page 251 · printed page 226 · b30

````text
Self-refinement
````

### PDF page 251 · printed page 226 · b31

````text
This chapter follows up with a more detailed
treatment of reinforcement learning, analyzing
training results and suggesting improvements.
````

### PDF page 251 · printed page 226 · b32

````text
Figure 7.1  A model of the topics covered in this book. This chapter provides deeper coverage of the GRPO 
algorithm for reinforcement learning with verifiable rewards.
````

### PDF page 251 · printed page 226 · b33

````text
7.1	
Improving GRPO
````

### PDF page 251 · printed page 226 · b34

````text
We implemented GRPO (Group Relative Policy Optimization) in the previous chap­
ter; we’ll now revisit the training run and analyze it more thoroughly. We’ll also revisit 
the KL loss term that we omitted in the previous chapter and discuss some practical 
tips and algorithmic choices that become important in real training runs. These topics 
are summarized in the chapter overview in figure 7.2.
````

### PDF page 251 · printed page 226 · b35

````text
The examples in this chapter are based on actual experiments, but the results should 
be interpreted with care. To draw strong conclusions about the effect of individual set­
tings, each experiment would need to be repeated multiple times and the results aver­
aged, since randomness in sampling and optimization can lead to noticeable variation 
between runs. That said, the examples shown here are sufficient to illustrate the main 
ideas and the relevant tradeoffs.
````

### PDF page 251 · printed page 226 · b36

````text
NOTE  This chapter focuses on additional technical details and practical con­
siderations for using GRPO. If you find the content in this chapter too techni­
cal, you can move on, as the next chapter does not depend on it.
````

### PDF page 251 · printed page 226 · b37

````text
7.2	
Tracking GRPO performance metrics
````

### PDF page 251 · printed page 226 · b38

````text
In chapter 6, we ran a short GRPO training loop and briefly examined the results. For 
example, the output of a short run was structured as follows:
````

### PDF page 251 · printed page 226 · b39

````text
[Step 1/50] loss=-0.0000 reward_avg=0.000 avg_resp_len=5.5
[Step 2/50] loss=-0.0000 reward_avg=0.000 avg_resp_len=6.8
[Step 3/50] loss=0.3592 reward_avg=0.250 avg_resp_len=7.8
````

### PDF page 251 · printed page 226 · visual evidence

Page inventory records 0 embedded image placements and 36 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=251|View original page]]

### PDF page 252 · printed page 227 · b01

````text
	
227
Tracking GRPO performance metrics
````

### PDF page 252 · printed page 227 · b02

````text
[Step 4/50] loss=2.7401 reward_avg=0.250 avg_resp_len=56.5
[Step 5/50] loss=3.3214 reward_avg=0.500 avg_resp_len=251.2
# ...
````

### PDF page 252 · printed page 227 · b03

````text
Now, we’ll analyze the training results a bit more closely
and make several modifications to the GRPO training code.
````

### PDF page 252 · printed page 227 · b04

````text
Previously, we
implemented a basic
GRPO training pipeline.
````

### PDF page 252 · printed page 227 · b05

````text
1
2
````

### PDF page 252 · printed page 227 · b06

````text
Tracking more
advanced training
````

### PDF page 252 · printed page 227 · b07

````text
Reinforcement learning
````

### PDF page 252 · printed page 227 · b08

````text
Plotting and
analyzing basic
training metrics
````

### PDF page 252 · printed page 227 · b09

````text
metrics
````

### PDF page 252 · printed page 227 · b10

````text
with verifiable rewards
````

### PDF page 252 · printed page 227 · b11

````text
(RLVR)
````

### PDF page 252 · printed page 227 · b12

````text
3
4
````

### PDF page 252 · printed page 227 · b13

````text
Adding clipped
````

### PDF page 252 · printed page 227 · b14

````text
Adding a KL loss
````

### PDF page 252 · printed page 227 · b15

````text
policy ratios
````

### PDF page 252 · printed page 227 · b16

````text
term
````

### PDF page 252 · printed page 227 · b17

````text
Implementing a
````

### PDF page 252 · printed page 227 · b18

````text
GRPO training
````

### PDF page 252 · printed page 227 · b19

````text
loop
````

### PDF page 252 · printed page 227 · b20

````text
5
6
````

### PDF page 252 · printed page 227 · b21

````text
Additional GRPO
````

### PDF page 252 · printed page 227 · b22

````text
Adding a format
````

### PDF page 252 · printed page 227 · b23

````text
Loading and
evaluating the
````

### PDF page 252 · printed page 227 · b24

````text
tips and tricks
````

### PDF page 252 · printed page 227 · b25

````text
reward
````

### PDF page 252 · printed page 227 · b26

````text
trained model
````

### PDF page 252 · printed page 227 · b27

````text
Chapter 6: Intro to
RLVR and GRPO
````

### PDF page 252 · printed page 227 · b28

````text
This chapter:
Improving GRPO
````

### PDF page 252 · printed page 227 · b29

````text
Figure 7.2  A chapter overview showing the different topics covered in this chapter
````

### PDF page 252 · printed page 227 · b30

````text
Let’s pick up from this point and discuss which metrics to track when training with 
GRPO, and how they can help interpret and debug training behavior.
````

### PDF page 252 · printed page 227 · b31

````text
7.2.1	
Executing a GRPO training run
````

### PDF page 252 · printed page 227 · b32

````text
The code in chapter 6 was designed to strike a balance between implementing the 
complete GRPO pipeline and keeping the implementation compact enough to remain 
readable. For convenience, the book’s supplementary materials include an equivalent 
script that contains the same code and can be run from the terminal (more on this 
later): https://mng.bz/oZxN. 
````

### PDF page 252 · printed page 227 · b33

````text
For each GRPO improvement introduced in this chapter, we’ll use related reference 
scripts from the supplementary materials to avoid duplicating large code blocks in the 
text. The helper function in listing 7.1 will download the relevant scripts from the sup­
plementary materials and save them locally for you to use in this chapter. This will let 
````

### PDF page 252 · printed page 227 · visual evidence

Page inventory records 0 embedded image placements and 57 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=252|View original page]]

### PDF page 253 · printed page 228 · b01

````text
228
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 253 · printed page 228 · b02

````text
us avoid repeating long code passages and keep the focus on the main changes in the 
GRPO implementations.
````

### PDF page 253 · printed page 228 · b03

````text
Listing 7.1  Helper function to download supplementary materials
````

### PDF page 253 · printed page 228 · b04

````text
Base URL
````

### PDF page 253 · printed page 228 · b05

````text
Use the URL filename as 
default output file name.
````

### PDF page 253 · printed page 228 · b06

````text
Skip the download if the 
file already exists locally.
````

### PDF page 253 · printed page 228 · b07

````text
Download 
the file.
````

### PDF page 253 · printed page 228 · b08

````text
from pathlib import Path
import requests
 
def download_from_github(rel_path, out=None):
    github_raw_base = (  
        "https://raw.githubusercontent.com/rasbt/"
        "reasoning-from-scratch/refs/heads/main/"
    )
 
    rel_path = Path(rel_path)
    
    out = Path(out) if out is not None else Path(rel_path.name)
 
    if out.exists():  
        size_kb = out.stat().st_size / 1e3
        print(f"{out}: {size_kb:.1f} KB (cached)")
        return out
 
    
    r = requests.get(github_raw_base + rel_path.as_posix())
    r.raise_for_status()
 
    out.write_bytes(r.content)
    size_kb = out.stat().st_size / 1e3
    print(f"{out}: {size_kb:.1f} KB")
````

### PDF page 253 · printed page 228 · b09

````text
Using the preceding helper function, you can download the script with the GRPO 
training code from chapter 6 as follows:
````

### PDF page 253 · printed page 228 · b10

````text
download_from_github(
    "ch06/02_rlvr_grpo_scripts_intro/rlvr_grpo_original_no_kl.py"
)
````

### PDF page 253 · printed page 228 · b11

````text
You should see the following output: rlvr_grpo_original_no_kl.py: 13.4 KB. If the 
downloaded file is much smaller than the size listed here, the download may not have 
completed correctly. In that case, double-check the URLs and see the troubleshooting 
guide for additional suggestions: https://github.com/rasbt/reasoning-from-scratch/
blob/main/troubleshooting.md. The resulting script can be run from a terminal as 
shown in figure 7.3.
````

### PDF page 253 · printed page 228 · b12

````text
It’s also possible to run the training script from a code cell in a Jupyter Notebook by 
prepending “!”, that is, !uv run rlvr_grpo_original_no_kl.py.
````

### PDF page 253 · printed page 228 · b13

````text
If you are not a uv user, replace the uv run shown in figure 7.3 with python, as follows:
````

### PDF page 253 · printed page 228 · b14

````text
python rlvr_grpo_original_no_kl.py \
--steps 500 \
--max_new_tokens 1024
````

### PDF page 253 · printed page 228 · visual evidence

Page inventory records 0 embedded image placements and 9 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=253|View original page]]

### PDF page 254 · printed page 229 · b01

````text
	
229
Tracking GRPO performance metrics
````

### PDF page 254 · printed page 229 · b02

````text
Figure 7.3  Output from a GRPO training run in a terminal, showing several training statistics, such as loss, 
average reward, tokens/sec throughput, and average response length
````

### PDF page 254 · printed page 229 · b03

````text
TIP  You can add --show_eta to the preceding code execution command to 
show an estimate of the script’s total runtime on your machine.
````

### PDF page 254 · printed page 229 · b04

````text
If you prefer not to run the training code yourself, which is reasonable given its com­
putational cost, the supplementary materials provide log files from this run. You can 
download them as follows:
````

### PDF page 254 · printed page 229 · b05

````text
download_from_github(
    "ch07/02_logs/ch06_rlvr_grpo_original_no_kl_metrics.txt"
)
download_from_github(
    "ch07/02_logs/ch06_rlvr_grpo_original_no_kl_metrics.csv"
)
````

### PDF page 254 · printed page 229 · b06

````text
The first file, ending in .txt, is the plain output file that shows output statistics similar 
to those in figure 7.3. The second file, ending in .csv, is a comma-separated values file 
that provides more structure for this information, making it easier to extract and plot 
the data for further analysis.
````

### PDF page 254 · printed page 229 · b07

````text
7.2.2	
Inspecting the GRPO training run
````

### PDF page 254 · printed page 229 · b08

````text
To inspect the training run, we can plot the results from the log files using Matplotlib. 
We’ll define a plotting function that we’ll use throughout this chapter.
````

### PDF page 254 · printed page 229 · visual evidence

Page inventory records 1 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=254|View original page]]

### PDF page 255 · printed page 230 · b01

````text
230
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 255 · printed page 230 · b02

````text
Listing 7.2  Plotting function to visualize training results from log files
````

### PDF page 255 · printed page 230 · b03

````text
Smooth the 
noisy training 
signal to reveal 
longer-term 
trends during 
training.
````

### PDF page 255 · printed page 230 · b04

````text
Open and read the CSV log file.
````

### PDF page 255 · printed page 230 · b05

````text
Use the training step as the 
shared x-axis across all metrics.
````

### PDF page 255 · printed page 230 · b06

````text
Create a fixed grid so loss, 
rewards, response length, etc., 
````

### PDF page 255 · printed page 230 · b07

````text
can be shown side by side.
````

### PDF page 255 · printed page 230 · b08

````text
Skip metrics that are not present.
````

### PDF page 255 · printed page 230 · b09

````text
Evaluation accuracy as a 
barplot because we don’t 
have data for each step
````

### PDF page 255 · printed page 230 · b10

````text
import csv
import matplotlib.pyplot as plt
 
 
def moving_average(values, window_fraction=0.25):
    
    window_size = max(1, int(window_fraction * len(values)))
    smoothed = []
 
    for i in range(len(values)):
        start_idx = max(0, i - window_size + 1)
        window_mean = sum(values[start_idx : i + 1]) / (i - start_idx + 1)
        smoothed.append(window_mean)
 
    return smoothed
 
 
def plot_grpo_metrics(csv_path, columns, save_as=None):
    data = {name: {"steps": [], "values": []} for name in columns}
 
    with Path(csv_path).open(newline="") as f: 
        reader = csv.DictReader(f)
        for row in reader:
            if not row or not row.get("step"):
                continue
            
            step = int(row["step"])  
 
            for name in columns:
                value_str = row.get(name)
                if value_str:
                    data[name]["steps"].append(step)
                    data[name]["values"].append(float(value_str))
 
    
    fig, axes = plt.subplots(2, 2, sharex=True, figsize=(6, 4))
    axes = axes.ravel()
 
    for i, name in enumerate(columns):
        steps = data[name]["steps"]
        values = data[name]["values"]
 
        if not values: 
            fig.delaxes(axes[i])
            continue
 
        if name == "eval_acc":  
            axes[i].bar(steps, values, width=20)
        else:
            axes[i].plot(steps, values, alpha=0.4)
            axes[i].plot(steps, moving_average(values))
 
        axes[i].set_ylabel(name)
 
````

### PDF page 255 · printed page 230 · visual evidence

Page inventory records 0 embedded image placements and 13 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=255|View original page]]

### PDF page 256 · printed page 231 · b01

````text
	
231
Tracking GRPO performance metrics
````

### PDF page 256 · printed page 231 · b02

````text
    for j in (2, 3):
        if axes[j] in fig.axes:
            axes[j].set_xlabel("Step")
 
    plt.tight_layout()
    if save_as is not None:
        plt.savefig(save_as)
    plt.show()
````

### PDF page 256 · printed page 231 · b03

````text
The .csv file we downloaded has multiple columns. Using the plot_grpo_metrics func­
tion we defined in listing 7.2, we can plot the loss, average reward, average response 
length, and evaluation accuracy:
````

### PDF page 256 · printed page 231 · b04

````text
plot_grpo_metrics(
    "ch06_rlvr_grpo_original_no_kl_metrics.csv",
    columns=["loss", "reward_avg", "avg_response_len", "eval_acc"]
)
````

### PDF page 256 · printed page 231 · b05

````text
The resulting plot is shown in figure 7.4.
````

### PDF page 256 · printed page 231 · b06

````text
The orange line shows 
a moving average.
````

### PDF page 256 · printed page 231 · b07

````text
An increasing number
of spikes in later steps
````

### PDF page 256 · printed page 231 · b08

````text
Average response length increases
and then starts to decrease.
````

### PDF page 256 · printed page 231 · b09

````text
Figure 7.4  The four metrics tracked during the GRPO training run (loss, average reward, average 
response length, and evaluation accuracy). The orange centerline represents a moving average 
over the last 25% of values, which helps reveal overall trends in the otherwise noisy training signals. 
The evaluation accuracy is shown as a bar plot since it is computed only every 50 steps rather 
than at each step.
````

### PDF page 256 · printed page 231 · visual evidence

Page inventory records 0 embedded image placements and 238 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=256|View original page]]

### PDF page 257 · printed page 232 · b01

````text
232
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 257 · printed page 232 · b02

````text
A few general observations stand out in the plots shown in figure 7.4. The average 
response length should initially increase, ideally, along with an improvement in accu­
racy, which is largely what we see here, although there is a noticeable decline later 
in the run, just before step 400. Compared to LLM pretraining, which is outside the 
scope of this book and is covered in more detail in my previous book, Build A Large 
Language Model (From Scratch), the loss value itself is less informative and mainly serves 
as a sanity check. Overall, the loss should remain relatively stable. Some fluctuations 
are expected, but the larger spikes that appear halfway through the run are somewhat 
concerning.
````

### PDF page 257 · printed page 232 · b03

````text
The average reward should also increase over time. In principle, an average reward of 
1.00 means that all sampled responses are correct, which is desirable, but it also means 
that the training signal has disappeared. At that point, further training is unlikely to be 
useful, and stopping early can save us time and resources.
````

### PDF page 257 · printed page 232 · b04

````text
Finally, performance on the external target task, here measured by MATH-500 accu­
racy, should improve. In this run, accuracy increases at first but then begins to decline, 
which points to problems and instabilities in the training process.
````

### PDF page 257 · printed page 232 · b05

````text
In summary, the training run shows fast gains early on, followed by diminishing 
returns after approximately 50 steps. One likely reason is that the underlying algorithm 
is not particularly stable over longer runs. Another possible explanation is that later 
training examples are more difficult, but this would not account for the decline in eval­
uation accuracy, which is computed from the same 500 MATH-500 test samples every 50 
steps.
````

### PDF page 257 · printed page 232 · b06

````text
Note that the main goal of this section has been to introduce, analyze, and discuss 
various training metrics. We have focused on some basic ones, and in the next section 
we’ll extend this list and look at additional metrics that are commonly tracked during 
GRPO training.
````

### PDF page 257 · printed page 232 · b07

````text
Calculating evaluation accuracy
````

### PDF page 257 · printed page 232 · b08

````text
Evaluation accuracy (eval_acc), here measured on the MATH-500 benchmark, is 
not tracked by default during training. It can be computed periodically by adding the 
setting --eval_on_checkpoint 500 when running the training script, but this is not 
recommended because it significantly slows down training. Alternatively, it can be 
calculated separately after training using the evaluate_math500.py script introduced 
in chapter 3:
````

### PDF page 257 · printed page 232 · b09

````text
download_from_github(
    "ch03/02_math500-verifier-scripts/evaluate_math500.py"
)
````

### PDF page 257 · printed page 232 · b10

````text
The evaluation can then be run as follows for a given checkpoint:
````

### PDF page 257 · printed page 232 · b11

````text
uv run evaluate_math500.py \
  --dataset_size 500 \
````

### PDF page 257 · printed page 232 · visual evidence

Page inventory records 0 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=257|View original page]]

### PDF page 258 · printed page 233 · b01

````text
	
233
Tracking more advanced GRPO performance metrics
````

### PDF page 258 · printed page 233 · b02

````text
  --checkpoint_path \
    "checkpoints/rlvr_grpo_original_no_kl/\
qwen3-0.6B-rlvr-grpo-step00050.pth"
````

### PDF page 258 · printed page 233 · b03

````text
In this run, evaluation accuracy is included in the log file. (If you are not a uv user, 
replace uv run with python.)
````

### PDF page 258 · printed page 233 · b04

````text
7.3	
Tracking more advanced GRPO performance metrics
````

### PDF page 258 · printed page 233 · b05

````text
Beyond the small set of basic metrics for monitoring GRPO training runs, several 
additional metrics can help in understanding the training dynamics, as illustrated in 
figure 7.5.
````

### PDF page 258 · printed page 233 · b06

````text
Next, we analyze additional training metrics.
````

### PDF page 258 · printed page 233 · b07

````text
1
2
````

### PDF page 258 · printed page 233 · b08

````text
Tracking more
advanced training
````

### PDF page 258 · printed page 233 · b09

````text
Reinforcement learning
````

### PDF page 258 · printed page 233 · b10

````text
Plotting and
analyzing basic
training metrics
````

### PDF page 258 · printed page 233 · b11

````text
metrics
````

### PDF page 258 · printed page 233 · b12

````text
with verifiable rewards
````

### PDF page 258 · printed page 233 · b13

````text
(RLVR)
````

### PDF page 258 · printed page 233 · b14

````text
3
4
````

### PDF page 258 · printed page 233 · b15

````text
Adding clipped
````

### PDF page 258 · printed page 233 · b16

````text
Adding a KL loss
````

### PDF page 258 · printed page 233 · b17

````text
policy ratios
````

### PDF page 258 · printed page 233 · b18

````text
term
````

### PDF page 258 · printed page 233 · b19

````text
Implementing a
````

### PDF page 258 · printed page 233 · b20

````text
GRPO training
````

### PDF page 258 · printed page 233 · b21

````text
loop
````

### PDF page 258 · printed page 233 · b22

````text
5
6
````

### PDF page 258 · printed page 233 · b23

````text
Additional GRPO
````

### PDF page 258 · printed page 233 · b24

````text
Adding a format
````

### PDF page 258 · printed page 233 · b25

````text
Loading and
evaluating the
````

### PDF page 258 · printed page 233 · b26

````text
tips and tricks
````

### PDF page 258 · printed page 233 · b27

````text
reward
````

### PDF page 258 · printed page 233 · b28

````text
trained model
````

### PDF page 258 · printed page 233 · b29

````text
Chapter 6: Intro to
RLVR and GRPO
````

### PDF page 258 · printed page 233 · b30

````text
This chapter:
Improving GRPO
````

### PDF page 258 · printed page 233 · b31

````text
Figure 7.5  We have analyzed basic GRPO training metrics; we’ll now add more advanced metrics to 
analyze the training run.
````

### PDF page 258 · printed page 233 · b32

````text
Two examples of the more advanced metrics mentioned in figure 7.5 are the rollout 
advantages already computed in the compute_grpo_loss function in chapter 6 and the 
entropy of the generated sequences.
````

### PDF page 258 · printed page 233 · visual evidence

Page inventory records 0 embedded image placements and 61 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=258|View original page]]

### PDF page 259 · printed page 234 · b01

````text
234
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 259 · printed page 234 · b02

````text
7.3.1	
Advantage tracking
````

### PDF page 259 · printed page 234 · b03

````text
As part of the GRPO algorithm, we compute so-called advantages, as discussed in chap­
ter 6 and shown in figure 7.6. Beyond their role in the loss computation, these values 
are useful for analyzing and understanding training dynamics.
````

### PDF page 259 · printed page 234 · b04

````text
Prompt
````

### PDF page 259 · printed page 234 · b05

````text
“Half the value of 3x - 9
````

### PDF page 259 · printed page 234 · b06

````text
1
````

### PDF page 259 · printed page 234 · b07

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 259 · printed page 234 · b08

````text
Previously, we computed the
advantages from the rewards.
````

### PDF page 259 · printed page 234 · b09

````text
result in \boxed{}”
````

### PDF page 259 · printed page 234 · b10

````text
LLM to train
````

### PDF page 259 · printed page 234 · b11

````text
2
3
4
````

### PDF page 259 · printed page 234 · b12

````text
4
````

### PDF page 259 · printed page 234 · b13

````text
Logprobs
````

### PDF page 259 · printed page 234 · b14

````text
Advantages
````

### PDF page 259 · printed page 234 · b15

````text
Rewards
````

### PDF page 259 · printed page 234 · b16

````text
-7.9243
````

### PDF page 259 · printed page 234 · b17

````text
“\boxed{83}”
````

### PDF page 259 · printed page 234 · b18

````text
0.8659
````

### PDF page 259 · printed page 234 · b19

````text
1.0
````

### PDF page 259 · printed page 234 · b20

````text
0.8659
````

### PDF page 259 · printed page 234 · b21

````text
1.0
````

### PDF page 259 · printed page 234 · b22

````text
-20.1546
````

### PDF page 259 · printed page 234 · b23

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 259 · printed page 234 · b24

````text
“…The final answer
````

### PDF page 259 · printed page 234 · b25

````text
-0.8659
````

### PDF page 259 · printed page 234 · b26

````text
0.0
````

### PDF page 259 · printed page 234 · b27

````text
-16.6130
````

### PDF page 259 · printed page 234 · b28

````text
is 83”
````

### PDF page 259 · printed page 234 · b29

````text
-0.8659
````

### PDF page 259 · printed page 234 · b30

````text
0.0
````

### PDF page 259 · printed page 234 · b31

````text
-23.3677
````

### PDF page 259 · printed page 234 · b32

````text
“…We get
\boxed{38}”
````

### PDF page 259 · printed page 234 · b33

````text
Rollouts
````

### PDF page 259 · printed page 234 · b34

````text
6
````

### PDF page 259 · printed page 234 · b35

````text
-2.5764
````

### PDF page 259 · printed page 234 · b36

````text
Policy gradient loss
````

### PDF page 259 · printed page 234 · b37

````text
5
````

### PDF page 259 · printed page 234 · b38

````text
Figure 7.6  GRPO overview from chapter 6. The advantages are shown in step 3.
````

### PDF page 259 · printed page 234 · b39

````text
In particular, we compute two summary statistics derived from the advantages shown in 
figure 7.6, namely, their average value (the sample mean) and their standard deviation.
````

### PDF page 259 · printed page 234 · b40

````text
Listing 7.3  Computing advantage statistics
````

### PDF page 259 · printed page 234 · b41

````text
import torch
 
def compute_advantage_stats(rewards_list):
    
````

### PDF page 259 · printed page 234 · visual evidence

Page inventory records 0 embedded image placements and 66 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=259|View original page]]

### PDF page 260 · printed page 235 · b01

````text
	
235
Tracking more advanced GRPO performance metrics
````

### PDF page 260 · printed page 235 · b02

````text
The rewards and advantages 
````

### PDF page 260 · printed page 235 · b03

````text
below are what we already 
````

### PDF page 260 · printed page 235 · b04

````text
compute in GRPO.
````

### PDF page 260 · printed page 235 · b05

````text
    rewards = torch.tensor(rewards_list)
    advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-4)
 
    
    adv_avg = advantages.mean().item()
    adv_std = advantages.std().item()
 
    return advantages, adv_avg, adv_std
````

### PDF page 260 · printed page 235 · b06

````text
Now, we also compute the average 
(mean) and standard deviation (std).
````

### PDF page 260 · printed page 235 · b07

````text
As a simple illustration, consider a small sample of four reward values, similar to those 
shown in figure 7.6:
````

### PDF page 260 · printed page 235 · b08

````text
adv, adv_avg, adv_std = compute_advantage_stats([1., 1., 0., 0.])
print(f"Advantages: {adv}")
print(f"Advantage mean = {adv_avg:.4f}, std = {adv_std:.4f}")
````

### PDF page 260 · printed page 235 · b09

````text
The output is as follows:
````

### PDF page 260 · printed page 235 · b10

````text
Advantages: tensor([ 0.8659,  0.8659, -0.8659, -0.8659])
Advantage mean = 0.0000, std = 0.9998
````

### PDF page 260 · printed page 235 · b11

````text
Because of how advantages are computed in GRPO, their mean is always zero. In prac­
tice, this makes the mean mostly a sanity check that the implementation behaves as 
expected.
````

### PDF page 260 · printed page 235 · b12

````text
The standard deviation is more informative. Values close to 1 indicate a well-scaled 
gradient signal and are usually associated with stable updates. Very small values point 
to a vanishing learning signal, which often happens when rewards collapse. Very large 
values indicate overly spiky updates that can destabilize training.
````

### PDF page 260 · printed page 235 · b13

````text
An extreme case occurs when all rewards in the sampled group are identical. In that 
case, the normalized advantages are also identical, with a standard deviation of zero. As 
a result, the policy gradient update becomes zero, and no model weight update occurs. 
In other words, the model fails to learn from these cases. For example, consider the 
following scenario:
````

### PDF page 260 · printed page 235 · b14

````text
adv, adv_avg, adv_std = compute_advantage_stats([0., 0., 0., 0.])
print(f"Advantages: {adv}")
print(f"Advantage mean = {adv_avg:.4f}, std = {adv_std:.4f}")
````

### PDF page 260 · printed page 235 · b15

````text
which prints the following outputs:
````

### PDF page 260 · printed page 235 · b16

````text
Advantages: tensor([0., 0., 0., 0.])
Advantage mean = 0.0000, std = 0.0000
````

### PDF page 260 · printed page 235 · b17

````text
The outputs are similar if we replace the all-zero rewards in compute_advantage_
````

### PDF page 260 · printed page 235 · b18

````text
stats([0., 0., 0., 0.]) with all-one rewards in compute_advantage_stats([1., 1., 
````

### PDF page 260 · printed page 235 · b19

````text
1., 1.]).
````

### PDF page 260 · printed page 235 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=260|View original page]]

### PDF page 261 · printed page 236 · b01

````text
236
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 261 · printed page 236 · b02

````text
In practice, it is best to consider the advantage statistics together with the average 
reward. As mentioned earlier, an average reward of 1.0 is actually a desirable outcome, 
even though it means that the training signal has disappeared, because the model is 
answering everything correctly. At this point, it usually makes sense to stop training or 
to switch to more challenging examples.
````

### PDF page 261 · printed page 236 · b03

````text
7.3.2	
Entropy tracking
````

### PDF page 261 · printed page 236 · b04

````text
Before we track and analyze the advantage statistics introduced in the previous section, 
let’s introduce another metric, entropy.
````

### PDF page 261 · printed page 236 · b05

````text
Entropy measures how uncertain the model is when generating the next token. High 
entropy means the probabilities are spread across many possible tokens, which encourages 
exploration. Low entropy means most of the probability is concentrated on a single token, 
which makes the model increasingly deterministic. Low entropy can also signal training 
collapse, where the model stops exploring and keeps producing the same outputs.
````

### PDF page 261 · printed page 236 · b06

````text
Before computing entropy, let’s briefly revisit how we calculated log-probability val­
ues (logprobs) in chapter 5, as summarized in figure 7.7.
````

### PDF page 261 · printed page 236 · b07

````text
The largest probability
corresponds to the
largest log probability.
````

### PDF page 261 · printed page 236 · b08

````text
We can get log probabilities from logits via
torch.log(torch.softmax(logits) or
torch.log_softmax(logits) directly.
````

### PDF page 261 · printed page 236 · b09

````text
Logits corresponding to
the next token, generated
by the model
````

### PDF page 261 · printed page 236 · b10

````text
The largest logit
corresponds to
the largest
probability.
````

### PDF page 261 · printed page 236 · b11

````text
2. Get scores for
   next token
````

### PDF page 261 · printed page 236 · b12

````text
LLM
````

### PDF page 261 · printed page 236 · b13

````text
-0.7109
````

### PDF page 261 · printed page 236 · b14

````text
1. Convert input text
   into token IDs and
   pass them to
   the LLM
````

### PDF page 261 · printed page 236 · b15

````text
“This is the prompt”
````

### PDF page 261 · printed page 236 · b16

````text
3. Select token ID
    with highest score
````

### PDF page 261 · printed page 236 · b17

````text
Token ID 5
````

### PDF page 261 · printed page 236 · b18

````text
“this”
````

### PDF page 261 · printed page 236 · b19

````text
“This is the prompt this is the LLM response”
````

### PDF page 261 · printed page 236 · b20

````text
One generated answer step
````

### PDF page 261 · printed page 236 · b21

````text
4. Use vocabulary mapping to
    convert token ID back into
    token string
````

### PDF page 261 · printed page 236 · b22

````text
Figure 7.7  Log probability (logprob) computation of a single token ("this") in the LLM’s generated answer. The 
LLM returns the logits of the token, which are then converted to softmax probability values via torch.softmax() 
or logprob values via torch.log_softmax().
````

### PDF page 261 · printed page 236 · visual evidence

Page inventory records 0 embedded image placements and 674 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=261|View original page]]

### PDF page 262 · printed page 237 · b01

````text
	
237
Tracking more advanced GRPO performance metrics
````

### PDF page 262 · printed page 237 · b02

````text
In figure 7.7, instead of using real logits generated by prompting the base model, we 
use example logits assuming a vocabulary size of 7 (otherwise, with the original 151,000 
token vocabulary, it would be impossible to visualize this concept in a plot):
````

### PDF page 262 · printed page 237 · b03

````text
logits = torch.tensor([
    0.6667, -2.0000,  1.3333, -0.0000, -0.6667,  2.0000, -1.3333
])
````

### PDF page 262 · printed page 237 · b04

````text
The following code implements the calculation shown in figure 7.7:
````

### PDF page 262 · printed page 237 · b05

````text
logprobs = torch.log_softmax(logits, dim=-1)
print("All token logprobs:", logprobs)
 
selected_token = torch.argmax(logprobs)
selected = logprobs[selected_token]
print("Selected token ID:", selected_token)
print("Selected token logprob:", selected)
````

### PDF page 262 · printed page 237 · b06

````text
These are the outputs:
````

### PDF page 262 · printed page 237 · b07

````text
All token logprobs: tensor([-2.0442, -4.7109, -1.3776, 
-2.7109, -3.3776, -0.7109, -4.0442])
Selected token ID: tensor(5)
Selected token logprob: tensor(-0.7109)
````

### PDF page 262 · printed page 237 · b08

````text
In short, torch.log_softmax() computes all logprobs, torch.argmax() returns the 
index (token ID) of the largest logprob (here, 5), and logprobs[selected_token] 
returns the logprob value of that token ID (–0.7109).
````

### PDF page 262 · printed page 237 · b09

````text
Entropy is closely related to the logprobs. We compute it by multiplying each prob­
ability by its logprobs and then summing these products, as illustrated in figure 7.8. In 
principle, we could also track simpler quantities than entropy during training, such as 
the sum of probabilities or logprobs, but entropy is a widely used and easy-to-interpret 
measure of uncertainty in a probability distribution.
````

### PDF page 262 · printed page 237 · b10

````text
Figure 7.8 shows an entropy of 1.37. As a rough rule of thumb,
````

### PDF page 262 · printed page 237 · b11

````text
¡ Very low entropy (≈ 0–0.5) means that one token dominates the distribution. 
````

### PDF page 262 · printed page 237 · b12

````text
The model is highly confident and behaves almost deterministically.
````

### PDF page 262 · printed page 237 · b13

````text
¡ Moderate entropy (≈ 1–2) means the probabilities are shared across a reasonably 
````

### PDF page 262 · printed page 237 · b14

````text
small set of tokens, which is typical during stable training.
````

### PDF page 262 · printed page 237 · b15

````text
¡ High entropy (approaching [log × vocabulary size]; here, log(7) = 1.9459) means 
````

### PDF page 262 · printed page 237 · b16

````text
the probabilities are spread across many tokens. In this case, the model is highly 
uncertain and behaves almost randomly.
````

### PDF page 262 · printed page 237 · b17

````text
In code, we can calculate entropy as follows.
````

### PDF page 262 · printed page 237 · b18

````text
Listing 7.4  Calculating entropy
````

### PDF page 262 · printed page 237 · b19

````text
probs = torch.softmax(logits, dim=-1)
logprobs = torch.log_softmax(logits, dim=-1)
````

### PDF page 262 · printed page 237 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=262|View original page]]

### PDF page 263 · printed page 238 · b01

````text
238
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 263 · printed page 238 · b02

````text
entropy = torch.sum(-(probs * logprobs))
 
print("Probs:", probs)
print("Entropy:", entropy)
````

### PDF page 263 · printed page 238 · b03

````text
Logits for one generated token (one step)
````

### PDF page 263 · printed page 238 · b04

````text
Elementwise-multiply both the probabilities
p and log probabilities log(p).
````

### PDF page 263 · printed page 238 · b05

````text
The entropy is
calculated as the sum
over the entropy terms.
````

### PDF page 263 · printed page 238 · b06

````text
1.37
````

### PDF page 263 · printed page 238 · b07

````text
Entropy
````

### PDF page 263 · printed page 238 · b08

````text
Figure 7.8  The entropy term is calculated by multiplying the token probabilities by the token logprobs.
````

### PDF page 263 · printed page 238 · b09

````text
These are the resulting outputs:
````

### PDF page 263 · printed page 238 · b10

````text
Probs: tensor([0.1295, 0.0090, 0.2522, 0.0665, 0.0341, 0.4912, 0.0175])
Entropy: tensor(1.3700)
````

### PDF page 263 · printed page 238 · b11

````text
As mentioned earlier, entropy quantifies how spread out the model’s probability distri­
bution is over the vocabulary. In this specific example, the entropy of 1.37 indicates a 
````

### PDF page 263 · printed page 238 · visual evidence

Page inventory records 0 embedded image placements and 902 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=263|View original page]]

### PDF page 264 · printed page 239 · b01

````text
	
239
Tracking more advanced GRPO performance metrics
````

### PDF page 264 · printed page 239 · b02

````text
moderate level of uncertainty. One token (with probability 0.4912) clearly dominates, 
but other tokens still have meaningful probabilities.
````

### PDF page 264 · printed page 239 · b03

````text
In listing 7.4, we compute the probs and logprobs separately using torch.softmax() 
and torch.log_softmax(), respectively. The torch.log_softmax() function combines 
two separate function calls: torch.log(torch.softmax()). The torch.exp() function is 
the inverse of torch.log(). This means that if we only had the logprobs, we could still 
calculate the probs by applying torch.exp(logprobs), as follows:
````

### PDF page 264 · printed page 239 · b04

````text
print("Probs:", torch.exp(logprobs))
````

### PDF page 264 · printed page 239 · b05

````text
This outputs the same probs values as before:
````

### PDF page 264 · printed page 239 · b06

````text
Probs: tensor([0.1295, 0.0090, 0.2522, 0.0665, 0.0341, 0.4912, 0.0175])
````

### PDF page 264 · printed page 239 · b07

````text
Building on this idea, we can extend the sequence_logprob function from the previous 
chapter to a sequence_logprob_and_entropy function that returns both the logprobs 
and the entropy.
````

### PDF page 264 · printed page 239 · b08

````text
Listing 7.5  Calculating sequence logprob and average entropy
````

### PDF page 264 · printed page 239 · b09

````text
Code below is identical to the 
sequence_logprob code in chapter 5.
Logprob of the generated answer 
tokens (sum over answer steps)
````

### PDF page 264 · printed page 239 · b10

````text
Below is the 
new code that 
calculates the 
entropy.
````

### PDF page 264 · printed page 239 · b11

````text
def sequence_logprob_and_entropy(model, token_ids, prompt_len):
    
    logits = model(token_ids.unsqueeze(0)).squeeze(0).float() 
    logprobs = torch.log_softmax(logits, dim=-1)  
 
    targets = token_ids[1:]      
    selected = logprobs[:-1].gather(1, targets.unsqueeze(-1)).squeeze(-1)
   
    selected_answer_logprobs = selected[prompt_len - 1:]  
    logp_all_steps = torch.sum(selected_answer_logprobs)  
 
    all_answer_logprobs = logprobs[:-1][prompt_len - 1:] 
    if all_answer_logprobs.numel() == 0:   
        entropy_all_steps = logp_all_steps.new_tensor(0.0) 
    else: 
        all_answer_probs = torch.exp(all_answer_logprobs)  
        plogp = all_answer_probs * all_answer_logprobs  
        step_entropy = -torch.sum(plogp, dim=-1) 
        entropy_all_steps = torch.mean(step_entropy) 
 
    return logp_all_steps, entropy_all_steps 
````

### PDF page 264 · printed page 239 · b12

````text
Average over all answer steps 
````

### PDF page 264 · printed page 239 · b13

````text
Convert logprob 
to prob.
````

### PDF page 264 · printed page 239 · b14

````text
to calculate average entropy 
````

### PDF page 264 · printed page 239 · b15

````text
Calculate entropy for single tokens 
(generation steps) by summing over 
all plogp values  in the vocabulary.
````

### PDF page 264 · printed page 239 · b16

````text
for a given LLM answer.
````

### PDF page 264 · printed page 239 · b17

````text
A safeguard that is triggered if the 
model immediately returns EOS token
````

### PDF page 264 · printed page 239 · b18

````text
Calculate 
elementwise 
p * log p.
````

### PDF page 264 · printed page 239 · visual evidence

Page inventory records 0 embedded image placements and 16 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=264|View original page]]

### PDF page 265 · printed page 240 · b01

````text
240
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 265 · printed page 240 · b02

````text
To compute and track entropy during training, we can use this sequence_logprob_and_
````

### PDF page 265 · printed page 240 · b03

````text
entropy function inside compute_grpo_loss in place of the sequence_logprob function.
````

### PDF page 265 · printed page 240 · b04

````text
Note that figure 7.8 illustrated the entropy computation for a single token in the 
rollout (step_entropy), whereas sequence_logprob_and_entropy returns the aver­
age entropy across all answer tokens; that is, entropy_all_steps = torch.mean(step_
````

### PDF page 265 · printed page 240 · b05

````text
entropy). For the answer "this is the LLM response", the step entropy refers to the 
entropy at a single token position (for instance, at "this"), while the average entropy is 
the mean across all answer tokens in "this is the LLM response".
````

### PDF page 265 · printed page 240 · b06

````text
With this modified sequence_logprob_and_entropy function, we can now use entropy 
as a diagnostic for the model’s generation behavior during training. By tracking the 
average entropy of the generated answer tokens, we can monitor whether the model 
behaves randomly (high entropy), remains exploratory (moderate entropy), or 
becomes overly confident and deterministic (low entropy).
````

### PDF page 265 · printed page 240 · b07

````text
In particular, we expect entropy to gradually decrease as the model becomes more 
confident. A sudden collapse to very low entropy can be a warning sign of unstable 
training.
````

### PDF page 265 · printed page 240 · b08

````text
7.3.3	
Plotting additional GRPO metrics
````

### PDF page 265 · printed page 240 · b09

````text
Let’s build on the earlier computation of advantage statistics and entropy by analyz­
ing these quantities in a concrete training run. To do this, we could update compute_
````

### PDF page 265 · printed page 240 · b10

````text
grpo_loss to use sequence_logprob_and_entropy and then print and log the entropy in 
````

### PDF page 265 · printed page 240 · b11

````text
train_rlvr_grpo, which calls compute_grpo_loss internally. To avoid duplicating a long 
code listing here, the full modified version is provided in the book’s supplementary 
materials. You can download it as follows:
````

### PDF page 265 · printed page 240 · b12

````text
download_from_github(
    "ch07/03_rlvr_grpo_scripts_advanced/7_3_plus_tracking.py"
)
````

### PDF page 265 · printed page 240 · b13

````text
This code can be run in the same way as the training script we used earlier:
````

### PDF page 265 · printed page 240 · b14

````text
uv run 7_3_plus_tracking.py \
    --steps 500  \
    --max_new_tokens 1024
````

### PDF page 265 · printed page 240 · b15

````text
Since training takes a long time, you can download the resulting CSV log file and plot 
the new advantage statistics and entropy as follows:
````

### PDF page 265 · printed page 240 · b16

````text
download_from_github(
    "ch07/02_logs/7_3_plus_tracking_metrics.csv"
)
plot_grpo_metrics(
    "7_3_plus_tracking_metrics.csv",
    columns=["reward_avg", "adv_avg", "adv_std", "entropy_avg"]
)
````

### PDF page 266 · printed page 241 · b01

````text
	
241
Tracking more advanced GRPO performance metrics
````

### PDF page 266 · printed page 241 · b02

````text
We already looked at the average reward, but it’s included here again for comparison. 
The resulting plots are shown in figure 7.9. Here, moderate entropy should still be 
understood as exploratory behavior, just less random than the later high-entropy regime.
````

### PDF page 266 · printed page 241 · b03

````text
After an initial phase of moderate
entropy, the model becomes much
more random and higher entropy.
````

### PDF page 266 · printed page 241 · b04

````text
The nonzero advantage standard
deviation indicates that there is a
good training signal throughout the
training run.
````

### PDF page 266 · printed page 241 · b05

````text
Figure 7.9  Visualizing advantage statistics and entropy tracked during the GRPO training run (next to 
the average reward tracked previously)
````

### PDF page 266 · printed page 241 · b06

````text
Let’s begin by analyzing the advantage shown in figure 7.9. As expected with GRPO-
style normalization, the average advantage stays at zero throughout training. Since 
advantages are computed relative to the group mean, they sum to zero by design. As 
mentioned earlier, this metric mainly serves as a sanity check. If the advantage averages 
were to drift away from zero, that would point to a bug or a normalization issue.
````

### PDF page 266 · printed page 241 · b07

````text
The standard deviation of the advantages is more informative. Early in training, we 
see relatively high variance, which indicates that the model is producing rollouts with a 
wide range of quality. Over time, the advantage standard deviation gradually decreases 
and stabilizes, which means that the rollouts become more similar in quality. The key 
point is that as long as the advantage standard deviation remains nonzero and reason­
ably stable (meaning the value doesn’t vary much), there is still a usable learning signal, 
and training is still happening.
````

### PDF page 266 · printed page 241 · b08

````text
Next, let’s look at the entropy. Early in training, the entropy is relatively low and fairly 
flat, which indicates that the model behaves in a largely deterministic way. Increasing 
````

### PDF page 266 · printed page 241 · visual evidence

Page inventory records 0 embedded image placements and 257 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=266|View original page]]

### PDF page 267 · printed page 242 · b01

````text
242
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 267 · printed page 242 · b02

````text
the sampling temperature would lead to more diverse rollouts, although it does not 
change the underlying entropy of the model itself.
````

### PDF page 267 · printed page 242 · b03

````text
Later in training, after roughly step 200, entropy increases quite noticeably. This 
means the next-token probabilities are more spread out and the model behaves more 
randomly. Very low entropy can also be a sign of collapse, where the model repeatedly 
produces the same or very similar outputs. In this run, the entropy and the increas­
ing average reward and non-vanishing advantage standard deviation suggest somewhat 
healthy exploration rather than collapse. This is also consistent with the earlier MATH-
500 evaluation accuracy, which stays in the 30%–40% range. That’s not great, but it is 
not near zero.
````

### PDF page 267 · printed page 242 · b04

````text
The main takeaway here is that each metric tells a slightly different part of the story, 
and they are most useful when considered together and in context.
````

### PDF page 267 · printed page 242 · b05

````text
7.4	
Stabilizing sequence-level GRPO using clipped policy ratios
````

### PDF page 267 · printed page 242 · b06

````text
So far, we have mainly focused on analyzing the GRPO training results. Next, we’ll start 
adding to the GRPO algorithm itself. The version we have used so far is a simplified 
form of GRPO, and in this section, we’ll introduce a clipped policy ratio in the GRPO loss, 
as illustrated in the overview in figure 7.10.
````

### PDF page 267 · printed page 242 · b07

````text
1
2
````

### PDF page 267 · printed page 242 · b08

````text
Tracking more
advanced training
````

### PDF page 267 · printed page 242 · b09

````text
Reinforcement learning
````

### PDF page 267 · printed page 242 · b10

````text
Plotting and
analyzing basic
training metrics
````

### PDF page 267 · printed page 242 · b11

````text
metrics
````

### PDF page 267 · printed page 242 · b12

````text
with verifiable rewards
````

### PDF page 267 · printed page 242 · b13

````text
(RLVR)
````

### PDF page 267 · printed page 242 · b14

````text
3
4
````

### PDF page 267 · printed page 242 · b15

````text
Adding a KL loss
````

### PDF page 267 · printed page 242 · b16

````text
Adding clipped
````

### PDF page 267 · printed page 242 · b17

````text
policy ratios
````

### PDF page 267 · printed page 242 · b18

````text
term
````

### PDF page 267 · printed page 242 · b19

````text
Implementing a
````

### PDF page 267 · printed page 242 · b20

````text
GRPO training
````

### PDF page 267 · printed page 242 · b21

````text
loop
````

### PDF page 267 · printed page 242 · b22

````text
5
6
````

### PDF page 267 · printed page 242 · b23

````text
Additional GRPO
````

### PDF page 267 · printed page 242 · b24

````text
Adding a format
````

### PDF page 267 · printed page 242 · b25

````text
Loading and
evaluating the
````

### PDF page 267 · printed page 242 · b26

````text
tips and tricks
````

### PDF page 267 · printed page 242 · b27

````text
reward
````

### PDF page 267 · printed page 242 · b28

````text
trained model
````

### PDF page 267 · printed page 242 · b29

````text
Chapter 6: Intro to
RLVR and GRPO
````

### PDF page 267 · printed page 242 · b30

````text
This chapter:
Improving GRPO
````

### PDF page 267 · printed page 242 · b31

````text
Next, we’ll compute clipped policy ratios to stabilize the training.
````

### PDF page 267 · printed page 242 · b32

````text
Figure 7.10  We have plotted basic and advanced GRPO training metrics. Now we’ll modify the GRPO 
algorithm to add clipped policy ratios.
````

### PDF page 267 · printed page 242 · visual evidence

Page inventory records 0 embedded image placements and 59 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=267|View original page]]

### PDF page 268 · printed page 243 · b01

````text
	
243
Stabilizing sequence-level GRPO using clipped policy ratios
````

### PDF page 268 · printed page 243 · b02

````text
The clipped policy ratios will help limit overly large model weight updates and make 
training more stable, especially over longer runs. Ideally, we want to ensure that model 
performance doesn’t noticeably decline, as we saw previously.
````

### PDF page 268 · printed page 243 · b03

````text
7.4.1	
Computing clipped policy ratios
````

### PDF page 268 · printed page 243 · b04

````text
The clipped policy ratio measures how much the current policy, that is, the LLM being 
trained, has changed relative to an earlier version of itself. It compares sequence logprobs 
computed before an update step with those computed after the update. You can think of 
it as asking, “If the LLM previously assigned a certain likelihood to this answer, how much 
more or less likely does it consider the same answer after we adjusted its weights?”
````

### PDF page 268 · printed page 243 · b05

````text
In the GRPO pipeline shown in figure 7.11, this corresponds to comparing the log­
probs from step 4, which are computed using the old weight parameters, with the log­
probs produced by the updated model (updated in step 6). 
````

### PDF page 268 · printed page 243 · b06

````text
Prompt
````

### PDF page 268 · printed page 243 · b07

````text
“Half the value of 3x - 9
````

### PDF page 268 · printed page 243 · b08

````text
1
````

### PDF page 268 · printed page 243 · b09

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 268 · printed page 243 · b10

````text
result in \boxed{}”
````

### PDF page 268 · printed page 243 · b11

````text
We’ll now use these
sequence logprobs
to compute the
policy ratio.
````

### PDF page 268 · printed page 243 · b12

````text
LLM to train
````

### PDF page 268 · printed page 243 · b13

````text
2
3
4
````

### PDF page 268 · printed page 243 · b14

````text
4
````

### PDF page 268 · printed page 243 · b15

````text
Logprobs
````

### PDF page 268 · printed page 243 · b16

````text
Advantages
````

### PDF page 268 · printed page 243 · b17

````text
Rewards
````

### PDF page 268 · printed page 243 · b18

````text
1.0
````

### PDF page 268 · printed page 243 · b19

````text
-7.9243
````

### PDF page 268 · printed page 243 · b20

````text
“\boxed{83}”
````

### PDF page 268 · printed page 243 · b21

````text
0.8659
````

### PDF page 268 · printed page 243 · b22

````text
0.8659
````

### PDF page 268 · printed page 243 · b23

````text
-20.1546
````

### PDF page 268 · printed page 243 · b24

````text
1.0
````

### PDF page 268 · printed page 243 · b25

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 268 · printed page 243 · b26

````text
“…The final answer
````

### PDF page 268 · printed page 243 · b27

````text
-0.8659
````

### PDF page 268 · printed page 243 · b28

````text
0.0
````

### PDF page 268 · printed page 243 · b29

````text
-16.6130
````

### PDF page 268 · printed page 243 · b30

````text
is 83”
````

### PDF page 268 · printed page 243 · b31

````text
-0.8659
````

### PDF page 268 · printed page 243 · b32

````text
0.0
````

### PDF page 268 · printed page 243 · b33

````text
-23.3677
````

### PDF page 268 · printed page 243 · b34

````text
“…We get
\boxed{38}”
````

### PDF page 268 · printed page 243 · b35

````text
Rollouts
````

### PDF page 268 · printed page 243 · b36

````text
We’ll now compute a
“clipped” version of the
policy gradient loss.
````

### PDF page 268 · printed page 243 · b37

````text
6
````

### PDF page 268 · printed page 243 · b38

````text
-2.5764
````

### PDF page 268 · printed page 243 · b39

````text
Policy gradient loss
````

### PDF page 268 · printed page 243 · b40

````text
5
````

### PDF page 268 · printed page 243 · b41

````text
Figure 7.11  The GRPO overview from chapter 6. We’ll now use the sequence logprobs from step 4 to compute 
policy ratios and clipped policy ratios.
````

### PDF page 268 · printed page 243 · visual evidence

Page inventory records 0 embedded image placements and 67 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=268|View original page]]

### PDF page 269 · printed page 244 · b01

````text
244
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 269 · printed page 244 · b02

````text
This will become clearer once we implement this concept in code. But first, to recap, in 
chapter 6 we computed the policy gradient loss as follows.
````

### PDF page 269 · printed page 244 · b03

````text
Listing 7.6  Computing the policy gradient
````

### PDF page 269 · printed page 244 · b04

````text
# ...  
 
````

### PDF page 269 · printed page 244 · b05

````text
Code to compute rollouts 
omitted for brevity
````

### PDF page 269 · printed page 244 · b06

````text
Compute rewards.
````

### PDF page 269 · printed page 244 · b07

````text
rewards = torch.tensor([1., 1., 0., 0.])
 
````

### PDF page 269 · printed page 244 · b08

````text
Compute sequence 
````

### PDF page 269 · printed page 244 · b09

````text
logprobs.
````

### PDF page 269 · printed page 244 · b10

````text
logprobs = torch.tensor([-7.9243, -20.1546, -16.6130, -23.3677])
 
advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-4)
 
pg_loss = -(advantages.detach() * logprobs).mean()
print("Policy gradient loss:", pg_loss)
````

### PDF page 269 · printed page 244 · b11

````text
The resulting policy gradient value, also shown in figure 7.11, is –2.5764.
````

### PDF page 269 · printed page 244 · b12

````text
Next, we’ll compute the policy ratio and clipped policy ratio, as shown in figure 7.12.
The policy ratio and clipped policy ratio are computed by comparing logprobs from 
a previous version of the policy (“old” logprobs) with those from the current policy 
(“new” logprobs). The mathematical derivation is outside the scope of this chapter, 
but if you’re interested, you can find more details in the “Proximal Policy Optimization 
Algorithms” paper (https://arxiv.org/pdf/1707.06347).
````

### PDF page 269 · printed page 244 · b13

````text
In the following code-based illustration of the calculation shown in figure 7.12, we 
reuse the logprobs from listing 7.6 as old_logps, assume that a model update has taken 
place, and then compute the corresponding new_logps using the updated model. In 
practice, both are computed using the same prompt to ensure a fair, apples-to-apples 
comparison between the old and current policies.
````

### PDF page 269 · printed page 244 · b14

````text
Listing 7.7  Computing policy ratios and clipped policy ratios
````

### PDF page 269 · printed page 244 · b15

````text
new_logps = logprobs
 
````

### PDF page 269 · printed page 244 · b16

````text
The values of the new_logps are 
shown side by side in the comments.
````

### PDF page 269 · printed page 244 · b17

````text
old_logps = torch.tensor([
    -10.9243,   # -7.9243
    -20.3546,   # -20.1546
    -14.6130,   # -16.6130
    -23.3677,   # -23.3677
])
 
log_ratio = new_logps - old_logps
ratio = torch.exp(log_ratio)
clip_eps = 10.0
clipped_ratio = torch.clamp(ratio, 1.0 - clip_eps, 1.0 + clip_eps)
 
print("Ratio:        ", ratio)
print("Clipped ratio:", clipped_ratio)
````

### PDF page 269 · printed page 244 · visual evidence

Page inventory records 0 embedded image placements and 10 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=269|View original page]]

### PDF page 270 · printed page 245 · b01

````text
	
245
Stabilizing sequence-level GRPO using clipped policy ratios
````

### PDF page 270 · printed page 245 · b02

````text
Prompt
````

### PDF page 270 · printed page 245 · b03

````text
“Half the value of 3x - 9
````

### PDF page 270 · printed page 245 · b04

````text
Logprobs for the current iteration
are computed by passing the generated
rollouts to the sequence_logprob
function we defined in chapter 6.
````

### PDF page 270 · printed page 245 · b05

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 270 · printed page 245 · b06

````text
result in \boxed{}”
````

### PDF page 270 · printed page 245 · b07

````text
2
````

### PDF page 270 · printed page 245 · b08

````text
LLM to train
````

### PDF page 270 · printed page 245 · b09

````text
1
````

### PDF page 270 · printed page 245 · b10

````text
“Old”
Logprobs
````

### PDF page 270 · printed page 245 · b11

````text
“New”
Logprobs
````

### PDF page 270 · printed page 245 · b12

````text
Advantages
````

### PDF page 270 · printed page 245 · b13

````text
Rewards
````

### PDF page 270 · printed page 245 · b14

````text
0.8659
````

### PDF page 270 · printed page 245 · b15

````text
1.0
````

### PDF page 270 · printed page 245 · b16

````text
-7.9243
````

### PDF page 270 · printed page 245 · b17

````text
-10.9243
````

### PDF page 270 · printed page 245 · b18

````text
“\boxed{83}”
````

### PDF page 270 · printed page 245 · b19

````text
0.8659
````

### PDF page 270 · printed page 245 · b20

````text
1.0
````

### PDF page 270 · printed page 245 · b21

````text
-20.1546
````

### PDF page 270 · printed page 245 · b22

````text
-20.3546
````

### PDF page 270 · printed page 245 · b23

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 270 · printed page 245 · b24

````text
Additionally, we now also
compute the logprobs by
passing the rollouts to an
older version of the model
from a previous iteration.
````

### PDF page 270 · printed page 245 · b25

````text
“…The final answer
````

### PDF page 270 · printed page 245 · b26

````text
-0.8659
````

### PDF page 270 · printed page 245 · b27

````text
0.0
````

### PDF page 270 · printed page 245 · b28

````text
-16.6130
````

### PDF page 270 · printed page 245 · b29

````text
-14.6130
````

### PDF page 270 · printed page 245 · b30

````text
is 83”
````

### PDF page 270 · printed page 245 · b31

````text
-0.8659
````

### PDF page 270 · printed page 245 · b32

````text
0.0
````

### PDF page 270 · printed page 245 · b33

````text
-23.3677
````

### PDF page 270 · printed page 245 · b34

````text
-23.3677
````

### PDF page 270 · printed page 245 · b35

````text
“…We get
\boxed{38}”
````

### PDF page 270 · printed page 245 · b36

````text
Clip the ratio if it falls outside
a certain range (here, if it is
larger than 11 or smaller than
1/11).
````

### PDF page 270 · printed page 245 · b37

````text
Rollouts
````

### PDF page 270 · printed page 245 · b38

````text
Compute exponentiated
difference between new
and old logprobs.
````

### PDF page 270 · printed page 245 · b39

````text
4
````

### PDF page 270 · printed page 245 · b40

````text
3
````

### PDF page 270 · printed page 245 · b41

````text
Ratio
Clipped ratio
````

### PDF page 270 · printed page 245 · b42

````text
-7.9243
````

### PDF page 270 · printed page 245 · b43

````text
-10.9243
````

### PDF page 270 · printed page 245 · b44

````text
20.0855
````

### PDF page 270 · printed page 245 · b45

````text
11.0000
````

### PDF page 270 · printed page 245 · b46

````text
=
````

### PDF page 270 · printed page 245 · b47

````text
−
````

### PDF page 270 · printed page 245 · b48

````text
exp
````

### PDF page 270 · printed page 245 · b49

````text
1.2214
````

### PDF page 270 · printed page 245 · b50

````text
-20.1546
````

### PDF page 270 · printed page 245 · b51

````text
-20.3546
````

### PDF page 270 · printed page 245 · b52

````text
1.2214
````

### PDF page 270 · printed page 245 · b53

````text
=
````

### PDF page 270 · printed page 245 · b54

````text
exp
````

### PDF page 270 · printed page 245 · b55

````text
−
````

### PDF page 270 · printed page 245 · b56

````text
-16.6130
````

### PDF page 270 · printed page 245 · b57

````text
-14.6130
````

### PDF page 270 · printed page 245 · b58

````text
0.1353
````

### PDF page 270 · printed page 245 · b59

````text
0.1353
````

### PDF page 270 · printed page 245 · b60

````text
−
````

### PDF page 270 · printed page 245 · b61

````text
=
````

### PDF page 270 · printed page 245 · b62

````text
exp
````

### PDF page 270 · printed page 245 · b63

````text
1.0000
````

### PDF page 270 · printed page 245 · b64

````text
-23.3677
````

### PDF page 270 · printed page 245 · b65

````text
-23.3677
````

### PDF page 270 · printed page 245 · b66

````text
1.0000
````

### PDF page 270 · printed page 245 · b67

````text
−
````

### PDF page 270 · printed page 245 · b68

````text
=
````

### PDF page 270 · printed page 245 · b69

````text
exp
````

### PDF page 270 · printed page 245 · b70

````text
Figure 7.12  Calculating the policy ratio (“ratio”) and clipped policy ratio (“clipped ratio”) we’ve added to the 
GRPO, from “new” and “old” logprobs
````

### PDF page 270 · printed page 245 · visual evidence

Page inventory records 0 embedded image placements and 97 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=270|View original page]]

### PDF page 271 · printed page 246 · b01

````text
246
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 271 · printed page 246 · b02

````text
The resulting unclipped and clipped policy ratios follow:
````

### PDF page 271 · printed page 246 · b03

````text
Ratio:         tensor([20.0855,  1.2214,  0.1353,  1.0000])
Clipped ratio: tensor([11.0000,  1.2214,  0.1353,  1.0000])
````

### PDF page 271 · printed page 246 · b04

````text
The ratio tells us how different the old and new logprobs are. If they are identical, the 
ratio is 1.0.
````

### PDF page 271 · printed page 246 · b05

````text
The clipped_ratio, which we use to compute a clipped version of the policy gradient 
loss, limits how far the new policy can move away from the old one in a single update. If 
the new model suddenly assigns a much higher or much lower probability to a rollout 
than the old model, the raw ratio can become very large or very small. Without clipping, 
this would scale the advantage term substantially, which could lead to a very large gradi­
ent step that might destabilize training.
````

### PDF page 271 · printed page 246 · b06

````text
In practice, when using the clip_eps parameter from listing 7.7, it is common to clamp 
the ratio to the range 1 ± clip_eps. For example, DeepSeek-R1 used clip_eps = 10, which 
corresponds to very weak clipping. Other RL training setups, such as RLHF using the 
PPO algorithm, often use much smaller values, such as 0.1, which results in aggressive 
clipping and substantially smaller per-step policy changes.
````

### PDF page 271 · printed page 246 · b07

````text
As you can see, with this very generous clip_eps value of 10.0, only the first value is 
clipped from 20.0855 down to 11.0000.
````

### PDF page 271 · printed page 246 · b08

````text
NOTE  The “eps” in clip_eps is short for epsilon (ε), a Greek letter commonly 
used in mathematics to denote a small positive quantity.
````

### PDF page 271 · printed page 246 · b09

````text
Next, we’ll apply the ratio and clipped_ratio in the loss computation. Previously, we 
multiplied the advantages directly by the logprobs. Now, we’ll instead scale the advan­
tages by the policy ratios and use the clipped objective to limit how much each rollout 
can influence the update.
````

### PDF page 271 · printed page 246 · b10

````text
Listing 7.8  Computing the clipped policy gradient loss
````

### PDF page 271 · printed page 246 · b11

````text
Treat advantages as fixed learning signals 
(no backprop through rewards).
````

### PDF page 271 · printed page 246 · b12

````text
Limit overly large 
policy-ratio updates.
````

### PDF page 271 · printed page 246 · b13

````text
adv = advantages.detach()  
 
unclipped = ratio * adv
clipped = clipped_ratio * adv
 
obj = torch.minimum(unclipped, clipped)
    
    
clipped_pg_loss = -torch.mean(obj)
policy_ratio = torch.mean(ratio)
 
print("Clipped policy gradient loss:", clipped_pg_loss)
print("Policy ratio:", policy_ratio)
````

### PDF page 271 · printed page 246 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=271|View original page]]

### PDF page 272 · printed page 247 · b01

````text
	
247
Stabilizing sequence-level GRPO using clipped policy ratios
````

### PDF page 272 · printed page 247 · b02

````text
The resulting clipped policy gradient loss is –2.3998, which is slightly lower than the 
regular policy gradient loss we computed previously in this section (–2.5764). This 
small difference makes sense because, in our example, only one of the policy ratios 
was effectively clipped by the generous clip_eps = 10.0 ratio. In general, this clip­
ping can prevent overly aggressive updates that could destabilize training. Large, 
aggressive updates can move the policy too far in a single step, causing large shifts in 
token probabilities and leading to reward crashes, entropy collapses, or other related 
problems.
````

### PDF page 272 · printed page 247 · b03

````text
In addition, we compute the average policy ratio, policy_ratio = torch.mean(ratio), 
which we can track and report during the training run. Here, the result is a relatively 
large 5.6106. This large policy ratio means that the updated policy (model) assigns a 
much higher probability to the sampled tokens than the previous policy.
````

### PDF page 272 · printed page 247 · b04

````text
7.4.2	
Training with clipped policy ratios
````

### PDF page 272 · printed page 247 · b05

````text
We can apply the clipped policy ratio and policy loss computations from listings 7.7 
and 7.8 to see if they help stabilize training.
````

### PDF page 272 · printed page 247 · b06

````text
The modified code can be downloaded from the supplementary materials as 
follows:
````

### PDF page 272 · printed page 247 · b07

````text
download_from_github(
    "ch07/03_rlvr_grpo_scripts_advanced/7_4_plus_clip_ratio.py"
)
````

### PDF page 272 · printed page 247 · b08

````text
And we can run it as before:
````

### PDF page 272 · printed page 247 · b09

````text
uv run 7_4_plus_clip_ratio.py \
    --steps 500  \
    --max_new_tokens 1024
````

### PDF page 272 · printed page 247 · b10

````text
As discussed in the previous section, the policy ratio compares logprobs computed 
under the current policy with those from a previous version of the policy. In practice, 
this means that we first need a batch of sampled responses whose old_logps are mea­
sured under a fixed reference policy. We can then compare those same responses with 
the current model, which changes during optimization, to form the clipped policy 
­ratio update. 
````

### PDF page 272 · printed page 247 · b11

````text
DeepSeek-R1 does this at large scale by generating a large rollout pool once (8,192 
responses), holding those responses fixed, and then stepping through them in 16 mini­
batches. At a high level, the process is as follows:
````

### PDF page 272 · printed page 247 · b12

````text
1	 Make a copy of the current model as the reference policy.
````

### PDF page 272 · printed page 247 · b13

````text
2	 Sample a big rollout pool using the reference policy.
````

### PDF page 272 · printed page 247 · b14

````text
3	 Split those fixed rollouts into minibatches.
````

### PDF page 272 · printed page 247 · b15

````text
4	 For each minibatch:
````

### PDF page 273 · printed page 248 · b01

````text
248
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 273 · printed page 248 · b02

````text
a	 Compute old_logps under the reference model.
````

### PDF page 273 · printed page 248 · b03

````text
b	 Compute new_logps under the current model (which changes after each mini­
````

### PDF page 273 · printed page 248 · b04

````text
batch update).
````

### PDF page 273 · printed page 248 · b05

````text
c	 Update the current model.
````

### PDF page 273 · printed page 248 · b06

````text
5	 Update the reference model.
````

### PDF page 273 · printed page 248 · b07

````text
Due to resource constraints, we cannot generate as many rollouts and minibatches as 
DeepSeek-R1 does, so we’ll use a smaller approximation. Instead of generating one 
huge fixed rollout pool and slicing it into minibatches, we’ll generate a small batch 
of rollouts, update the model on that batch, and then repeat the process with a fresh 
batch. The procedure in the 7_4_plus_clip_ratio.py script is as follows:
````

### PDF page 273 · printed page 248 · b08

````text
1	 Make a copy of the current model as the reference policy.
````

### PDF page 273 · printed page 248 · b09

````text
2	 Sample eight rollouts using the reference policy.
````

### PDF page 273 · printed page 248 · b10

````text
3	 Then, 
````

### PDF page 273 · printed page 248 · b11

````text
a	 Compute old_logps under the reference model.
````

### PDF page 273 · printed page 248 · b12

````text
b	 Compute new_logps under the current model.
````

### PDF page 273 · printed page 248 · b13

````text
c	 Update the current model.
````

### PDF page 273 · printed page 248 · b14

````text
4	 Repeat steps 2 and 3 (by default, one more time) with different rollouts instead 
of using minibatches.
````

### PDF page 273 · printed page 248 · b15

````text
5	 Update the reference model.
````

### PDF page 273 · printed page 248 · b16

````text
In short, DeepSeek-R1 generates a huge rollout pool once and then reuses it across 
minibatches before refreshing the reference model. In our code, we mimic this idea 
more cheaply by generating a small batch of rollouts multiple times instead.
````

### PDF page 273 · printed page 248 · b17

````text
A log file from the 7_4_plus_clip_ratio.py training run can be downloaded and 
visualized as follows:
````

### PDF page 273 · printed page 248 · b18

````text
download_from_github(
    "ch07/02_logs/7_4_plus_clip_ratio_metrics.csv"
)
plot_grpo_metrics(
    "7_4_plus_clip_ratio_metrics.csv",
    columns=["loss", "reward_avg", "avg_response_len", "eval_acc"]
)
````

### PDF page 273 · printed page 248 · b19

````text
Figure 7.13 shows the resulting plot. Compared to the previous training runs, this 
training with clipped policy ratios is more stable, as there is no visible drop in the aver­
age reward or evaluation accuracy around the 400-step mark. 
````

### PDF page 273 · printed page 248 · b20

````text
We could also plot and inspect the other metrics, such as policy_ratio, adv_avg, 
````

### PDF page 273 · printed page 248 · b21

````text
adv_std, and entropy_avg. I’ll leave that as an exercise for you to try.
````

### PDF page 274 · printed page 249 · b01

````text
	
249
Controlling how much the model changes with a KL term
````

### PDF page 274 · printed page 249 · b02

````text
The number of loss spikes
does not suddenly increase.
````

### PDF page 274 · printed page 249 · b03

````text
The average rewards increase and
then stay relatively steady and stable.
````

### PDF page 274 · printed page 249 · b04

````text
The average response length
is now steadily increasing.
````

### PDF page 274 · printed page 249 · b05

````text
Although the accuracy stops
increasing after the first 100
steps, it doesn’t suddenly decline.
````

### PDF page 274 · printed page 249 · b06

````text
Figure 7.13  Selected metrics from a GRPO training run using clipped policy ratios
````

### PDF page 274 · printed page 249 · b07

````text
7.5	
Controlling how much the model changes with a KL term
````

### PDF page 274 · printed page 249 · b08

````text
In chapter 6, we skipped using the KL loss term in the GRPO algorithm to keep the 
presentation manageable. To complete the GRPO algorithm, we’ll now add the KL loss 
term, as outlined in figure 7.14.
````

### PDF page 274 · printed page 249 · b09

````text
NOTE  If you’re familiar with reinforcement learning, you may recognize that 
what we implemented up to this point is essentially REINFORCE with group-­
normalized advantages. (See https://lilianweng.github.io/posts/2018-04-08
-policy-gradient/ for information about the REINFORCE method.)
````

### PDF page 274 · printed page 249 · b10

````text
KL is short for Kullback–Leibler divergence, and it measures how much the current pol­
icy, that is, the LLM being trained, deviates from a reference policy, typically the orig­
inal model at the start of training. The KL term acts as a constraint (technically called 
a regularizer) that discourages overly large updates and keeps the model close to its 
original behavior, preventing drastic or unstable changes. 
````

### PDF page 274 · printed page 249 · b11

````text
This is closely related to the clipped policy ratios we introduced earlier. With clipped 
policy ratios, we limited how large individual update steps could be. The KL term is 
another mechanism for controlling how much the model can change. While clipped 
policy ratios focus on limiting changes between steps, the KL term is often used to con­
trol change over the longer training trajectory.
````

### PDF page 274 · printed page 249 · visual evidence

Page inventory records 0 embedded image placements and 236 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=274|View original page]]

### PDF page 275 · printed page 250 · b01

````text
250
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 275 · printed page 250 · b02

````text
1
2
````

### PDF page 275 · printed page 250 · b03

````text
Tracking more
advanced training
````

### PDF page 275 · printed page 250 · b04

````text
Reinforcement learning
````

### PDF page 275 · printed page 250 · b05

````text
Plotting and
analyzing basic
training metrics
````

### PDF page 275 · printed page 250 · b06

````text
metrics
````

### PDF page 275 · printed page 250 · b07

````text
with verifiable rewards
````

### PDF page 275 · printed page 250 · b08

````text
(RLVR)
````

### PDF page 275 · printed page 250 · b09

````text
3
4
````

### PDF page 275 · printed page 250 · b10

````text
Adding clipped
````

### PDF page 275 · printed page 250 · b11

````text
Adding a KL loss
````

### PDF page 275 · printed page 250 · b12

````text
policy ratios
````

### PDF page 275 · printed page 250 · b13

````text
term
````

### PDF page 275 · printed page 250 · b14

````text
Implementing a
````

### PDF page 275 · printed page 250 · b15

````text
GRPO training
````

### PDF page 275 · printed page 250 · b16

````text
loop
````

### PDF page 275 · printed page 250 · b17

````text
5
6
````

### PDF page 275 · printed page 250 · b18

````text
Additional GRPO
````

### PDF page 275 · printed page 250 · b19

````text
Adding a format
````

### PDF page 275 · printed page 250 · b20

````text
Loading and
evaluating the
````

### PDF page 275 · printed page 250 · b21

````text
tips and tricks
````

### PDF page 275 · printed page 250 · b22

````text
reward
````

### PDF page 275 · printed page 250 · b23

````text
trained model
````

### PDF page 275 · printed page 250 · b24

````text
Chapter 6: Intro to
RLVR and GRPO
````

### PDF page 275 · printed page 250 · b25

````text
This chapter:
Improving GRPO
````

### PDF page 275 · printed page 250 · b26

````text
Now we’ll add a KL loss term to prevent
drastic changes from a reference model.
````

### PDF page 275 · printed page 250 · b27

````text
Figure 7.14  Implementing a KL loss term, which is part of the original GRPO algorithm
````

### PDF page 275 · printed page 250 · b28

````text
7.5.1	
Implementing the KL loss term
````

### PDF page 275 · printed page 250 · b29

````text
Figure 7.15 shows the KL loss term computation as part of the GRPO algorithm. The 
KL loss term calculation involves comparing logprobs and reference logprobs. It is 
computed by summing the differences between these corresponding logprobs. 
````

### PDF page 275 · printed page 250 · b30

````text
A small KL loss term value indicates that the current model and the reference model 
output relatively similar logprobs, meaning the current model has not changed much 
compared to the reference model. This is generally desirable for stability, as it prevents 
large, abrupt shifts in behavior. If the KL loss term remains too small for too long, it may 
also indicate that learning is limited.
````

### PDF page 275 · printed page 250 · b31

````text
The resulting KL loss term is then added to the policy gradient loss to compute the 
total loss, so weight updates that greatly increase divergence from the reference model, 
even if they result in a high reward, are penalized during training.
````

### PDF page 275 · printed page 250 · b32

````text
In the clipped policy ratio section, we replaced the reference model in each iter­
ation. For the KL loss term, the reference model used to compute the reference log­
probs is the original model at the beginning of training, and it is either kept fixed or 
replaced relatively rarely (in the case of DeepSeek-R1, every 400 steps).
````

### PDF page 275 · printed page 250 · b33

````text
The following code illustrates how the compute_grpo_loss function can be modified 
to include this KL loss term. To avoid code duplication, listing 7.9 does not show the 
fully modified compute_grpo_loss_with_kl function. It instead focuses on the changes 
````

### PDF page 275 · printed page 250 · visual evidence

Page inventory records 0 embedded image placements and 61 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=275|View original page]]

### PDF page 276 · printed page 251 · b01

````text
	
251
Controlling how much the model changes with a KL term
````

### PDF page 276 · printed page 251 · b02

````text
we need to make to the compute_grpo_loss function. The new additions are marked 
with comments or are located inside the if kl_coeff blocks.
````

### PDF page 276 · printed page 251 · b03

````text
We previously skipped the KL
loss term computation.
````

### PDF page 276 · printed page 251 · b04

````text
Prompt
````

### PDF page 276 · printed page 251 · b05

````text
“Half the value of 3x - 9
````

### PDF page 276 · printed page 251 · b06

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 276 · printed page 251 · b07

````text
result in \boxed{}”
````

### PDF page 276 · printed page 251 · b08

````text
LLM to train
````

### PDF page 276 · printed page 251 · b09

````text
Reference LLM
````

### PDF page 276 · printed page 251 · b10

````text
LLM to train
````

### PDF page 276 · printed page 251 · b11

````text
Logprobs
````

### PDF page 276 · printed page 251 · b12

````text
Logprobs
````

### PDF page 276 · printed page 251 · b13

````text
Reference logprobs
````

### PDF page 276 · printed page 251 · b14

````text
Advantages
````

### PDF page 276 · printed page 251 · b15

````text
Rewards
````

### PDF page 276 · printed page 251 · b16

````text
1.0
````

### PDF page 276 · printed page 251 · b17

````text
0.8659
````

### PDF page 276 · printed page 251 · b18

````text
-7.9243
````

### PDF page 276 · printed page 251 · b19

````text
-7.9243
````

### PDF page 276 · printed page 251 · b20

````text
-7.6128
````

### PDF page 276 · printed page 251 · b21

````text
“\boxed{83}”
````

### PDF page 276 · printed page 251 · b22

````text
0.8659
````

### PDF page 276 · printed page 251 · b23

````text
1.0
````

### PDF page 276 · printed page 251 · b24

````text
-20.1546
````

### PDF page 276 · printed page 251 · b25

````text
-20.1546
````

### PDF page 276 · printed page 251 · b26

````text
-20.6031
````

### PDF page 276 · printed page 251 · b27

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 276 · printed page 251 · b28

````text
“…The final answer
````

### PDF page 276 · printed page 251 · b29

````text
-0.8659
````

### PDF page 276 · printed page 251 · b30

````text
0.0
````

### PDF page 276 · printed page 251 · b31

````text
-16.6130
````

### PDF page 276 · printed page 251 · b32

````text
-16.6130
````

### PDF page 276 · printed page 251 · b33

````text
-16.2687
````

### PDF page 276 · printed page 251 · b34

````text
is 83”
````

### PDF page 276 · printed page 251 · b35

````text
-23.3677
````

### PDF page 276 · printed page 251 · b36

````text
-0.8659
````

### PDF page 276 · printed page 251 · b37

````text
0.0
````

### PDF page 276 · printed page 251 · b38

````text
-23.3677
````

### PDF page 276 · printed page 251 · b39

````text
-23.6049
````

### PDF page 276 · printed page 251 · b40

````text
“…We get
\boxed{38}”
````

### PDF page 276 · printed page 251 · b41

````text
Rollouts
````

### PDF page 276 · printed page 251 · b42

````text
-0.0075
KL loss term
````

### PDF page 276 · printed page 251 · b43

````text
-2.5764
````

### PDF page 276 · printed page 251 · b44

````text
Policy gradient loss
````

### PDF page 276 · printed page 251 · b45

````text
-2.5839 
Total loss
````

### PDF page 276 · printed page 251 · b46

````text
We used the policy gradient
loss as the training loss in
chapter 6.
````

### PDF page 276 · printed page 251 · b47

````text
Now, we’ll compute the total loss as the sum
of the policy gradient loss and KL loss term.
````

### PDF page 276 · printed page 251 · b48

````text
Figure 7.15  Overview of the GRPO algorithm with the KL loss term calculation added to the right
````

### PDF page 276 · printed page 251 · visual evidence

Page inventory records 0 embedded image placements and 88 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=276|View original page]]

### PDF page 277 · printed page 252 · b01

````text
252
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 277 · printed page 252 · b02

````text
Listing 7.9  Adding a KL term to the GRPO loss computation
````

### PDF page 277 · printed page 252 · b03

````text
kl_coeff = 0.0 deactivates the KL 
term and the code is similar to before.
````

### PDF page 277 · printed page 252 · b04

````text
Make a copy of the original model and 
disable gradients so it isn’t updated.
````

### PDF page 277 · printed page 252 · b05

````text
New: Pass the reference model.
````

### PDF page 277 · printed page 252 · b06

````text
New: Specify the KL strength.
````

### PDF page 277 · printed page 252 · b07

````text
Compute logprobs with 
the reference model.
````

### PDF page 277 · printed page 252 · b08

````text
import copy
 
kl_coeff = 0.0  
 
if kl_coeff: 
    ref_model = copy.deepcopy(model).to(device)
    ref_model.eval()
    for p in ref_model.parameters():
        p.requires_grad = False
else:
    ref_model = None
 
 
def compute_grpo_loss_with_kl(
    model,
    ref_model,  
    # ...
    kl_coeff=0.02,  
):
    roll_logps, roll_ref_logps, roll_rewards, samples = [], [], [], []
    # ...
 
    for _ in range(num_rollouts):
        token_ids, prompt_len, text = sample_response(
        # ...
        )
 
        
        if kl_coeff: 
            with torch.no_grad():
                ref_logp = sequence_logprob(
                    ref_model, token_ids, prompt_len
                )
        else:
            ref_logp = None
 
        reward = reward_rlvr(text, example["answer"])
 
        roll_rewards.append(reward)
        roll_logps.append(logp)
        if kl_coeff:
            roll_ref_logps.append(ref_logp)
        
        # ...
 
    rewards = torch.tensor(roll_rewards, device=device)
    advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-4)
 
    logps = torch.stack(roll_logps)
    if kl_coeff:
        ref_logps = torch.stack(roll_ref_logps).detach()
 
    pg_loss = -(advantages.detach() * logps).mean()
 
    
````

### PDF page 277 · printed page 252 · visual evidence

Page inventory records 0 embedded image placements and 11 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=277|View original page]]

### PDF page 278 · printed page 253 · b01

````text
	
253
Controlling how much the model changes with a KL term
````

### PDF page 278 · printed page 253 · b02

````text
Compute the 
KL loss term.
````

### PDF page 278 · printed page 253 · b03

````text
New: Add the KL loss term 
to the policy gradient loss.
````

### PDF page 278 · printed page 253 · b04

````text
    if kl_coeff: 
        kl_loss = kl_coeff * torch.mean(logps - ref_logps)
    else:
        kl_loss = torch.tensor(0.0, device=logps.device)
 
    
    loss = pg_loss + kl_loss 
````

### PDF page 278 · printed page 253 · b05

````text
Note that adding the KL loss term increases resource use, since we now need to keep 
an additional copy of the original model. The strength of this penalty is controlled by 
````

### PDF page 278 · printed page 253 · b06

````text
kl_coeff. Larger kl_coeff values add a stronger constraint on how far the current pol­
icy is allowed to change from the reference model.
````

### PDF page 278 · printed page 253 · b07

````text
The setting kl_coeff = 0.0 at the top of listing 7.9 is included only so that this abbre­
viated code snippet won’t crash if we run it in a code environment. In practice, kl_coeff 
is typically a small value between 0.001 and 0.05.
````

### PDF page 278 · printed page 253 · b08

````text
7.5.2	
Training with a KL loss term
````

### PDF page 278 · printed page 253 · b09

````text
The following script from the book’s supplementary materials implements the KL loss 
term code modification we’ve discussed:
````

### PDF page 278 · printed page 253 · b10

````text
download_from_github(
    "ch07/03_rlvr_grpo_scripts_advanced/7_5_plus_kl.py"
)
````

### PDF page 278 · printed page 253 · b11

````text
As before, we can run it as follows:
````

### PDF page 278 · printed page 253 · b12

````text
uv run 7_5_plus_kl.py \
    --steps 500  \
    --max_new_tokens 1024
````

### PDF page 278 · printed page 253 · b13

````text
Let’s take a look at the log files from a training run that was executed with the preced­
ing settings:
````

### PDF page 278 · printed page 253 · b14

````text
download_from_github(
    "ch07/02_logs/"
    "7_5_plus_kl_metrics.csv"
)
plot_grpo_metrics(
    "7_5_plus_kl_metrics.csv",
    columns=["loss", "reward_avg", "avg_response_len", "eval_acc"]
)
````

### PDF page 278 · printed page 253 · b15

````text
The resulting plots are shown in figure 7.16.
````

### PDF page 278 · printed page 253 · b16

````text
As the accuracy graph at the bottom right shows, the first 50 steps improve the mod­
el’s performance noticeably from slightly above 15% accuracy to approximately 40%. 
We then see a total collapse where the loss values explode and the average reward goes 
toward 0. This is accompanied by a crash in the evaluation accuracy that also goes 
toward 0%.
````

### PDF page 278 · printed page 253 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=278|View original page]]

### PDF page 279 · printed page 254 · b01

````text
254
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 279 · printed page 254 · b02

````text
Loss jumps to a very high value.
Rewards completely collapse.
````

### PDF page 279 · printed page 254 · b03

````text
The model fails to 
answer anything 
correctly.
The model fails to 
fit its response 
within the allowed 
token limit.
````

### PDF page 279 · printed page 254 · b04

````text
Figure 7.16  Selected metrics from a GRPO training run after adding a KL loss term. Here, loss (in the 
upper left) refers to the total GRPO loss, which is the sum of the policy gradient loss and the KL loss term.
````

### PDF page 279 · printed page 254 · b05

````text
On manually inspecting the generated responses, we can see that the model eventu­
ally started producing nonsensical text and random tokens, such as "framework.raises 
````

### PDF page 279 · printed page 254 · b06

````text
Self profess(import". There are a couple of likely reasons for this behavior.
````

### PDF page 279 · printed page 254 · b07

````text
First, the KL term is computed using summed logprobs over the answer tokens, that 
is, kl_loss = kl_coeff * mean(new_logps - ref_logps). Here, new_logps are computed 
under the current trainable policy, while ref_logps are computed under the reference 
policy, which is the original model at the beginning of training. This reference pol­
icy is not the same as the old rollout policy in later training steps. The old policy is a 
recent snapshot used to generate the sampled responses, whereas the reference policy 
remains fixed at the initial model.
````

### PDF page 279 · printed page 254 · b08

````text
KL direction versus rollout sampling
````

### PDF page 279 · printed page 254 · b09

````text
KL divergence is directional. If we sampled responses from the old rollout policy and 
wanted to measure how much the current policy differs from that old policy, the corre­
sponding sample-level logprob difference would be old_logps - new_logps.
````

### PDF page 279 · printed page 254 · b10

````text
However, the KL-style term here has a different purpose. It is intended to penalize the 
drift of the current policy from the fixed reference policy, so the corresponding logprob 
difference is new_logps - ref_logps.
````

### PDF page 279 · printed page 254 · b11

````text
The subtlety is that the responses are generated by the old rollout policy, not by the cur­
rent policy after the update. Therefore, mean(new_logps - ref_logps) is a simplified 
sampled surrogate rather than an exact KL estimate. A more principled off-policy version 
would use an importance-sampling correction, which we’ll discuss in the next subsection.
````

### PDF page 279 · printed page 254 · visual evidence

Page inventory records 1 embedded image placements and 224 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=279|View original page]]

### PDF page 280 · printed page 255 · b01

````text
	
255
Controlling how much the model changes with a KL term
````

### PDF page 280 · printed page 255 · b02

````text
Because the term is not length normalized, its magnitude grows with the response 
length. This does not mean that longer outputs are always favored, since additional 
tokens can either increase or decrease the loss depending on the per-token logprob 
difference between the current and reference policy. However, because the rollouts 
are sampled from the old policy, this simple sampled surrogate is not an exact KL esti­
mate for the current policy unless we either sample from the current policy or apply 
an importance-sampling correction. As a result, the objective becomes length sensitive, 
which can bias training toward longer outputs in some cases, as suggested by the grow­
ing response length here, and can destabilize training.
````

### PDF page 280 · printed page 255 · b03

````text
Second, once rewards collapse to zero around step 200, the KL term becomes the 
only remaining source of gradient signal. When all rewards are zero, the advantages are 
also zero, so the policy gradient loss no longer contributes any gradient. The KL term 
is still active and starts to dominate the updates. In an exact KL-to-reference objective, 
this would pull the model back toward the reference policy. However, the simplified KL 
surrogate used here, kl_loss = kl_coeff * mean(new_logps - ref_logps), is evaluated 
only on sampled rollouts from the old policy, and ref_logps acts as a constant during 
optimization. On those fixed sampled tokens, minimizing the loss mainly pushes down 
the current model’s probability on the sampled actions, which can make the next-­token 
distribution more spread out and raise entropy. The observed behavior is better under­
stood as a failure mode of this sampled surrogate, which can lead to increasingly ran­
dom outputs and the drop to 0.0% evaluation accuracy. If you want, you can plot the 
other evaluation metrics, such as policy_ratio, adv_avg, adv_std, and entropy_avg, and 
confirm that the entropy becomes very large.
````

### PDF page 280 · printed page 255 · b04

````text
While the KL term is a standard part of the GRPO algorithm, which is why I’ve intro­
duced it here, several recent works report that models can train better without it. Exam­
ples include Dr. GRPO, Olmo 3, and DeepSeek-V3.2, all of which observe improved 
stability or performance when the KL term is reduced or omitted (see appendix A for 
more detailed references).
````

### PDF page 280 · printed page 255 · b05

````text
Improving training stability with a KL term
````

### PDF page 280 · printed page 255 · b06

````text
Alternatively, instead of removing the KL term, there are several ways to improve train­
ing stability. First, we can reduce kl_coeff from 0.02 to a smaller value (for example, 
0.001) to weaken the KL penalty, although this was not sufficient in my experiments.
````

### PDF page 280 · printed page 255 · b07

````text
Since we saw that the response length keeps growing until it hits the maximum, another 
option is to length normalize the sequence logprobs by dividing by the number of gen­
erated tokens, which approximates average per-token logprobs. This could reduce the 
incentive to increase response length to accumulate larger absolute logprob differences.
````

### PDF page 280 · printed page 255 · b08

````text
A third option is to use a reweighted KL term based on importance sampling, as pro­
posed by DeepSeek-V3.2. This matters because the rollouts are generated by the 
old policy, while the KL term is intended to constrain the current policy relative to the 
reference policy. Instead of using
````

### PDF page 280 · printed page 255 · b09

````text
kl_loss = kl_coeff * torch.mean(logps - ref_logps)
````

### PDF page 280 · printed page 255 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=280|View original page]]

### PDF page 281 · printed page 256 · b01

````text
256
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 281 · printed page 256 · b02

````text
(continued)
````

### PDF page 281 · printed page 256 · b03

````text
we could use
````

### PDF page 281 · printed page 256 · b04

````text
kl_loss = (
    kl_coeff * torch.mean(torch.exp(new_logps - old_logps)
    * (new_logps - ref_logps)
)
````

### PDF page 281 · printed page 256 · b05

````text
Here, the importance weight torch.exp(new_logps - old_logps) corrects for roll­
outs being generated by the old policy, and it downweights samples that the current 
policy would rarely produce and upweights those it would.
````

### PDF page 281 · printed page 256 · b06

````text
Finally, we could add a small format reward to prevent advantages from collapsing to 
zero (we will revisit format rewards in the next section). That said, for math data, a 
common recommendation is to omit the KL term altogether (e.g., Dr. GRPO, Olmo 3, 
and DeepSeek-V3.2), which also simplifies the code and reduces resource require­
ments, since we don’t have to keep an additional reference model in memory.
````

### PDF page 281 · printed page 256 · b07

````text
7.6	
Adding an explicit format reward
````

### PDF page 281 · printed page 256 · b08

````text
So far, we’ve used only one type of verifiable reward, an answer-correctness reward, when 
training the model. In practice, this is sufficient to train reasoning models with RLVR. It 
is also common to use one or more auxiliary rewards, such as a format reward that checks 
whether the generated answer follows certain formatting guidelines (figure 7.17).
````

### PDF page 281 · printed page 256 · b09

````text
1
2
````

### PDF page 281 · printed page 256 · b10

````text
Tracking more
advanced training
````

### PDF page 281 · printed page 256 · b11

````text
Reinforcement learning
````

### PDF page 281 · printed page 256 · b12

````text
Plotting and
analyzing basic
training metrics
````

### PDF page 281 · printed page 256 · b13

````text
metrics
````

### PDF page 281 · printed page 256 · b14

````text
with verifiable rewards
````

### PDF page 281 · printed page 256 · b15

````text
(RLVR)
````

### PDF page 281 · printed page 256 · b16

````text
3
4
````

### PDF page 281 · printed page 256 · b17

````text
Adding clipped
````

### PDF page 281 · printed page 256 · b18

````text
Adding a KL loss
````

### PDF page 281 · printed page 256 · b19

````text
policy ratios
````

### PDF page 281 · printed page 256 · b20

````text
term
````

### PDF page 281 · printed page 256 · b21

````text
Implementing a
````

### PDF page 281 · printed page 256 · b22

````text
GRPO training
````

### PDF page 281 · printed page 256 · b23

````text
loop
````

### PDF page 281 · printed page 256 · b24

````text
5
6
````

### PDF page 281 · printed page 256 · b25

````text
Additional GRPO
````

### PDF page 281 · printed page 256 · b26

````text
Adding a format
````

### PDF page 281 · printed page 256 · b27

````text
Loading and
evaluating the
````

### PDF page 281 · printed page 256 · b28

````text
tips and tricks
````

### PDF page 281 · printed page 256 · b29

````text
reward
````

### PDF page 281 · printed page 256 · b30

````text
trained model
````

### PDF page 281 · printed page 256 · b31

````text
Chapter 6: Intro to
RLVR and GRPO
````

### PDF page 281 · printed page 256 · b32

````text
This chapter:
Improving GRPO
````

### PDF page 281 · printed page 256 · b33

````text
Adding a format reward to encourage
the use of <think></think> tags
````

### PDF page 281 · printed page 256 · b34

````text
Figure 7.17  Implementing a format reward that encourages the model to generate <think>...
</think> tokens
````

### PDF page 281 · printed page 256 · visual evidence

Page inventory records 0 embedded image placements and 71 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=281|View original page]]

### PDF page 282 · printed page 257 · b01

````text
	
257
Adding an explicit format reward
````

### PDF page 282 · printed page 257 · b02

````text
Specifically, we’ll focus on a format reward that encourages the model to use 
````

### PDF page 282 · printed page 257 · b03

````text
<think>...</think> tokens.
````

### PDF page 282 · printed page 257 · b04

````text
7.6.1	
Using <think> tokens
````

### PDF page 282 · printed page 257 · b05

````text
Some reasoning models, such as DeepSeek-R1 and Qwen3, use special <think> and 
````

### PDF page 282 · printed page 257 · b06

````text
</think> tokens. These are ordinary text tokens that mark the beginning and end of 
the model’s intermediate reasoning. We can prompt the model to write its step-by-
step reasoning inside <think> ... </think> and then provide the final answer outside 
these tags. This approach is optional, but it makes the output structure explicit and 
helps separate reasoning from the final result.
````

### PDF page 282 · printed page 257 · b07

````text
To illustrate this concept, we’ll start by loading the tokenizer for the base model we 
used earlier.
````

### PDF page 282 · printed page 257 · b08

````text
Listing 7.10  Loading the base model tokenizer
````

### PDF page 282 · printed page 257 · b09

````text
from reasoning_from_scratch.ch02 import get_device
from reasoning_from_scratch.ch03 import load_model_and_tokenizer
 
device = get_device()
model, tokenizer_base = load_model_and_tokenizer(
    which_model="base",
    device=device,
    use_compile=False
)
````

### PDF page 282 · printed page 257 · b10

````text
Next, we’ll use the tokenizer to encode <think>:
````

### PDF page 282 · printed page 257 · b11

````text
print(tokenizer_base.encode("<think>"))
````

### PDF page 282 · printed page 257 · b12

````text
The output is [13708, 766, 29], which means the tokenizer is breaking up the <think> 
token into several subword tokens. This indicates that the <think> token is not part of 
the tokenizer’s vocabulary.
````

### PDF page 282 · printed page 257 · b13

````text
Nowadays, when developing tokenizers and creating the embedding layers of LLMs, 
developers often leave unused placeholder token IDs that can be used for specific pur­
poses when fine-tuning a model. The Qwen3 base model tokenizer has some empty 
placeholder slots that we can use to add <think>:
````

### PDF page 282 · printed page 257 · b14

````text
tokenizer_base._tok.add_special_tokens(
  ["<tool_response>", "</tool_response>", "<think>", "</think>"]
)
````

### PDF page 282 · printed page 257 · b15

````text
Note that we are also adding the <tool_response> and </tool_response> tokens in the 
preceding code to match the tokenizer of the Qwen3 reasoning variant, which we’ll 
discuss shortly. But first, let’s check whether the modified base tokenizer now supports 
the newly added <think> and </think> tokens:
````

### PDF page 282 · printed page 257 · b16

````text
print(tokenizer_base.encode("<think>"))
print(tokenizer_base.encode("</think>"))
````

### PDF page 282 · printed page 257 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=282|View original page]]

### PDF page 283 · printed page 258 · b01

````text
258
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 283 · printed page 258 · b02

````text
The outputs are single tokens [151667] and [151668], which indicates that the <think> 
and </think> tokens are now part of the vocabulary and are no longer broken into 
subword tokens.
````

### PDF page 283 · printed page 258 · b03

````text
These new tokens would also be supported by the base model, which supports token 
IDs from 0 to 151935, because it has a vocabulary size of 151936. We can confirm this by 
printing the size of the embedding layer:
````

### PDF page 283 · printed page 258 · b04

````text
print("Vocabulary size:", model.tok_emb.weight.shape[0])
````

### PDF page 283 · printed page 258 · b05

````text
Alternatively, instead of modifying the base tokenizer, we could use the reasoning 
model variant, whose tokenizer already supports these <think> tokens natively. As in 
chapter 2, we can load the tokenizer separately.
````

### PDF page 283 · printed page 258 · b06

````text
Listing 7.11  Loading the reasoning model’s tokenizer
````

### PDF page 283 · printed page 258 · b07

````text
from reasoning_from_scratch.qwen3 import Qwen3Tokenizer
from reasoning_from_scratch.qwen3 import download_qwen3_small
 
download_qwen3_small(
    kind="reasoning", tokenizer_only=True, out_dir="qwen3"
)
````

### PDF page 283 · printed page 258 · b08

````text
 
tokenizer_path = Path("qwen3") / "tokenizer-reasoning.json"
tokenizer = Qwen3Tokenizer(tokenizer_file_path=tokenizer_path)
````

### PDF page 283 · printed page 258 · b09

````text
Now, let’s use the reasoning tokenizer (tokenizer) instead of tokenizer_base to 
encode the token IDs:
````

### PDF page 283 · printed page 258 · b10

````text
print(tokenizer.encode("<think>"))
print(tokenizer.encode("</think>"))
````

### PDF page 283 · printed page 258 · b11

````text
As when we used tokenizer_base, this returns [151667] and [151668].
````

### PDF page 283 · printed page 258 · b12

````text
Now that we have a tokenizer that supports these <think> </think> tokens, we can 
develop a reward function that checks whether the LLM uses them, and we’ll provide a 
nonzero reward if it does, as illustrated in figure 7.18. This means that we can develop a 
function that returns 1.0 if both <think> and </think> appear in the output in the cor­
rect order; otherwise, it returns 0.0.
````

### PDF page 283 · printed page 258 · b13

````text
Listing 7.12  Implementing a format reward function
````

### PDF page 283 · printed page 258 · b14

````text
def reward_format(
    token_ids,
    prompt_len,
    start_think_id=151667,
    end_think_id=151668,
):
    try:
        gen = token_ids[prompt_len:].tolist()
        return float(
````

### PDF page 283 · printed page 258 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=283|View original page]]

### PDF page 284 · printed page 259 · b01

````text
	
259
Adding an explicit format reward
````

### PDF page 284 · printed page 259 · b02

````text
            gen.index(start_think_id) < gen.index(end_think_id)
        )
    except ValueError:
        return 0.0
````

### PDF page 284 · printed page 259 · b03

````text
Prompt
````

### PDF page 284 · printed page 259 · b04

````text
“Half the value of 3x - 9 is x +
````

### PDF page 284 · printed page 259 · b05

````text
Prompt
````

### PDF page 284 · printed page 259 · b06

````text
37. What is the value of x?
When solving the problem,
````

### PDF page 284 · printed page 259 · b07

````text
“Half the value of 3x - 9
````

### PDF page 284 · printed page 259 · b08

````text
first write your reasoning
inside <think> and </think>
````

### PDF page 284 · printed page 259 · b09

````text
tags. Then, write the final
````

### PDF page 284 · printed page 259 · b10

````text
is x + 37. What is the
value of x? Write the final
````

### PDF page 284 · printed page 259 · b11

````text
Previously, we used
only one type of
reward that focused
on the correct answer
being in \boxed{}
context.
````

### PDF page 284 · printed page 259 · b12

````text
In addition to the answer
correctness in \boxed{},
we now use a format
reward that checks whether
<think>…</think> tags
are used correctly.
````

### PDF page 284 · printed page 259 · b13

````text
result in \boxed{}”
````

### PDF page 284 · printed page 259 · b14

````text
result in \boxed{}”
````

### PDF page 284 · printed page 259 · b15

````text
LLM to train
````

### PDF page 284 · printed page 259 · b16

````text
LLM to train
````

### PDF page 284 · printed page 259 · b17

````text
Correctness
````

### PDF page 284 · printed page 259 · b18

````text
Correctness
````

### PDF page 284 · printed page 259 · b19

````text
Total
rewards
````

### PDF page 284 · printed page 259 · b20

````text
Format
rewards
````

### PDF page 284 · printed page 259 · b21

````text
rewards
````

### PDF page 284 · printed page 259 · b22

````text
rewards
````

### PDF page 284 · printed page 259 · b23

````text
“<think>Solving 3x - 9 =
````

### PDF page 284 · printed page 259 · b24

````text
1.0
````

### PDF page 284 · printed page 259 · b25

````text
1.0
````

### PDF page 284 · printed page 259 · b26

````text
=
````

### PDF page 284 · printed page 259 · b27

````text
1.0
````

### PDF page 284 · printed page 259 · b28

````text
+
````

### PDF page 284 · printed page 259 · b29

````text
1.0
````

### PDF page 284 · printed page 259 · b30

````text
“\boxed{83}”
````

### PDF page 284 · printed page 259 · b31

````text
2(x + 37)...</think>
\boxed{83}”
````

### PDF page 284 · printed page 259 · b32

````text
1.0
````

### PDF page 284 · printed page 259 · b33

````text
1.0
````

### PDF page 284 · printed page 259 · b34

````text
1.0
````

### PDF page 284 · printed page 259 · b35

````text
“…Rearranging the
equation gives…correct
````

### PDF page 284 · printed page 259 · b36

````text
1.0
````

### PDF page 284 · printed page 259 · b37

````text
=
````

### PDF page 284 · printed page 259 · b38

````text
+
````

### PDF page 284 · printed page 259 · b39

````text
“…The correct
answer is \boxed{83}”
````

### PDF page 284 · printed page 259 · b40

````text
answer is \boxed{83}.”
````

### PDF page 284 · printed page 259 · b41

````text
“…The final answer
````

### PDF page 284 · printed page 259 · b42

````text
0.0
````

### PDF page 284 · printed page 259 · b43

````text
0.0
````

### PDF page 284 · printed page 259 · b44

````text
0.0
````

### PDF page 284 · printed page 259 · b45

````text
0.0
````

### PDF page 284 · printed page 259 · b46

````text
=
````

### PDF page 284 · printed page 259 · b47

````text
+
````

### PDF page 284 · printed page 259 · b48

````text
“<think>Solving the
equation...</think>”
````

### PDF page 284 · printed page 259 · b49

````text
is 83”
````

### PDF page 284 · printed page 259 · b50

````text
0.0
````

### PDF page 284 · printed page 259 · b51

````text
0.0
````

### PDF page 284 · printed page 259 · b52

````text
0.0
````

### PDF page 284 · printed page 259 · b53

````text
0.0
````

### PDF page 284 · printed page 259 · b54

````text
=
````

### PDF page 284 · printed page 259 · b55

````text
+
````

### PDF page 284 · printed page 259 · b56

````text
“…We get
\boxed{38}”
````

### PDF page 284 · printed page 259 · b57

````text
“…We get
\boxed{38}”
````

### PDF page 284 · printed page 259 · b58

````text
The total reward is the sum of
correctness and format rewards.
````

### PDF page 284 · printed page 259 · b59

````text
Figure 7.18  Using the previous correctness reward (left) and a correctness plus format reward (right)
````

### PDF page 284 · printed page 259 · b60

````text
Let’s give this a try on a simple text:
````

### PDF page 284 · printed page 259 · b61

````text
prompt = "Calculate ..."
rollout = "Let's ... <think> ... </think> ..."
token_ids = tokenizer.encode(prompt + rollout)
reward_format(
    token_ids=torch.tensor(token_ids),
    prompt_len=len(tokenizer.encode(prompt))
)
````

### PDF page 284 · printed page 259 · b62

````text
Running the reward_format function in the preceding code snippet returns 1.0 as 
expected, since the answer (rollout) contains both <think> and </think>.
````

### PDF page 284 · printed page 259 · visual evidence

Page inventory records 0 embedded image placements and 55 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=284|View original page]]

### PDF page 285 · printed page 260 · b01

````text
260
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 285 · printed page 260 · b02

````text
Exercise 7.1: Testing the <think> format reward
````

### PDF page 285 · printed page 260 · b03

````text
Run the example and confirm it returns 1.0, since both <think> and </think> appear 
in the correct order.
````

### PDF page 285 · printed page 260 · b04

````text
Now modify the rollout text in the following ways:
````

### PDF page 285 · printed page 260 · b05

````text
¡ Introduce a typo in one of the <think> </think> tags.
¡ Reverse the tag order.
¡ Remove one tag.
Verify that the reward becomes 0.0 in each case.
````

### PDF page 285 · printed page 260 · b06

````text
Now that we have this new reward_format function, we can use the format reward as an 
additional signal to train the model. For instance, we could convert compute_grpo_loss 
from chapter 6 into a compute_grpo_loss_plus_format_reward function, as follows (the 
changes are highlighted in the comments).
````

### PDF page 285 · printed page 260 · b07

````text
Listing 7.13  Updating the GRPO loss function with a format reward
````

### PDF page 285 · printed page 260 · b08

````text
A setting parameter that lets us regulate 
the magnitude of the format reward 
relative to the existing correctness reward
````

### PDF page 285 · printed page 260 · b09

````text
New format reward lines that modify the 
````

### PDF page 285 · printed page 260 · b10

````text
def compute_grpo_loss_plus_format_reward(
    # ...
    format_reward_weight=1.0,  
):
    # ...
 
        logp = sequence_logprob(model, token_ids, prompt_len)
        rlvr_reward = reward_rlvr(text, example["answer"])
 
        
        format_reward = reward_format(token_ids, prompt_len)         # NEW
        reward = rlvr_reward + format_reward_weight * format_reward  # NEW
 
    # ...
````

### PDF page 285 · printed page 260 · b11

````text
previous reward to now consist of a 
````

### PDF page 285 · printed page 260 · b12

````text
correctness and a format reward
````

### PDF page 285 · printed page 260 · b13

````text
In addition, we can modify render_prompt to direct the model to emit these <think> 
and </think> tokens explicitly.
````

### PDF page 285 · printed page 260 · b14

````text
Listing 7.14  Updated prompt rendering function for <think> tokens
````

### PDF page 285 · printed page 260 · b15

````text
def render_prompt_with_think_tokens(prompt):
    template = (
        "You are a helpful math assistant.\n"
        "When solving the problem, first write your reasoning inside <think> 
````

### PDF page 285 · printed page 260 · b16

````text
and </think> tags.\n"
        "Then write the final result on a new line in the exact format:\n"
        "\\boxed{ANSWER}\n\n"
        f"Question:\n{prompt}\n\nAnswer:"
    )
    return template
````

### PDF page 285 · printed page 260 · visual evidence

Page inventory records 0 embedded image placements and 14 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=285|View original page]]

### PDF page 286 · printed page 261 · b01

````text
	
261
Adding an explicit format reward
````

### PDF page 286 · printed page 261 · b02

````text
In theory, the modifications in code listings 7.11 through 7.14 should be sufficient to 
train a reasoning model with an additional format reward. Let’s now look at how this 
works in practice and discuss some additional caveats.
````

### PDF page 286 · printed page 261 · b03

````text
7.6.2	
Training a model to emit <think> tokens
````

### PDF page 286 · printed page 261 · b04

````text
The modifications needed to train a reasoning model with a formatting reward are 
implemented in a script that you can download:
````

### PDF page 286 · printed page 261 · b05

````text
download_from_github(
    "ch07/03_rlvr_grpo_scripts_advanced/7_6_plus_format_reward.py"
)
````

### PDF page 286 · printed page 261 · b06

````text
There are a few caveats to keep in mind about this script. For instance, if we train the 
base model with the modified prompt to emit <think> and </think> tokens, as shown 
in listing 7.14, the results would be poor because the base model has never seen these 
tokens before. The proper way to introduce these new tokens would be to pretrain or 
instruction fine-tune the model on data that includes <think> and </think> tokens 
(instruction fine-tuning is covered in the next chapter).
````

### PDF page 286 · printed page 261 · b07

````text
In this chapter, where we are focusing on reinforcement learning, we’ll train the 
existing reasoning variant of the model, which is already familiar with <think> tokens. 
This is the same reasoning variant we introduced in chapter 3.
````

### PDF page 286 · printed page 261 · b08

````text
You can run the script as follows:
````

### PDF page 286 · printed page 261 · b09

````text
uv run 7_6_plus_format_reward.py \
    --steps 500  \
    --max_new_tokens 1024
````

### PDF page 286 · printed page 261 · b10

````text
Note that this script is already configured to use the reasoning model variant instead of 
the base model.
````

### PDF page 286 · printed page 261 · b11

````text
You can download a log file of this run for further analysis, because running the 
experiment can be resource intensive and expensive:
````

### PDF page 286 · printed page 261 · b12

````text
download_from_github(
    "ch07/02_logs/7_6_plus_format_reward_metrics.csv"
)
plot_grpo_metrics(
    "7_6_plus_format_reward_metrics.csv",
    columns=["loss", "reward_avg", "avg_response_len", "eval_acc"]
)
````

### PDF page 286 · printed page 261 · b13

````text
The resulting plot is shown in figure 7.19. As you can see, the model improves at first 
but then gets worse in terms of evaluation accuracy, while the average reward stays 
approximately constant. The decline in evaluation accuracy appears to correlate with 
the shorter response lengths the model produces after that point.
````

### PDF page 287 · printed page 262 · b01

````text
262
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 287 · printed page 262 · b02

````text
Accuracy drops
sharply
````

### PDF page 287 · printed page 262 · b03

````text
The average response length steadily decreases before it recovers.
````

### PDF page 287 · printed page 262 · b04

````text
Figure 7.19  Basic metrics from a GRPO training run with a format reward
````

### PDF page 287 · printed page 262 · b05

````text
To investigate this further, let’s look at some additional metrics:
````

### PDF page 287 · printed page 262 · b06

````text
plot_grpo_metrics(
    "7_6_plus_format_reward_metrics.csv",
    columns=["reward_avg", "format_reward_avg", "adv_std", "entropy_avg"],
)
````

### PDF page 287 · printed page 262 · b07

````text
The results are shown in figure 7.20. One possible explanation for the declining model 
performance is that the model receives too much reward simply for following the 
````

### PDF page 287 · printed page 262 · b08

````text
<think> tag format, as shown in the format_reward_avg plot. In other words, the model 
does not focus enough on answer correctness (as reflected by the drop in eval_acc 
````

### PDF page 287 · printed page 262 · b09

````text
despite the high reward_avg).
````

### PDF page 287 · printed page 262 · b10

````text
One way to address this is to reduce the strength of the format reward, such as by low­
ering the default format_reward_weight from 1.0 to 0.1. Another option is to make the 
format reward conditional so it is applied only when the answer is also correct. In the 
current setup, the format reward is granted regardless of correctness.
````

### PDF page 287 · printed page 262 · b11

````text
A note on loss and kl_loss
````

### PDF page 287 · printed page 262 · b12

````text
This experiment used 7_6_plus_format_reward.py with the default settings --kl_
coeff 0.0 and --inner_epochs 1. Because --kl_coeff is set to 0.0, the KL penalty 
is disabled, so the logged kl_loss remains 0 throughout the run.
````

### PDF page 287 · printed page 262 · visual evidence

Page inventory records 0 embedded image placements and 244 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=287|View original page]]

### PDF page 288 · printed page 263 · b01

````text
	
263
Adding an explicit format reward
````

### PDF page 288 · printed page 263 · b02

````text
If you want to enable KL regularization with the same settings used in section 7.5, run 
this:
````

### PDF page 288 · printed page 263 · b03

````text
uv run 7_6_plus_format_reward.py \
    --steps 500 \
    --max_new_tokens 1024 \
    --kl_coeff 0.001 \
    --inner_epochs 2
````

### PDF page 288 · printed page 263 · b04

````text
The logged loss (figure 7.19) is also 0 with the default 7.6 settings. This happens 
because the run uses only one inner update (--inner_epochs 1) and compares the 
model against a copy of itself from the same step. As a result, the policy ratio starts 
at 1, and because the advantages are normalized to have a mean of 0, the scalar pol­
icy loss evaluates to 0.
````

### PDF page 288 · printed page 263 · b05

````text
So in this case, loss = 0 is a computational artifact caused by the default settings. 
It mainly reflects that the run uses a single inner epoch and no KL term, which makes 
the logged scalar loss uninformative.
````

### PDF page 288 · printed page 263 · b06

````text
The more useful quantities to monitor here are metrics such as reward_avg, format_
reward_avg, adv_std, and entropy_avg.
````

### PDF page 288 · printed page 263 · b07

````text
The format average grows.
The overall reward stays
relatively constant.
````

### PDF page 288 · printed page 263 · b08

````text
The average entropy (randomness)
increases after the first 200 steps.
````

### PDF page 288 · printed page 263 · b09

````text
Figure 7.20  Additional metrics from a GRPO training run with a format reward
````

### PDF page 288 · printed page 263 · visual evidence

Page inventory records 1 embedded image placements and 261 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=288|View original page]]

### PDF page 289 · printed page 264 · b01

````text
264
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 289 · printed page 264 · b02

````text
Exercise 7.2: Making the format reward conditional
````

### PDF page 289 · printed page 264 · b03

````text
Modify the format reward calculation,
````

### PDF page 289 · printed page 264 · b04

````text
reward = rlvr_reward + format_reward_weight * format_reward
````

### PDF page 289 · printed page 264 · b05

````text
so that the format reward is given only if the correctness reward (rlvr_reward) is non­
zero. Repeat the training run with the conditional format reward. Does conditioning 
the format reward change training behavior and final accuracy?
````

### PDF page 289 · printed page 264 · b06

````text
Note: Because running these experiments can be resource intensive, reference 
results are provided in appendix B.
````

### PDF page 289 · printed page 264 · b07

````text
7.6.3	
More GRPO modifications, tips, and tricks
````

### PDF page 289 · printed page 264 · b08

````text
In chapter 6, we implemented a version of GRPO without the KL loss term, with 
clipped policy ratios, and with a format reward for introductory purposes. Then we 
added these concepts to build a solid foundation for understanding the original 
GRPO algorithm, which underlies most modern reasoning training frameworks. Fig­
ure 7.21 outlines this next step, where we’ll discuss additional modifications, tips, 
and tricks.
````

### PDF page 289 · printed page 264 · b09

````text
1
2
````

### PDF page 289 · printed page 264 · b10

````text
Tracking more
advanced training
````

### PDF page 289 · printed page 264 · b11

````text
Reinforcement learning
````

### PDF page 289 · printed page 264 · b12

````text
Plotting and
analyzing basic
training metrics
````

### PDF page 289 · printed page 264 · b13

````text
metrics
````

### PDF page 289 · printed page 264 · b14

````text
with verifiable rewards
````

### PDF page 289 · printed page 264 · b15

````text
(RLVR)
````

### PDF page 289 · printed page 264 · b16

````text
3
4
````

### PDF page 289 · printed page 264 · b17

````text
Adding clipped
````

### PDF page 289 · printed page 264 · b18

````text
Adding a KL loss
````

### PDF page 289 · printed page 264 · b19

````text
policy ratios
````

### PDF page 289 · printed page 264 · b20

````text
term
````

### PDF page 289 · printed page 264 · b21

````text
Implementing a
````

### PDF page 289 · printed page 264 · b22

````text
GRPO training
````

### PDF page 289 · printed page 264 · b23

````text
loop
````

### PDF page 289 · printed page 264 · b24

````text
5
6
````

### PDF page 289 · printed page 264 · b25

````text
Additional GRPO
````

### PDF page 289 · printed page 264 · b26

````text
Adding a format
````

### PDF page 289 · printed page 264 · b27

````text
Loading and
evaluating the
````

### PDF page 289 · printed page 264 · b28

````text
tips and tricks
````

### PDF page 289 · printed page 264 · b29

````text
reward
````

### PDF page 289 · printed page 264 · b30

````text
trained model
````

### PDF page 289 · printed page 264 · b31

````text
Chapter 6: Intro to
RLVR and GRPO
````

### PDF page 289 · printed page 264 · b32

````text
This chapter:
Improving GRPO
````

### PDF page 289 · printed page 264 · b33

````text
A brief overview of tips and
tricks to improve GRPO
````

### PDF page 289 · printed page 264 · b34

````text
Figure 7.21 The last section in this chapter outlines additional GRPO modifications that have emerged 
recently.
````

### PDF page 289 · printed page 264 · visual evidence

Page inventory records 0 embedded image placements and 70 vector paths. [[AI Engineer - Attachments/Build a Reasoning Model (From Scratch).pdf#page=289|View original page]]

### PDF page 290 · printed page 265 · b01

````text
	
265
Adding an explicit format reward
````

### PDF page 290 · printed page 265 · b02

````text
As far as RLVR with GRPO goes, we learned that there are many knobs to tune. Besides 
changing the basic settings, such as the learning rate, maximum response length, and 
prompt format, there is a nearly infinite number of settings and modifications to try. 
Exploring a single modification, or a small handful of modifications, thoroughly could 
become a month- or year-long research project for a small research team.
````

### PDF page 290 · printed page 265 · b03

````text
Algorithms are expected to keep changing and evolving. It is important, though, to 
understand the fundamentals and the general ideas behind them so you can under­
stand and appreciate these improvements.
````

### PDF page 290 · printed page 265 · b04

````text
In the months following the success of DeepSeek-R1, many researchers proposed 
changes to the original GRPO algorithm that improved both training stability and final 
performance. The following selection of suggested improvements comes from DAPO, 
Dr. GRPO, DeepSeek-V3.2, and others (you can find a full list of references and links in 
appendix A):
````

### PDF page 290 · printed page 265 · b05

````text
1	 Filter out zero-gradient examples (DAPO): Skip prompts where all sampled 
responses receive the same reward, because these groups produce no useful 
advantage signal.
````

### PDF page 290 · printed page 265 · b06

````text
2	 Use active sampling (DAPO): Oversample or prioritize prompts that produce a 
mix of correct and incorrect responses, because these provide a stronger learn­
ing signal.
````

### PDF page 290 · printed page 265 · b07

````text
3	 Switch from sequence-level to token-level loss (DAPO): Compute the loss over indi­
vidual tokens rather than whole responses, which can reduce length-related bias.
````

### PDF page 290 · printed page 265 · b08

````text
4	 Omit the KL loss term (DAPO and Dr. GRPO): Remove the KL penalty when it 
hurts stability or performance, especially in math reasoning settings.
````

### PDF page 290 · printed page 265 · b09

````text
5	 Use a larger clipping range (DAPO): Relax the clipping threshold so the policy 
can make larger updates when the reward signal is reliable.
````

### PDF page 290 · printed page 265 · b10

````text
6	 Truncate importance-sampling ratios (verl): Cap very large importance weights 
so a few off-policy samples cannot dominate the update.
````

### PDF page 290 · printed page 265 · b11

````text
7	 Remove standard-deviation normalization of advantages (Dr. GRPO): Normalize 
rewards relative to the group mean but avoid dividing by the reward standard 
deviation.
````

### PDF page 290 · printed page 265 · b12

````text
8	 Tune the KL strength by domain (DeepSeek-V3.2): Use different KL coefficients 
for different data types, including zero KL for math tasks.
````

### PDF page 290 · printed page 265 · b13

````text
9	 Reweight the KL term with importance sampling (DeepSeek-V3.2): Correct the 
KL estimate when rollouts are sampled from an older policy rather than the cur­
rent policy.
````

### PDF page 290 · printed page 265 · b14

````text
10	 Mask unsuitable off-policy sequences (DeepSeek-V3.2): Exclude rollout sequences 
that are too unlikely under the current policy.
````

### PDF page 290 · printed page 265 · b15

````text
11	 Preserve the sampling mask for top-p or top-k sampling (DeepSeek-V3.2): Com­
pute probabilities only over the token set that was actually available during 
sampling.
````

### PDF page 291 · printed page 266 · b01

````text
266
Chapter 7  Improving GRPO for reinforcement learning
````

### PDF page 291 · printed page 266 · b02

````text
12	 Keep the original GRPO advantage normalization (DeepSeek-V3.2): Retain the 
standard group-based advantage normalization when it works well empirically.
````

### PDF page 291 · printed page 266 · b03

````text
13	 Normalize each reward component before aggregation (GDPO): Normalize dif­
ferent reward types separately before combining them into a total reward.
````

### PDF page 291 · printed page 266 · b04

````text
14	 Apply sequence-level importance sampling and clipping (GSPO): Correct and 
clip updates at the whole-sequence level instead of only at the token level.
````

### PDF page 291 · printed page 266 · b05

````text
15	 Clip importance-sampling weights rather than token updates (CISPO): Limit the 
importance weights directly, so off-policy corrections remain stable.
````

### PDF page 291 · printed page 266 · b06

````text
Detailed explanations, code examples, and training run results for those modifications 
are outside the scope of this chapter. If you’re interested, you can find them in the 
book’s supplementary materials at https://mng.bz/nZVv.
````

### PDF page 291 · printed page 266 · b07

````text
Summary
````

### PDF page 291 · printed page 266 · b08

````text
¡ Training reasoning models with GRPO can become unstable over longer runs, 
````

### PDF page 291 · printed page 266 · b09

````text
even when the implementation is correct and rewards initially improve.
````

### PDF page 291 · printed page 266 · b10

````text
¡ Interpreting GRPO training requires tracking multiple metrics jointly (average 
````

### PDF page 291 · printed page 266 · b11

````text
rewards, response length, evaluation accuracy, advantage statistics, and entropy):
–	 Basic metrics such as loss mainly serve as sanity checks in GRPO and should 
````

### PDF page 291 · printed page 266 · b12

````text
not be overinterpreted in isolation.
–	 Advantage statistics provide useful diagnostics: the mean should remain near 
````

### PDF page 291 · printed page 266 · b13

````text
zero by design, while the standard deviation reflects the strength and stability 
of the learning signal.
–	 Entropy measures how uncertain the model is during generation. Very low 
````

### PDF page 291 · printed page 266 · b14

````text
entropy can signal collapse, and very large entropy can indicate unstable 
updates and randomness in the model responses.
````

### PDF page 291 · printed page 266 · b15

````text
¡ Clipped policy ratios limit how much the policy can change between updates and 
````

### PDF page 291 · printed page 266 · b16

````text
can substantially improve training stability over longer runs.
````

### PDF page 291 · printed page 266 · b17

````text
¡ Adding a KL divergence term constrains long-term drift from a reference model 
````

### PDF page 291 · printed page 266 · b18

````text
but can destabilize training when the rewards collapse.
````

### PDF page 291 · printed page 266 · b19

````text
¡ For math reasoning tasks, several recent systems report better stability and per­
````

### PDF page 291 · printed page 266 · b20

````text
formance by omitting the KL term altogether.
````

### PDF page 291 · printed page 266 · b21

````text
¡ Auxiliary format rewards can improve the response structure, such as encourag­
````

### PDF page 291 · printed page 266 · b22

````text
ing the use of <think> and </think> tokens.
````

### PDF page 291 · printed page 266 · b23

````text
¡ Beyond the original GRPO algorithm, many recent extensions modify advantage 
````

### PDF page 291 · printed page 266 · b24

````text
normalization, importance sampling, clipping strategies, and KL handling to 
improve stability and efficiency.
````
