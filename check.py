"""Grade a text-only edit against the supplied six-cue exercise, offline."""
import argparse
from pathlib import Path
import re
import sys

def blocks(path):
    data = Path(path).read_bytes().decode("utf-8-sig").rstrip("\r\n")
    return re.split(r"\n(?:[ \t]*\n)+", data.replace("\r\n", "\n"))

def check(path):
    root = Path(__file__).resolve().parent
    original, correct, result = [blocks(p) for p in (root/"rough.srt", root/"solution.srt", path)]
    if len(result) != len(original):
        return [f"Expected {len(original)} cues. Found {len(result)}. Check blank lines."]
    errors = []
    for n, (src, key, dest) in enumerate(zip(original, correct, result), 1):
        parts = dest.split("\n")
        if len(parts) < 3:
            errors.append(f"Cue {n} is missing its number, timing or text.")
            continue
        before = src.split("\n")
        if parts[0] != before[0]:
            errors.append(f"Cue {n} has a changed number or moved out of order.")
        if parts[1] != before[1]:
            errors.append(f"Cue {n} timing changed. Restore the original timecode.")
        if parts[2:] != key.split("\n")[2:]:
            hint = {1:"Check the title.", 3:"Keep the ordinary phrase lowercase.",
                    5:"Check the title and line break."}.get(n,"Keep the original wording.")
            errors.append(f"Cue {n} text mismatch. {hint}")
    return errors

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edited", type=Path)
    args = parser.parse_args()
    try:
        problems = check(args.edited)
    except (OSError, UnicodeError):
        sys.exit("Cannot read the exercise files. Check the paths and UTF-8 encoding.")
    if problems:
        sys.exit("\n".join(problems))
    print("PASS   6 cues   2 title fixes   Original numbering, timing and line breaks")
