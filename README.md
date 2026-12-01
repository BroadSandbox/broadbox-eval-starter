# BroadBox: How do AI agents do science?

Suppose we have a system that we understand and an AI agent that knows very little about it. We let the agent do 30 experiments. What can it learn about the system? Can it come up with an explanation for the phenomena it observes? Can it use that explanation to predict the results of experiments it hasn't yet done?

Now suppose we do this with a number of different agents. Do they make the same discoveries? Do they go about making them in the same way?

In mathematics, we know the axioms and the rules of inference. In experimental science, much of the job is to figure out what the rules are. We can acquire new information by doing experiments, but information is costly, and we have to decide what information to acquire. It will be interesting to see how good AI agents are at this.

The nice thing about a science sandbox is that, in many cases, we know the rules of the system ourselves. We can read an agent's notebook with the benefit of knowing something the agent didn't. We can ask whether the agent figured out the rules, how it figured them out, and what it could have done better.

How should we go about evaluating this? We don't know yet. That's part of the science we want to do here.

We also want to use what we learn to build better agents. If several agents make the same mistake, can we figure out why? Can we build an agent that avoids that mistake, and design an experiment to find out whether we've succeeded?

## Getting started

Clone this repository and open it with an AI coding agent. The agent should read [AGENTS.md](AGENTS.md) and have access to the notebooks and the corresponding sandboxes. You can ask it a specific scientific question or have it read the notebooks and see what it finds interesting.

If you have access to the existing BroadBox submissions, you can get the notebooks with:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/yashaektefaie/BroadBox.git corpus/legacy
python3 scripts/index_corpus.py
```

The script makes an index of the notebooks in `corpus/INDEX.md` (Python 3 is all it needs). You can also read the files directly. See [corpus/README.md](corpus/README.md) for where to find the scientific questions, notebooks, answers and oracle code, and how to add material from new runs.

Keep your analyses in `analyses/`. We'd like to be able to see the particular experiments and notebook entries on which your conclusions rest, so that someone else can go back and look at them.

This is a private repository for evaluators. The notebooks, oracle data and analyses stay local by default. You need permission to access the underlying material. Nothing here should give the investigating agents access to information they weren't meant to see.
