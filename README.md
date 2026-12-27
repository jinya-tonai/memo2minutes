# memo2minutes

An Agent Skill for Claude Code that turns an iPhone Voice Memo transcript plus meeting materials in a folder into structured meeting minutes — summary, decisions, action items with owners and due dates, discussion points, and open items. A glossary grows with every meeting, fixing recurring speech-to-text misrecognitions and standardizing names and technical terms, so minutes get faster and more accurate over time.

Japanese version: [README.ja.md](README.ja.md)

Search terms: meeting minutes generator, voice memo to meeting minutes, transcript to minutes, Claude Code skill, Agent Skills, meeting notes automation.

## Install

For Claude Code, clone into your skills folder.

```bash
# Personal
git clone https://github.com/jinya-tonai/memo2minutes ~/.claude/skills/memo2minutes

# Per project
git clone https://github.com/jinya-tonai/memo2minutes .claude/skills/memo2minutes
```

Any runtime that reads Agent Skills `SKILL.md` frontmatter (name / description / allowed-tools) can use the same layout.

## How to use

### 1. Prepare a data repository

Transcripts and minutes live in a separate data folder, not in the skill itself. The default convention is `~/workspace/memo2minutes/`. It contains client names and meeting content, so keep it out of public repositories.

Copy the bundled scaffolding in once.

```bash
mkdir -p ~/workspace/memo2minutes
cp -r templates scripts glossary ~/workspace/memo2minutes/
```

### 2. Create a meeting folder and add materials

```bash
python3 scripts/new_meeting.py --root ~/workspace/memo2minutes --title "Weekly sync"
# -> ~/workspace/memo2minutes/meetings/2026-12-28_Weekly-sync/
```

Put these in the folder:

| File | Contents |
|---|---|
| `transcript.txt` | The iPhone Voice Memo transcript. Open the memo, copy the transcript, paste it here |
| `materials/` | Meeting materials. PDF, slides, spreadsheets, notes, any format |
| `meta.yaml` | Title, date, participants, as far as you know (a template is created for you) |

### 3. Ask the agent

Pass the folder path with one line.

> Turn `~/workspace/memo2minutes/meetings/2026-12-28_Weekly-sync/` into minutes

### 4. Get minutes.md

A `minutes.md` is generated in the same folder with this structure:

- Summary (up to 3 lines)
- Decisions (only what was actually decided, never proposals or ideas under discussion)
- Action items (owner and due date; anything undecided is written as "owner TBD" or "due date TBD", never guessed)
- Discussion points
- Open items and carry-overs
- Terms and things to confirm (passages the transcript left ambiguous stay here in their original wording)

New glossary candidates found in the meeting are reported back to you.

## How the glossary grows

```
New terms and misrecognition pairs
  -> stored as candidates in glossary/candidates.md (unconfirmed)
  -> confirmed by you, or backed by an official spelling in the materials
  -> promoted into glossary/glossary.yaml (confirmed)
  -> misrecognitions are fixed automatically from the next meeting on
```

- `glossary/glossary.yaml` is the source of truth for confirmed terms. Each entry carries the canonical term, reading, aliases, misrecognition patterns, a one-line definition, context, first-seen date, and a use count
- When a transcript and the materials disagree on a name, product name, or number, the materials win on spelling
- What was actually decided in the meeting always follows the transcript

Glossary helper:

```bash
python3 scripts/glossary.py --root ~/workspace/memo2minutes list
python3 scripts/glossary.py --root ~/workspace/memo2minutes search snowflake
python3 scripts/glossary.py --root ~/workspace/memo2minutes check transcript.txt
```

## Repository layout

```
SKILL.md          # The skill itself (frontmatter + procedure)
templates/
  minutes.md      # Minutes template
scripts/
  new_meeting.py  # Scaffold a meeting folder (--root points at the data repository)
  glossary.py     # Glossary search and misrecognition check
glossary/
  glossary.yaml   # Confirmed glossary (seed data)
  candidates.md   # Where new term candidates collect
examples/
  sample-meeting/ # Anonymized sample (matching transcript and minutes)
```

## Notes

- This repository holds only the skill. Real transcripts and minutes are managed in a separate local repository and never committed here
- The skill does not transcribe audio. Transcription happens in the iPhone Voice Memos app, and the text is passed in
- Minutes are never sent externally or turned into tasks unless you ask for that separately

See `examples/sample-meeting/` for a worked example.
