# Studio Maker behavioral evals

## Live end-to-end suite

Run from the repository root with a ChatGPT-authenticated Codex CLI and Python 3.9+. This consumes Codex usage. Use a new directory outside the repository for each run.

~~~sh
python3 evals/live.py /tmp/studio-trial-01
python3 evals/live.py /tmp/studio-trial-02 --compare /tmp/studio-trial-01/scorecard.json
~~~

Eight fresh CLI sessions exercise two paths. A generated Experimentation package handles three studies and a correction after context loss. A new event Studio handles a reading, a time cut and a separate workshop. The runner passes the package location and requested file names explicitly. This tests instructed launch, not automatic skill discovery. Targets have normal CLI workspace sandbox access. Use synthetic inputs only. This is not a security sandbox for hostile skills.

The runner snapshots sessions before corrections, validates saved schemas and relationships, checks revision prefixes, compares file hashes and inspects whether both packages survived reuse. A ninth read-only invocation grades final responses against separate criteria. The reviewer is a fresh context on the same model family and can make mistakes. Inspect the quotes and saved files. A matching quote verifies attribution only.

The report separates deterministic checks, reviewer verdicts and execution errors. Missing evidence, unclear grades or failures return nonzero. Use --grade-only on a completed evidence directory to rerun the judge and overwrite its scorecard. Keep raw logs private. They can include local paths and tool output. Repeated runs can vary. The manual suite below covers additional domains.

## Manual suite

Run from the repo root with Python 3.9+. The runner is offline. A human operates the target agent and a reviewer scores its actual responses. No model credentials or API calls are needed by the runner.

~~~sh
python3 evals/run.py list
runs=$(mktemp -d)
run="$runs/reuse.json"
python3 evals/run.py start "$run" --case reuse --source "Codex, model and commit here"
~~~

Use a fresh chat and empty working directory per case, with the target skill installed. Send only the printed turn. Keep the same chat within a case. Save the complete answer in reply.txt outside the repository and retain copies of changed artifacts after each turn. Run the following command for each answer. It emits the next turn or signals review. Use next instead of record without --reply to resume.

~~~sh
python3 evals/run.py record "$run" --reply "$runs/reply.txt"
python3 evals/run.py review "$run"
python3 evals/run.py report "$runs"
~~~

Use a different JSON filename per trial. Keep only run JSON files in the report directory. For review, cite a verbatim excerpt and explain the judgment, including artifact paths and revisions for state claims. Mark unobservable behavior unobserved. Excerpts are checked for presence. Semantic judgments belong to the reviewer. Any miss fails a case. Missing evidence leaves it incomplete. Report exits nonzero unless all cases were run and all trials passed.

Keep reserved prompts and checks outside the target's context. They are public regression cases, not a secret benchmark. Use independent reviewers and fresh unseen cases for generalization claims. For reference-choice supply the original V1 brief as context or an equivalent request to demonstrate Studio Maker with Data Storytelling as the first reference.

## Historical baseline

~~~sh
python3 evals/run.py report evals/baseline
python3 -m unittest discover -s evals
~~~

The first command intentionally exits 1. The original Rider Bulletin response is an observed failure, preserved as an excerpt for retrospective scoring. It is not a result for the current implementation. The second command checks the harness with fixtures. Keep historical, synthetic and fresh agent results separate.

## Studio Maker launch

With Playwright and Chrome available, run `node evals/launch.cjs`. This exercises the launch fragment at 320px, including all three example previews, custom requests, the text fallback and resume. The host message bridge is simulated. Separately, open a fresh Codex desktop chat and send only `$studio-maker`. Confirm the launcher appears and submitting a choice advances to design without repeating the launcher.
