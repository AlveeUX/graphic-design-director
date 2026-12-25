#!/usr/bin/env python3
"""Create a run log from the template.

Usage: python scripts/new_log.py social-post eid-offer --track quick --tags colour,typography
Use a slug that does not name the client.
"""

import argparse
import datetime
import re
import sys

from learnings import DELIVERABLES, LOG_DIR, TEMPLATE, TRACKS


def main():
    parser = argparse.ArgumentParser(description="Create a run log from the template.")
    parser.add_argument("deliverable", choices=DELIVERABLES)
    parser.add_argument("slug", help="short description without the client's name")
    parser.add_argument("--track", choices=TRACKS, default="standard")
    parser.add_argument("--tags", default="", help="comma-separated")
    args = parser.parse_args()

    slug = re.sub(r"[^a-z0-9]+", "-", args.slug.lower()).strip("-")
    if not slug:
        sys.exit("The slug needs at least one letter a-z or digit.")

    today = datetime.date.today().isoformat()
    path = LOG_DIR / f"{today}-{args.deliverable}-{slug}.md"
    if path.exists():
        sys.exit(f"{path.name} already exists. Choose another slug.")

    tags = ", ".join(t.strip() for t in args.tags.split(",") if t.strip())
    text = TEMPLATE.read_text(encoding="utf-8")
    for key, value in (
        ("date", today),
        ("deliverable", args.deliverable),
        ("track", args.track),
        ("tags", f"[{tags}]"),
    ):
        text = re.sub(rf"^{key}: .*$", f"{key}: {value}", text, count=1, flags=re.M)

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
