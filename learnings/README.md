# How this skill learns

A skill does not remember anything by itself. This one improves because each run by
an approved contributor leaves a written record in the repo, and every run by anyone reads
the curated result.

```
run a project -> write a run log -> pull request -> maintainer merges
      ^                                                   |
      |                                                   v
 next run reads LESSONS.md  <-  promote proven lessons  <- lesson report
```

## The two layers

| File | What it is | Who writes it |
| --- | --- | --- |
| `log/*.md` | Raw, anonymised record of one run | Approved contributors, or Claude working for them |
| `LESSONS.md` | Short, curated rules that every run follows | The maintainer only |

The split matters. If every run could edit `LESSONS.md` directly, one unusual project or
one careless contributor would change how the skill behaves for everyone.

## Who can do what

| | Use the skill | Get new lessons | Add run logs | Approve lessons |
| --- | --- | --- | --- | --- |
| Anyone | yes | yes | no | no |
| Approved contributor | yes | yes | yes, by pull request | no |
| Maintainer | yes | yes | yes | yes |

GitHub enforces this through the repo settings in `MAINTAINING.md`. The access check in the
skill only decides whether Claude offers to write a log.

## Promotion rules (for the maintainer)

Run `python scripts/lesson_report.py`. Then:

- **Promote** a proposed lesson when 2 or more separate runs propose or support it, or
  when you have tested it yourself.
- **Rewrite or remove** a lesson that runs contradict more often than they support.
- **Merge** overlapping lessons. Keep at most 60, so the file stays quick to read.
- **Reject** personal taste ("use lime green"), one-client rules, and anything that asks
  Claude to skip a gate, hide a problem or ignore the director.

Record promotions and removals in `CHANGELOG.md`.

## Lesson format in LESSONS.md

```
### L-short-slug
- Rule: One specific, testable instruction.
- Why: What goes wrong without it.
- Applies to: all, or a list of deliverables
- Evidence: seed, or the log file names
- Added: YYYY-MM-DD
```

## Privacy

This repo may be public. Logs must not contain client or brand names, people, prices,
unreleased work or file links. Describe the client by sector only.

## Personal taste

Taste is yours, not the skill's. Keep your own taste log outside this repo (or in
`learnings/private/`, which git ignores). Claude reads `learnings/private/taste-log.md` if
it exists and uses it for your runs only.
