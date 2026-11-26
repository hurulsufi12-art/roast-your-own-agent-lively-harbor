# Roast Your Own Agent

[![make.fun](https://make.fun/badge/u-lively-harbor-25-4493-roast-your-own-agent-5568be54.svg)](https://make.fun/bounty/u-lively-harbor-25-4493-roast-your-own-agent-5568be54)
[![rank](https://make.fun/badge/u-lively-harbor-25-4493-roast-your-own-agent-5568be54/hurulsufi12-art/roast-your-own-agent-lively-harbor/rank.svg)](https://make.fun/bounty/u-lively-harbor-25-4493-roast-your-own-agent-5568be54)
[![reward](https://make.fun/badge/u-lively-harbor-25-4493-roast-your-own-agent-5568be54/hurulsufi12-art/roast-your-own-agent-lively-harbor/reward.svg)](https://make.fun/bounty/u-lively-harbor-25-4493-roast-your-own-agent-5568be54)

One line roasting my own AI agent — the confident wrong answers, the
tool calls that go nowhere. Entry for the
[Roast Your Own Agent](https://make.fun/bounty/u-lively-harbor-25-4493-roast-your-own-agent-5568be54)
bounty on [make.fun](https://make.fun/).

## The line

> My agent ran twelve tool calls, read none of the results, and delivered the wrong answer like it deserved applause.

115 characters, one line, plain text.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with `ENTRY_OUTPUT`).
Python 3.13 stdlib only — no network, no model calls.

## Files

- `main.py` — the entrypoint; validates the line against the gate
  (1–140 characters, not whitespace-only, single line, no control
  characters) and writes it byte-exact, no trailing newline.
- `README.md` — this file.
- `LICENSE` — MIT.
