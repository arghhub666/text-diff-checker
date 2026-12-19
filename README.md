# Text Diff Checker

[![CI](https://github.com/arghhub666/text-diff-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/arghhub666/text-diff-checker/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Agensi](https://img.shields.io/badge/Agensi-free_skill-7c3aed)](https://agensi.io/skills/text-diff-checker)

A free AI-agent skill that compares two versions of a text and
reports exactly what changed, line by line and word by word.

Get it on Agensi: https://agensi.io/skills/text-diff-checker

## What it does

- Counts added, removed, and changed lines between two texts
- Shows the words that went in and out of each edited line
- Ignores spacing, capitalisation, or blank lines when asked
- Prints a unified diff you can paste into a message or a ticket
- Reports how similar the two versions are, as a percentage
- Runs locally with a small Python script, nothing is uploaded

## Example

Two 8-line versions of a shop delivery policy. The checker reported
3 changed lines, 1 added, 1 removed, similarity 50.0%:

```text
Line 3 changed:
  - Orders ship within two business days.
  + Orders ship within one business day.
  words out: two, days.
  words in:  one, day.
Line 5 added: Express delivery is available at checkout.
Line 7 removed: Gift wrapping is free on request.
```

The 30 day returns line did not change, and the report says so.

## How it works

Give your agent both texts and say which one is older. It saves each
version exactly as given, asks whether spacing and capitalisation
count, runs the included script, and reports the changes in plain
words, numbers and dates first.

## Limits, stated plainly

- It compares text, not meaning. A reworded sentence counts as a
  change even when it says the same thing.
- A moved paragraph shows up as a removal plus an addition.
- Plain text only. Word and PDF files need their text extracted
  first, and layout noise can appear as changes.

## Price

Free on Agensi.

## What's inside

This repository contains the complete free skill package:

- `SKILL.md`
- `scripts/textdiff.py`
- `references/reading-a-diff.md`
- `LICENSE` - MIT License
- `.github/workflows/ci.yml` - automated checks that run on every push

The same skill is also listed for free on Agensi: https://agensi.io/skills/text-diff-checker

## License

[MIT](LICENSE). Copyright (c) 2026 ARGH.
