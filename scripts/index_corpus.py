#!/usr/bin/env python3
"""Index an authorized local BroadBox clone. No network calls or notebook execution."""
import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def field(value):
    return str(value if value is not None else "unknown").replace("|", "\\|").replace("\n", " ").replace("\r", " ")


def git_revision(directory):
    try:
        return subprocess.check_output(
            ["git", "-C", str(directory), "rev-parse", "HEAD"],
            text=True, stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown (not a Git checkout)"


def index(source, output):
    source = source.resolve()
    output = output.resolve()
    submissions = source / "submissions"
    if not submissions.is_dir():
        raise SystemExit(f"No submissions directory in {source}; see corpus/README.md.")
    # Relative paths keep the generated local index portable within a workspace.
    import os
    def link(file):
        if not file.is_file():
            return "—"
        path = os.path.relpath(file, output.parent).replace(os.sep, "/")
        from urllib.parse import quote
        return f"[{file.name}]({quote(path, safe='/')})"

    rows, warnings = [], []
    for meta in sorted(submissions.glob("*/*/metadata.json")):
        try:
            m = json.loads(meta.read_text(encoding="utf-8"))
            if not isinstance(m, dict):
                raise ValueError("metadata must be an object")
        except (OSError, ValueError) as exc:
            warnings.append(f"{meta.relative_to(source)}: {exc}")
            continue
        d = meta.parent
        task = m.get("task_id")
        # Task IDs are data, not paths: only accept simple names for local links.
        import re
        prompt = (source / "tasks" / f"task_{task}" / "prompt.md"
                  if isinstance(task, str) and re.fullmatch(r"[a-zA-Z0-9_.-]+", task) else None)
        rows.append((field(m.get("sandbox_id", d.parent.name)), field(task),
                     field(d.name), field(m.get("task_version")), field(m.get("status")),
                     link(d / "reasoning.md"), link(d / "output.json"), link(meta),
                     link(prompt) if prompt is not None else "—"))
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    lines = ["# Local notebook index", "", f"Source commit: `{git_revision(source)}`",
             f"Records: {len(rows)}; notebooks present: {sum(r[5] != '—' for r in rows)}.",
             "", "This inventory is not a determination of eligibility or publication permission. "
             "Records are not necessarily blinded or complete. Review the source metadata, "
             f"{link(submissions / 'EVALUATION_NOTES.md')} and {link(submissions / 'snapshot.json')}.", ""]
    last = None
    for row in rows:
        group = (row[0], row[1])
        if group != last:
            lines += ["", f"## {group[0]} / {group[1]}", "",
                      "| Receipt | Task version | Status | Notebook | Answer | Context | Prompt |",
                      "|---|---|---|---|---|---|---|"]
            last = group
        lines.append("| " + " | ".join(row[2:]) + " |")
    if warnings:
        lines += ["", "## Read errors (records skipped)", ""] + [f"- {w}" for w in warnings]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(rows), len(warnings)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "corpus" / "legacy")
    parser.add_argument("--output", type=Path, default=ROOT / "corpus" / "INDEX.md")
    args = parser.parse_args()
    count, warnings = index(args.source, args.output)
    print(f"Indexed {count} records ({warnings} read errors): {args.output}")
