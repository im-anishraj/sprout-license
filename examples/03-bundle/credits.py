"""Offline review exercise. Print example credits or check the packaged copy."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parents[1] / "Sprout-1.0-review-2.txt"
COMPONENTS = ("daybook", "riverplot", "plain-grid")
TITLE = "Sprout License 1.0 Review Draft 2"


def line(s):
    if not isinstance(s, str) or not s.strip() or s != s.strip() or not s.isprintable():
        raise ValueError("Expected one nonempty, unpadded line of text")
    return s


def record(entry):
    # This exercise handles one designation per record. Never infer it from a link.
    required = {"project", "version", "copyright", "license"}
    if not isinstance(entry, dict) or not required <= entry.keys():
        raise ValueError("Missing project, version, copyright or license")
    if entry.keys() - required - {"homepage", "author"}:
        raise ValueError("Unexpected metadata field")
    if entry["license"] != TITLE:
        raise ValueError("Only the exact Review Draft 2 text is supported")
    notices = entry["copyright"]
    if not isinstance(notices, list) or not notices:
        raise ValueError("Supply the original copyright lines")
    if "author" in entry:
        line(entry["author"])
    rows = [f"Project: {line(entry['project'])} {line(entry['version'])}"]
    rows.extend(line(item) for item in notices)
    if "homepage" in entry:
        url = line(entry["homepage"])
        if any(c.isspace() for c in url) or url == "[projecturl]":
            raise ValueError("Use one designated address or omit homepage")
        rows.append("Project home: " + url)
    return "\n".join(rows + ["License: " + TITLE])


def render():
    header, _, terms = TEMPLATE.read_text(encoding="utf-8").split("\n\n", 2)
    if header.replace("\n", " ") != TITLE or not terms.startswith("1. Scope\n"):
        raise ValueError("Unexpected template")
    records = []
    for directory in COMPONENTS:
        source = HERE / "metadata" / directory / "sprout.json"
        records.append(record(json.loads(source.read_text(encoding="utf-8"))))
    return "\n\n".join([
        records[0].splitlines()[0][len("Project: "):] + " | Component credits",
        *records,
        "The following terms apply to all three projects listed above.",
        header, terms.rstrip(),
    ]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare with CREDITS.txt")
    args = parser.parse_args()
    result = render()
    if args.check:
        if (HERE / "CREDITS.txt").read_text(encoding="utf-8") != result:
            sys.exit("The example credits differ from the metadata or template.")
        print("CREDITS.txt matches all three example records and the draft.")
    else:
        sys.stdout.buffer.write(result.encode("utf-8"))


if __name__ == "__main__":
    main()
