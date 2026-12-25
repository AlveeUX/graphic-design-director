# Contributing

Only people the maintainer has added as collaborators can contribute. Everyone else is
welcome to use the skill and its updates. To join, open a
[contributor request](https://github.com/AlveeUX/graphic-design-director/issues/new?template=contributor-access.yml).

The most useful contribution is a run log: what happened when you used the skill on a real
project.

## Add a run log

1. Clone the repo (no fork needed), then create a branch:
   `learning/YYYY-MM-DD-short-slug`.
2. Ask Claude to "finish the run and write the run log", or create one yourself:

   ```
   python scripts/new_log.py social-post seasonal-offer --track quick --tags colour,typography
   ```

3. Fill in every section. Remove client names, brand names, people, prices and unreleased
   work, then set `anonymised: true`.
4. Run `python scripts/validate_learnings.py`.
5. Open a pull request.

## Branches

- `main` is the version everyone uses. Nobody works on it directly.
- `learning/YYYY-MM-DD-short-slug` holds one run log.
- `improve/short-slug` holds one change to the skill, references or scripts.

Keep one topic per branch. It is deleted after the maintainer merges it.

## What makes a good lesson

- **Specific:** "Set the inner radius to the outer radius minus the padding", not "care
  about corners".
- **Testable:** someone else can tell whether it was followed.
- **General:** it helps on another client's project.
- **Honest:** logs about what failed are worth more than logs about what went well.

Please don't edit `learnings/LESSONS.md`. The maintainer promotes lessons once separate
runs support them. See `learnings/README.md`.

By contributing, you agree that your contribution is shared under the repo's MIT licence.
