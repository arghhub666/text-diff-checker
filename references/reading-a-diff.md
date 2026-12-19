# Reading a Diff Without Guessing

A unified diff is the format programmers use to share changes. It is
worth reading correctly, because it is often the artefact a team
keeps as the record of what changed.

## The header

```text
--- policy-old.txt
+++ policy-new.txt
```

The `---` line names the older file, the `+++` line the newer one.
Every `-` line below comes from the old file, every `+` line from
the new file.

## A hunk

```text
@@ -3,4 +3,5 @@
-Orders ship within two business days.
-Standard delivery takes 3 to 5 days.
+Orders ship within one business day.
+Standard delivery takes 2 to 4 days.
+Express delivery is available at checkout.
 Returns are accepted within 30 days.
```

- `@@ -3,4 +3,5 @@` means: starting at line 3 of the old file, this
  block covers 4 old lines; starting at line 3 of the new file, it
  covers 5 new lines.
- Lines starting with `-` were removed or replaced.
- Lines starting with `+` were added or are the replacement.
- Lines starting with a space are context. They are unchanged and
  are only there so the reader can find the spot.
- A block with more `+` than `-` lines grew. More `-` than `+`
  shrank. Equal numbers usually mean lines were edited in place.

## Changed, added, removed

The summary counts in this skill pair up lines inside each changed
block. If a block has two old lines and three new lines, that is two
changed lines and one added line. That pairing is a reading aid, not
a fact about how the author edited. When the pairing looks wrong,
for example a moved paragraph, say so in the report instead of
repeating the counts blindly.

## Word level detail

Inside a changed line, the script lists the words that left and the
words that arrived:

```text
words out: two, days.
words in:  one, day.
```

Punctuation stays attached to its word. A change from "method." to
"method" shows up, which matters in contracts and policies, and is
noise in casual drafts. Mention it only when it could matter.

## What to call out first

When reporting changes to a person, lead with the edits that carry
consequences:

1. Numbers: prices, quantities, deadlines, percentages.
2. Names and dates.
3. Added or removed commitments, such as a dropped free service.
4. Wording polish with no change in meaning, grouped in one line.

That order matches how readers actually use a diff: they are
checking whether anything important moved while they were not
looking.
