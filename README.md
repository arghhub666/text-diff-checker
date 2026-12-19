# Text Diff Checker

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
