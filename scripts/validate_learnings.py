#!/usr/bin/env python3
"""Check run logs and LESSONS.md. Exits 1 if anything is wrong."""

import datetime
import re
import sys

from learnings import (
    DELIVERABLES, ID, LESSON_FIELDS, SECTIONS, TRACKS,
    log_files, parse_lessons, parse_log,
)

MAX_LESSONS = 60
MAX_PROPOSED = 3


def is_date(value):
    try:
        datetime.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def check_log(path, known):
    errors = []
    log = parse_log(path)
    meta = log["meta"]

    if not re.match(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$", path.name):
        errors.append("file name must be YYYY-MM-DD-<deliverable>-<slug>.md")
    if not is_date(meta.get("date", "")):
        errors.append("date must be YYYY-MM-DD")
    if meta.get("deliverable") not in DELIVERABLES:
        errors.append(f"deliverable must be one of: {', '.join(DELIVERABLES)}")
    if meta.get("track") not in TRACKS:
        errors.append(f"track must be one of: {', '.join(TRACKS)}")
    if meta.get("anonymised") != "true":
        errors.append("set 'anonymised: true' after removing names, prices and private details")

    for name in SECTIONS:
        body = log["sections"].get(name)
        if body is None:
            errors.append(f"missing section '## {name}'")
        elif not body:
            errors.append(f"section '## {name}' is empty (write '- none' if nothing applies)")
        elif re.search(r"^(- )?\[[^\]]+\]$", body, flags=re.M):
            errors.append(f"section '## {name}' still has template placeholder text")

    for ref in log["supports"] + log["contradicts"]:
        if ref not in known:
            errors.append(f"{ref} is not in LESSONS.md (put new ideas under 'Proposed lessons')")

    if len(log["proposed"]) > MAX_PROPOSED:
        errors.append(f"at most {MAX_PROPOSED} proposed lessons per run")
    for item in log["proposed"]:
        if not re.fullmatch(ID, item.get("id", "")):
            errors.append(f"proposed lesson id '{item.get('id', '')}' must look like L-short-slug")
        for field in ("rule", "why", "applies_to"):
            if not item.get(field):
                errors.append(f"proposed lesson {item.get('id', '?')} needs '{field}'")
    return errors


def check_lessons(lessons):
    errors = []
    seen = set()
    for lesson_id, fields in lessons:
        if not re.fullmatch(ID, lesson_id):
            errors.append(f"{lesson_id}: id must look like L-short-slug")
        if lesson_id in seen:
            errors.append(f"{lesson_id}: duplicate id")
        seen.add(lesson_id)
        for field in LESSON_FIELDS:
            if not fields.get(field):
                errors.append(f"{lesson_id}: missing '{field}'")
        if fields.get("Added") and not is_date(fields["Added"]):
            errors.append(f"{lesson_id}: Added must be YYYY-MM-DD")
    if len(lessons) > MAX_LESSONS:
        errors.append(f"{len(lessons)} lessons; merge or remove some to stay at {MAX_LESSONS}")
    return errors


def main():
    lessons = parse_lessons()
    known = {lesson_id for lesson_id, _ in lessons}
    problems = [("LESSONS.md", e) for e in check_lessons(lessons)]
    logs = log_files()
    for path in logs:
        problems += [(path.name, e) for e in check_log(path, known)]

    for name, error in problems:
        print(f"{name}: {error}")
    if problems:
        sys.exit(1)
    print(f"OK: {len(lessons)} lessons, {len(logs)} run logs")


if __name__ == "__main__":
    main()
