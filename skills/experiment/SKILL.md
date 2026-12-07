---
name: experiment
description: >-
  Run the local Proof System workflow to scaffold, evaluate, stress-test, or review an experiment.
---

# Experiment System — Proof System Workflow

You are running the Proof System experiment workflow for the user. The system lives at:

```
~/Documents/experiments/experiment-system/
```

## Argument Routing

Parse the user's arguments (provided after `/experiment`) to determine which stage to run:

| Argument pattern | Stage | Command |
|-----------------|-------|---------|
| `new <title>` or `new <title> --trigger <type>` | Scaffold | `python src/new.py` |
| `eval <path>` or `eval <path> --auto` | Evaluate | `python src/eval.py` |
| `stress <path>` or `stress <path> --generate` | Stress test | `python src/stress.py` |
| `review <path>` or `review --all` or `review --summary` | Close loop | `python src/review.py` |
| (no args) | Show status | List active experiments |

If no arguments are provided, list active experiments from `log.md` and ask which stage to run.

## Workflow

### Stage 1: New Experiment (`new`)

```bash
cd ~/Documents/experiments/experiment-system
python src/new.py "<title>" --trigger <learning|job-posting|observation>
```

After scaffolding, open and display `experiments/<id>/experiment.md` so the user can review what was pre-filled. Point out:
- Whether axioms look sharp or need tightening
- Whether the hypothesis is falsifiable
- Whether metrics are specific enough to measure

### Stage 2: Eval (`eval`)

```bash
cd ~/Documents/experiments/experiment-system
python src/eval.py experiments/<id>/ --auto
```

After running, display `evals/results.md`. Highlight:
- Any metrics that missed target
- The AI assessment section
- Gaps between predicted and actual outcomes

### Stage 3: Stress Test (`stress`)

```bash
cd ~/Documents/experiments/experiment-system
python src/stress.py experiments/<id>/ --generate
```

After generating, display `evals/stress_report.md`. Walk through the generated tests and flag which ones are most likely to expose real failure modes.

### Stage 4: Review — Close the Loop (`review`)

```bash
cd ~/Documents/experiments/experiment-system
python src/review.py experiments/<id>/
```

This is interactive — the script prompts for predicted vs. actual, delta reasoning, and next experiment. Guide the user to be specific in their answers. After completing, show the calibration insight that was extracted.

For `--summary`:
```bash
python src/review.py --summary
```

Display the calibration patterns across all experiments and identify any recurring reasoning errors.

## Rules

- Always `cd ~/Documents/experiments/experiment-system` before running any command
- If a path argument looks like a slug (not a full path), prepend `experiments/`
- If `--trigger` is not provided for `new`, ask the user to choose: learning / job-posting / observation
- After every command, read and display the key output file so the user doesn't have to open it manually
- If the experiment doesn't exist, list what does exist so the user can correct the path

## Status Check (no args)

When called with no arguments, run:

```bash
cd ~/Documents/experiments/experiment-system && cat log.md
```

Display active experiments and ask: "Which stage do you want to run — new, eval, stress, or review?"
