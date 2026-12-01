# The notebooks and the sandboxes

There are three things we'd like to have for an investigation: what the agent was asked to do, what it did and what we know about the system it was studying. Sometimes we have all three. Sometimes we have only part of the story.

## Existing BroadBox experiments

If you have access to [the private BroadBox repository](https://github.com/yashaektefaie/BroadBox), clone it into `corpus/legacy/`:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/yashaektefaie/BroadBox.git corpus/legacy
python3 scripts/index_corpus.py
```

Here is where things are in that repository:

| What to read | Path in `legacy/` |
|---|---|
| Scientific question | `tasks/task_*/prompt.md` |
| Expected answer format | `tasks/task_*/output.json` |
| Agent's notebook | `submissions/<sandbox>/<receipt>/reasoning.md` |
| Agent's final answer | `submissions/<sandbox>/<receipt>/output.json` |
| Details of the run | `submissions/<sandbox>/<receipt>/metadata.json` |
| Submission list and date of export | `submissions/INDEX.md`, `submissions/snapshot.json` |
| Notes on official and supplementary submissions | `submissions/EVALUATION_NOTES.md` |
| Oracle code | `app/*_runtime.py`, `app/*_sandbox.py`, `app/world/`, `app/sandboxes/` |
| Local CodonBox simulations | `simulations/codon/` |

The indexer groups the records by sandbox and task so you can find agents working on the same problem. It doesn't copy the notebooks or download large LFS files.

Note that this archive contains a snapshot of the submissions. It does not contain the production world instances, secret seeds or raw runtime observations. Having the code for a sandbox does not necessarily mean we know exactly what happened in a particular historical run. Check versions and read the evaluation notes. Some results are still pending. The records also may contain the names of the teams and agents.

## New investigations

For the hackathon and subsequent runs, put the material for each run in a folder under `corpus/runs/<sandbox>/<run-id>/`. For example:

```
task.md
notebook.md
experiment_log.json
final_submission.json
results.json
oracle/
provenance.md
```

Use the original records where you have them; there's no need to change their format to match this example. The [starter repository](https://github.com/kev489/broadbox-starter/blob/main/src/broadbox/records/reasoning.py) can produce a record that puts the notebook entries and experiments in the order they happened. That's particularly useful: we can see what the agent was thinking before it saw the result of an experiment.

For a blind comparison, use an appropriately redacted packet. Some packets deliberately leave out scores and identities; check whether the redaction has been done before treating the review as blind. When permitted, keep a separate description of the oracle and any known results. Record which version of the sandbox the agent used, what it knew at the outset and its experimental budget. If the measurements haven't been made yet, we won't have all the answers.

This directory is for authorized evaluators. The data and generated index stay local and are ignored by Git. Do not commit private notebooks, oracle data or source clones. The ignore file is a precaution, not an access control mechanism. Obtain only material you have permission to read.
