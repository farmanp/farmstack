# farmstack

Farmstack collects Studio skills for Codex and Claude Code. Each Studio combines conversation with working artifacts that evolve as you go.

| Skill | When I use it |
| --- | --- |
| [studio-maker](skills/studio-maker/SKILL.md) | Design a conversational AI Studio and generate its portable starting prompt |
| [data-storytelling-studio](skills/data-storytelling-studio/SKILL.md) | Investigate evidence, refine charts, and develop a data story for an audience |

## Try one in a project

From the farmstack root, set the target project and choose a client. This copies the full skill and skips an existing installation.

```sh
project=/absolute/path/to/project
dest="$project/.agents/skills"  # Claude Code uses "$project/.claude/skills"
skill=studio-maker
test -d "$project" && mkdir -p "$dest" &&
  test ! -e "$dest/$skill" && test ! -L "$dest/$skill" &&
  cp -R "skills/$skill" "$dest/"
```

Start a session in the target project and try “Use $studio-maker to design a Studio for rehearsing a conference talk.” Copies are independent of this checkout.

## Studio Maker

Invoke `$studio-maker` in Codex or `/studio-maker` in Claude Code. Describe your objective to get a short preview and a portable starting prompt. Refine the design in conversation or paste the prompt into a fresh chat to launch the Studio.

## Add a Studio

Create `skills/<name>/SKILL.md` with a lowercase, hyphenated folder name matching the YAML name. Describe the objective, how the working artifacts evolve, and when the work is complete. Run `ruby scripts/check.rb` and try a realistic request.

## Origins

The layout draws on [Anthropic Skills](https://github.com/anthropics/skills) and [OpenAI Skills](https://github.com/openai/skills). The initial snapshot comes from my local agent skills directory.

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
