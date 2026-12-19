#!/usr/bin/env python3
"""Compare two text files line by line and word by word.

Standard library only. Prints a change summary, the word-level
changes inside edited lines, and a unified diff.

Exit codes: 0 = no differences (after any ignore options),
1 = differences found, 2 = could not read a file.
"""
import argparse
import difflib
import json
import re
import sys


def normalise(line, ignore_case, ignore_whitespace):
    text = line.rstrip("\n")
    if ignore_whitespace:
        text = re.sub(r"\s+", " ", text).strip()
    if ignore_case:
        text = text.lower()
    return text


def load(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read().splitlines()


def word_changes(old, new):
    """Return (removed_words, added_words) between two lines."""
    old_words = old.split()
    new_words = new.split()
    matcher = difflib.SequenceMatcher(a=old_words, b=new_words, autojunk=False)
    removed, added = [], []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ("delete", "replace"):
            removed.extend(old_words[i1:i2])
        if tag in ("insert", "replace"):
            added.extend(new_words[j1:j2])
    return removed, added


def compare(old_lines, new_lines, args):
    old_keys = [normalise(l, args.ignore_case, args.ignore_whitespace)
                for l in old_lines]
    new_keys = [normalise(l, args.ignore_case, args.ignore_whitespace)
                for l in new_lines]
    if args.ignore_blank_lines:
        old_pairs = [(k, l) for k, l in zip(old_keys, old_lines) if k.strip()]
        new_pairs = [(k, l) for k, l in zip(new_keys, new_lines) if k.strip()]
        old_keys = [k for k, _ in old_pairs]
        old_lines = [l for _, l in old_pairs]
        new_keys = [k for k, _ in new_pairs]
        new_lines = [l for _, l in new_pairs]

    matcher = difflib.SequenceMatcher(a=old_keys, b=new_keys, autojunk=False)
    added = removed = changed = 0
    edits = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        old_block = old_lines[i1:i2]
        new_block = new_lines[j1:j2]
        pairs = min(len(old_block), len(new_block))
        changed += pairs
        removed += len(old_block) - pairs
        added += len(new_block) - pairs
        for offset in range(pairs):
            gone, came = word_changes(old_block[offset], new_block[offset])
            edits.append({
                "old_line": i1 + offset + 1,
                "new_line": j1 + offset + 1,
                "old": old_block[offset],
                "new": new_block[offset],
                "words_removed": gone,
                "words_added": came,
            })
        for offset in range(pairs, len(old_block)):
            edits.append({"old_line": i1 + offset + 1, "new_line": None,
                          "old": old_block[offset], "new": None,
                          "words_removed": old_block[offset].split(),
                          "words_added": []})
        for offset in range(pairs, len(new_block)):
            edits.append({"old_line": None, "new_line": j1 + offset + 1,
                          "old": None, "new": new_block[offset],
                          "words_removed": [],
                          "words_added": new_block[offset].split()})

    diff = list(difflib.unified_diff(
        old_lines, new_lines,
        fromfile=args.old, tofile=args.new,
        n=args.context, lineterm=""))
    ratio = matcher.ratio()
    return {
        "identical": added == removed == changed == 0,
        "lines_old": len(old_lines),
        "lines_new": len(new_lines),
        "lines_added": added,
        "lines_removed": removed,
        "lines_changed": changed,
        "similarity_percent": round(ratio * 100, 1),
        "edits": edits,
        "unified_diff": diff,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Compare two text files and summarise what changed.")
    parser.add_argument("old", help="first (older) text file")
    parser.add_argument("new", help="second (newer) text file")
    parser.add_argument("--ignore-case", action="store_true",
                        help="treat upper and lower case as the same")
    parser.add_argument("--ignore-whitespace", action="store_true",
                        help="ignore spacing differences within lines")
    parser.add_argument("--ignore-blank-lines", action="store_true",
                        help="skip empty lines in both files")
    parser.add_argument("--context", type=int, default=3,
                        help="unchanged lines shown around each change")
    parser.add_argument("--no-diff", action="store_true",
                        help="print the summary only, without the diff")
    parser.add_argument("--json", action="store_true",
                        help="print the result as JSON")
    args = parser.parse_args()

    try:
        old_lines = load(args.old)
        new_lines = load(args.new)
    except OSError as error:
        print(f"Could not read a file: {error}", file=sys.stderr)
        return 2

    result = compare(old_lines, new_lines, args)

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["identical"] else 1

    if result["identical"]:
        print("No differences found.")
        print(f"Both files: {result['lines_old']} lines compared.")
        return 0

    print(f"Lines: {result['lines_old']} -> {result['lines_new']}")
    print(f"Added: {result['lines_added']}   "
          f"Removed: {result['lines_removed']}   "
          f"Changed: {result['lines_changed']}")
    print(f"Similarity: {result['similarity_percent']}%")
    print()
    for edit in result["edits"]:
        if edit["old"] is not None and edit["new"] is not None:
            print(f"Line {edit['old_line']} changed:")
            print(f"  - {edit['old']}")
            print(f"  + {edit['new']}")
            if edit["words_removed"]:
                print(f"  words out: {', '.join(edit['words_removed'])}")
            if edit["words_added"]:
                print(f"  words in:  {', '.join(edit['words_added'])}")
        elif edit["old"] is not None:
            print(f"Line {edit['old_line']} removed: {edit['old']}")
        else:
            print(f"Line {edit['new_line']} added: {edit['new']}")
    if not args.no_diff and result["unified_diff"]:
        print()
        print("Unified diff:")
        for line in result["unified_diff"]:
            print(line)
    return 1


if __name__ == "__main__":
    sys.exit(main())
