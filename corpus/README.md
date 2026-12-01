# Evidence corpus (local, evaluator-only)

Keep the primary material intact. This folder is ignored by Git except for this guide. Only use source material you are authorized to inspect. The evaluator must never be the same context as the agent being investigated.

## Existing ScienceSandbox / BroadBox corpus

The private source is [yashaektefaie/BroadBox](https://github.com/yashaektefaie/BroadBox). Clone it here as `legacy/` with LFS downloads disabled unless needed. The source repo already contains:

| Evidence | Path in `legacy/` |
|---|---|
| Submission inventory and export provenance | `submissions/INDEX.md`, `submissions/snapshot.json` |
| Scientific notebooks | `submissions/<sandbox>/<receipt>/reasoning.md` |
| Final answers | `submissions/<sandbox>/<receipt>/output.json` |
| Run context / publication status | `submissions/<sandbox>/<receipt>/metadata.json` |
| Historical official/supplementary designations | `submissions/EVALUATION_NOTES.md` |
| Scientific tasks and expected outputs | `tasks/task_*/prompt.md`, `tasks/task_*/output.json` |
| Oracle implementations and sandbox definitions | `app/*_runtime.py`, `app/*_sandbox.py`, `app/world/`, `app/sandboxes/` |
| Independent local CodonBox simulation | `simulations/codon/` |

The archived source is a snapshot, not live run status. It excludes actual production world instances, secret seeds and raw runtime observations. The task prompt and oracle code may be available without the exact hidden instance or historical version. Do not fabricate an experiment history or truth key. Check whether the recorded version matches the code and task. Read the evaluation notes before interpreting an entry as official, and distinguish pending results from actual measurements.

`python3 scripts/index_corpus.py` creates an inventory grouped by sandbox and task. No LFS objects or raw notebook contents are copied or uploaded. Use native file reads to inspect the referenced records. Model/team identities may still appear in the original material; this is not a blinded export.

## New runs (including hackathon submissions)

Use an organizer-approved local directory under `runs/<sandbox>/<run-id>/` for each run. A convenient structure (not a mandatory schema) is:

```
runs/<sandbox>/<run-id>/
  task.md
  notebook.md
  experiment_log.json
  final_submission.json
  results.json
  oracle/                 # approved truth, reference data or implementation
  provenance.md            # run/task/oracle version, budget, conditions, redaction notes
```

Retain original filenames if they convey provenance. The [BroadBox starter's reasoning record](https://github.com/kev489/broadbox-starter/blob/main/src/broadbox/records/reasoning.py) already interleaves notebooks and experiments and creates a judge packet; use its exported reasoning record (Markdown or JSON) instead of trying to reconstruct a run. Judge packets may intentionally omit quantitative scores and identities; keep these separations when reviewing blind, and never assume redaction was performed. Where authorized, a separate oracle description and score file can support truth-informed evaluation.

If possible, keep agent-visible evidence distinct from evaluator-only evidence; note which was available and when. Actual measurements or a truth key may not exist for wet-lab or pending evaluations. If needed, use references rather than duplicating restricted files.

No raw notebooks, corpus clones, truth keys or analysis outputs should be committed by default. The `.gitignore` is a safeguard, not access control. Authorized collaborators each obtain their own approved copy of the source material.
