# farmstack

My working collection of agent skills for Codex and Claude Code.

| Skill | When I use it |
| --- | --- |
| [data-storytelling-studio](skills/data-storytelling-studio/SKILL.md) | Investigate evidence, refine charts, and develop a data story for an audience |
| [system-analyzer](skills/system-analyzer/SKILL.md) | Map an unfamiliar system and identify gaps |
| [arch-doc](skills/arch-doc/SKILL.md) | Document architecture from a codebase |
| [spec-writer](skills/spec-writer/SKILL.md) | Turn a feature idea into a PRD |
| [ticket-templates](skills/ticket-templates/SKILL.md) | Break work into stories, bugs, infrastructure tasks, or spikes |
| [experiment](skills/experiment/SKILL.md) | Run Proof System experiments using the separate checkout at `~/Documents/experiments/experiment-system/` |
| [papercraft](skills/papercraft/SKILL.md) | Build paper dioramas, animations, and interactive scenes |

## Try one in a project

From the farmstack root, set the target project and choose a client. This copies the full skill and skips an existing installation.

```sh
project=/absolute/path/to/project
dest="$project/.agents/skills"  # Claude Code uses "$project/.claude/skills"
skill=arch-doc
test -d "$project" && mkdir -p "$dest" &&
  test ! -e "$dest/$skill" && test ! -L "$dest/$skill" &&
  cp -R "skills/$skill" "$dest/"
```

Start a session in the target project and try “Use arch-doc to trace a request from the entry point to storage. Cite the files you used.” Copies are independent of this checkout.

## Add a skill

Create `skills/<name>/SKILL.md` with a lowercase, hyphenated folder name matching the YAML name. For example,

```markdown
---
name: release-notes
description: Draft user-facing release notes from a Git tag range.
---

Group changes by user impact. Link each entry to its commit and flag breaking changes.
```

Keep the main instructions short. Load detailed examples from `references/` as needed, put repeatable tools in `scripts/`, and store templates in `assets/`. Run `ruby scripts/check.rb` to check metadata and a nonempty body. Then try a realistic request and a similar request that should select a different skill.

## Origins

The layout draws on [Anthropic Skills](https://github.com/anthropics/skills) and [OpenAI Skills](https://github.com/openai/skills). The initial snapshot comes from my local agent skills directory. Papercraft 0.7.0 credits xikhar and declares MIT in its metadata. The [upstream license](skills/papercraft/LICENSE) is included.

## Data Storytelling Studio

Invoke `$data-storytelling-studio` in Codex or `/data-storytelling-studio` in Claude Code. Start with a question or dataset. The skill works in conversation, using Data for analysis and Visualize for inline interactions where installed. Without those plugins it uses available analysis tools and native chat output.

Try “Resume the airline investigation and let me compare routes here.” Then ask “What changes if we use the old schedule?” The skill reuses the evidence and returns an updated comparison in chat.

### Optional standalone editor

Ask explicitly for the local editor to use it. The editor supports local revisions, source-linked findings, visual alternatives and a reader edition. Its built-in views compare two periods or groups. Other analysis and visualization formats use the host's tools.

For a manual session, run these commands from the repository root with Python 3.9 or newer. Keep story files in a separate workspace.

```sh
studio="$PWD/skills/data-storytelling-studio/scripts/studio.py"
mkdir -p "$HOME/studio-stories"
cd "$HOME/studio-stories"
python3 "$studio" new transit.json "Which lines got faster?"
python3 "$studio" open transit.json
```

Open the printed local URL. Add sources and observations in Evidence, write a finding in Narrative, then add a chart in Visuals. Save before closing. Run the open command again to resume. See the [operating guide](skills/data-storytelling-studio/references/operations.md) for CSV preparation, revisions, review and export.

Run `python3 skills/data-storytelling-studio/scripts/test_studio.py` from the repository root to test validation, persistence and calculations.
