"""Validate a narrow Markdown workflow format without running its contents."""
import argparse
import re
import sys
from pathlib import Path

SECTIONS = ("Trigger", "Workflow Steps", "Inputs", "Outputs")
LIMIT = 1024 * 1024


def validate(text):
    sections = {}
    current = None
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        if number > 10000:
            return ["workflow exceeds 10000 lines"]
        line = line.strip()
        if line.startswith(("```", "~~~")) or "<!--" in line:
            errors.append(f"line {number}: fences and HTML comments unsupported")
        if line.startswith("##") or re.match(r"^#+(?:\s|$)", line):
            current = line[3:] if line.startswith("## ") else None
            if re.match(r"^##(?!#)", line):
                title = " ".join(line[2:].rstrip("#").split()).casefold()
                if current not in SECTIONS and title in {s.casefold() for s in SECTIONS}:
                    errors.append(f"line {number}: ambiguous section heading")
            if current in SECTIONS:
                if current in sections:
                    errors.append(f"line {number}: duplicate {current}")
                sections[current] = []
        elif current in SECTIONS and line and line != "---":
            sections[current].append((number, line))

    for name in SECTIONS:
        if not sections.get(name):
            errors.append(f"missing or empty {name}")
            continue
        if name == "Trigger":
            continue
        for index, (number, line) in enumerate(sections[name], 1):
            marker = f"{index}." if name == "Workflow Steps" else "-"
            if not line.startswith(marker + " ") or not line[len(marker):].strip():
                errors.append(f"line {number}: expected {marker} followed by text")
    if len(errors) > 20:
        return errors[:20] + ["additional errors omitted"]
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            parser.error("expected a regular file")
        with args.file.open("rb") as stream:
            data = stream.read(LIMIT + 1)
        if len(data) > LIMIT or b"\x00" in data:
            parser.error("expected text up to 1 MiB without NUL bytes")
        errors = validate(data.decode("utf-8-sig"))
    except (OSError, UnicodeError):
        parser.error("cannot read UTF-8 file")
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("Workflow structure OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
