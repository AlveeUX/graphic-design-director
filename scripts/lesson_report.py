#!/usr/bin/env python3
"""Show the maintainer which lessons to promote, keep or review."""

from collections import defaultdict

from learnings import log_files, parse_lessons, parse_log

PROMOTE_AT = 2


def main():
    supports, contradicts, proposed = defaultdict(set), defaultdict(set), defaultdict(dict)
    logs = log_files()
    for path in logs:
        log = parse_log(path)
        for ref in log["supports"]:
            supports[ref].add(path.name)
        for ref in log["contradicts"]:
            contradicts[ref].add(path.name)
        for item in log["proposed"]:
            if item.get("id"):
                proposed[item["id"]][path.name] = item

    lessons = parse_lessons()
    known = {lesson_id for lesson_id, _ in lessons}
    print(f"# Lesson report\n\n{len(logs)} run logs, {len(lessons)} lessons\n")

    print("## Proposed lessons\n")
    new = sorted(((k, v) for k, v in proposed.items() if k not in known),
                 key=lambda kv: (-len(kv[1]), kv[0]))
    for lesson_id, runs in new:
        label = "READY TO PROMOTE" if len(runs) >= PROMOTE_AT else "needs more evidence"
        print(f"- {lesson_id} ({len(runs)} run{'s' if len(runs) != 1 else ''}, {label})")
        for name, item in sorted(runs.items()):
            print(f"    - {item.get('rule', '')} [{name}]")
    if not new:
        print("- none")

    print("\n## Existing lessons\n")
    for lesson_id, _ in lessons:
        yes, no = len(supports[lesson_id]), len(contradicts[lesson_id])
        if no > yes:
            label = "REVIEW: contradicted more than supported"
        elif yes:
            label = "holding up"
        elif no:
            label = "mixed"
        else:
            label = "not tested yet"
        print(f"- {lesson_id}: +{yes} / -{no} ({label})")


if __name__ == "__main__":
    main()
