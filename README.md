<img src="assets/banner.svg" alt="Scattered notes in many colors settle into a tidy crescent moon, sorted by color." width="100%">

# Dreaming for agents

A nightly job that rereads an agent's past sessions and rewrites its memory, so the next session starts from facts that are current, merged and easy to find.

Built with Python, [LangChain](https://docs.langchain.com/) and Claude Haiku 5.5.

## Why

Agents that only add to their memory end up remembering the wrong things. Old facts sit next to the new ones that replaced them, the same fact is saved ten times, and useful details get buried.

Dreaming is a separate pass that runs once the sessions are over. It:

- replaces stale facts with the newest evidence, and keeps the old one as a dated "Previously" note
- merges duplicates into one file per topic
- pulls out details that only appeared in tool output, such as error messages and defaults
- rebuilds an index, so a new session can open the two or three files it needs

The result is a folder of small Markdown files. There is no database and there are no embeddings.

## How it works

The dream is a map-reduce over session transcripts:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map-reduce-dark.png">
  <img src="assets/map-reduce-light.png" alt="Each session goes to its own analyzer, all in parallel. They write to a rough shared memory folder, which a single organizer turns into a clean, indexed one." width="736">
</picture>

1. **Map.** Each transcript gets its own analyzer agent, and they run in parallel. An analyzer reads the session, checks what memory already says, and updates the shared folder.
2. **Reduce.** One organizer agent then works alone on the whole folder. It merges overlapping files, resolves conflicts by date, repairs links and rebuilds `_index.md`.
3. **Read.** A new session gets the index in its prompt and read-only access to the files.

`dream.py` wraps this so that it can run unattended:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/nightly-run-dark.png">
  <img src="assets/nightly-run-light.png" alt="The nightly run takes the lock, finds new sessions, snapshots memory, dreams, scans for secrets, runs the optional eval gate and keeps the result. If every analyzer fails, a secret is found or the score drops, it rolls back to the snapshot." width="736">
</picture>

- Agents only get the file tools in `MemoryStore`. They have no shell and no network access, and paths outside the memory folder are refused.
- Only the organizer can delete files, and the reader can't write at all.
- Every dream is a commit in `memory.git`, a git history kept outside the folder the agents can reach.
- Sessions whose analyzer failed are retried on the next run.

## Project structure

```text
dreaming-agents/
├── dream.py             # runs one dream, by hand or from cron
├── evaluate.py          # compares no memory, raw transcripts and dreamed memory
├── ask.py               # asks the reader two sample questions
├── src/
│   ├── config.py        # paths, dataset and model name
│   ├── prompts.py       # every prompt in one place
│   ├── transcripts.py   # loads the session logs
│   ├── memory.py        # the memory folder and the tools agents use on it
│   ├── analyzer.py      # map: one agent per transcript
│   ├── organizer.py     # reduce: one agent for the whole folder
│   ├── workflows.py     # runs the map, then the reduce
│   ├── consumer.py      # a fresh session that answers from memory
│   ├── judge.py         # grades an answer against the reference
│   ├── evaluation.py    # asks and grades all the questions
│   ├── nightly.py       # the unattended run, with its checks and rollback
│   ├── snapshots.py     # git history for the memory folder
│   └── safety.py        # looks for leaked secrets
├── data/                # transcripts and eval questions, one folder per dataset
├── memory/              # what the dream produces (a finished example is included)
├── runs/                # which sessions are processed, and eval results
└── assets/              # images used in this README
```

## Getting started

You need:

- macOS or Linux (the run lock uses `fcntl`, which Windows doesn't have)
- Python 3.15 or newer, and [uv](https://docs.astral.sh/uv/)
- git
- an [Anthropic API key](https://console.anthropic.com/)

```bash
git clone https://github.com/sofianbayed/dreaming-agents.git
cd dreaming-agents
uv sync
echo "ANTHROPIC_API_KEY=your-key" > .env
```

`.env` is ignored by git. Every script except `dream.py --dry-run` calls the Claude API, which costs money.

## Usage

### Run a dream

The repo ships with a finished memory, so `dream.py` will first tell you there is nothing new. To build the memory yourself, clear the example and start over:

```bash
rm -rf memory runs/dream_state.json
uv run dream.py --dry-run     # list the sessions it would process, without calling the API
uv run dream.py --max-new 3   # start with the three oldest
uv run dream.py               # process the rest
```

| Option | What it does |
| --- | --- |
| `--dry-run` | Lists the new sessions and stops |
| `--max-new N` | Processes at most N new sessions, oldest first |
| `--gate` | Runs the eval on the new memory and rolls back if it scores worse than the last accepted run. The first gated run sets the baseline |
| `--tolerance N` | How many extra misses the gate accepts (default 0) |

### Ask questions from memory

```bash
uv run ask.py
```

The two sample questions are written in `ask.py`. Edit them to ask your own.

### Run the eval

```bash
uv run evaluate.py
uv run evaluate.py --setups raw_transcripts dreamed
```

This prints one line per setup and writes every answer, with the judge's reasoning, to `runs/eval/results.json`.

### See what a dream changed

```bash
git --git-dir=memory.git log --oneline
git --git-dir=memory.git diff HEAD~1 HEAD
```

`memory.git` is created by your first dream and isn't part of this repo.

### Run it every night

```cron
0 3 * * * cd /path/to/dreaming-agents && uv run dream.py --gate >> runs/dream.log 2>&1
```

Cron has a minimal `PATH`, so you may need the full path to `uv`.

## Results

Ten questions about the `tidewick` dataset, answered by a fresh agent with at most four tool calls per question and graded by a second model:

| Setup | Correct | Tokens to answer all ten |
| --- | --- | --- |
| No memory | 0 / 10 | 2,069 |
| Raw transcripts | 8 / 10 | 188,166 |
| Dreamed memory | 10 / 10 | 68,905 |

This is a small test on one project, and scores move by a point or so between runs. The no-memory row comes from an earlier run. The tokens spent on the dream itself aren't included.

## Datasets

Both datasets are fictional.

- **`tidewick-coding-agent`** (default): ten sessions of a coding agent working on a small Python project that predicts tides, plus a page of maintainers' notes. Some facts change partway through, and others only show up in tool output. The transcripts come from [Anthropic's Claude cookbooks](https://github.com/anthropics/claude-cookbooks), used under the MIT license (see `data/tidewick-coding-agent/NOTICE`).
- **`maya`**: 33 everyday assistant conversations with one person who moves from London to New York.

### Use your own transcripts

1. Put your logs in `data/<your-dataset>/transcripts/` and point `DATASET_DIR` in `src/config.py` at that dataset.
2. If the format differs, subclass `TranscriptLoader` in `src/transcripts.py`, implement `parse`, and use your class in `src/nightly.py`. Dates matter, because they decide which fact is newer.
3. Adapt the prompts in `src/prompts.py`. They currently talk about software projects.
4. For the eval and `--gate`, add an `eval_questions.json` with the same fields as the existing one.
5. Clear `memory/` and `runs/dream_state.json` before the first run, so the datasets don't mix.

## Limitations

- The organizer rereads the whole folder on every run, which is fine for tens of files but not for thousands.
- Failed runs are only printed. There are no alerts.
- The secret scan is a list of regex patterns, so it can miss things. Don't feed it transcripts you couldn't afford to leak.
- Ten questions will catch a disaster, but probably not a slow decline.
