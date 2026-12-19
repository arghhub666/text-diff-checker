---
name: text-diff-checker
description: Compare two versions of a text and report exactly what was added, removed, and changed, line by line and word by word. Use when someone has an old and a new draft, policy, contract, price list, or config file and wants to know what actually changed, optionally ignoring spacing or capitalisation, with a unified diff they can share.
---

# Text Diff Checker

Two drafts of the same document, and one question: what changed?
Reading both side by side and hoping your eyes catch it is how a
changed number slips through. This skill compares the two texts
mechanically, then explains the result in plain words.

## When to use this

- A policy, terms page, contract, or price list was updated and
  someone needs the list of changes, not a shrug.
- An editor sent back a revised draft and the writer wants to see
  every edit before accepting it.
- Two config files, lists, or exports should match and do not.
- A "small change" needs checking before it is published or signed.

Do not use it to judge which version is better, or whether a change
is legally safe. It reports what differs. Deciding what the
difference means stays with the reader.

## How to work

1. **Get both texts in full.** Ask which one is the older version.
   If the user pastes text, save each version to its own file exactly
   as pasted. Do not tidy spelling, spacing, or line breaks first.
   Tidying hides the very changes being looked for.
2. **Ask about noise, briefly.** Should capitalisation count? Extra
   spaces? Blank lines? Default to counting everything, and say so.
   If the user says only the wording matters, use the ignore options.
3. **Run the script** (below). It counts added, removed, and changed
   lines, names the words that went in and out of each edited line,
   and prints a unified diff.
4. **Report in this order:**
   - The headline counts: lines added, removed, changed, and how
     similar the two versions are.
   - Each change in plain words, most important first. Numbers,
     dates, prices, and names deserve to be called out by name,
     because those are the edits people miss.
   - The unified diff, if the user wants something shareable.
5. **Say what did not change** when that is the real question, for
   example "the returns window is still 30 days in both versions."

## The script

`scripts/textdiff.py` needs only Python 3 and its standard library.

```bash
python3 scripts/textdiff.py old.txt new.txt
python3 scripts/textdiff.py --ignore-case --ignore-whitespace old.txt new.txt
python3 scripts/textdiff.py --ignore-blank-lines --context 1 old.txt new.txt
python3 scripts/textdiff.py --json old.txt new.txt
```

Options:

- `--ignore-case` treats "Hello" and "hello" as the same line.
- `--ignore-whitespace` ignores spacing differences inside a line.
- `--ignore-blank-lines` skips empty lines in both files.
- `--context N` sets how many unchanged lines surround each change
  in the unified diff. Default 3.
- `--no-diff` prints the summary and word changes only.
- `--json` prints counts, per-line edits with words in and out, and
  the diff lines, for another tool to consume.

Exit codes: 0 means no differences after any ignore options, 1
means differences were found, 2 means a file could not be read.

## Example

Input: two versions of a shop delivery policy, 8 lines each. In the
newer one, dispatch went from two business days to one, standard
delivery from 3 to 5 days down to 2 to 4, an express option was
added, refunds gained a 7 day window, and free gift wrapping was
dropped.

The script reported:

```text
Lines: 8 -> 8
Added: 1   Removed: 1   Changed: 3
Similarity: 50.0%

Line 3 changed:
  - Orders ship within two business days.
  + Orders ship within one business day.
  words out: two, days.
  words in:  one, day.
Line 5 added: Express delivery is available at checkout.
Line 7 removed: Gift wrapping is free on request.
```

A good report to the user then reads: "Three lines changed, one was
added, one was removed. Dispatch is faster (two days to one) and
standard delivery improved from 3 to 5 days to 2 to 4. Express
delivery is new. Refunds now promise a 7 day window. Free gift
wrapping is gone. The 30 day returns window did not change."

## Reading the result

- A **changed** line is an old line paired with a new line in the
  same spot. The words in and out show what moved inside it.
- **Added** and **removed** lines have no counterpart. A paragraph
  that was moved, not edited, can show up as one removal plus one
  addition. Check for that before reporting a deletion.
- **Similarity** is the share of lines the two versions have in
  common, as a rough size of the edit. It is not a quality score.
- Punctuation sticks to words, so "method." and "method" count as
  different words. That is usually what you want in a policy check.

More detail, including how to read a unified diff hunk by hunk, is
in `references/reading-a-diff.md`.

## Honest limits

- It compares text, not meaning. "Ship within one day" and "dispatch
  next working day" read as a full change even though they agree.
- Reordered paragraphs look like deletions plus additions. The
  script does not detect moves.
- Very large files work, but the word-level detail gets long. Use
  `--no-diff` or `--json` and summarise by section.
- It reads plain text. For Word or PDF files, extract the text
  first, and expect layout noise such as page numbers and headers
  to appear as changes.
- Nothing is uploaded anywhere. The comparison runs locally.

## Troubleshooting

- **Everything shows as changed.** The two files probably use
  different line endings or one was re-wrapped. Try
  `--ignore-whitespace`, and check whether paragraphs became single
  long lines in one version.
- **A change you can see is missing.** An ignore option is hiding
  it. Re-run without options and compare the counts.
- **Exit code 2.** A file path is wrong or unreadable. The error
  message names the file.
- **The diff is huge but the edit was small.** One inserted line
  early in a numbered list renumbers everything after it. Report
  the insertion, not fifty changed lines.
