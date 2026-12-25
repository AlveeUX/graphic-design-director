# Maintaining access

The files in this repo describe the access rules. These GitHub settings enforce them. Do
them once, after the first push. Labels may differ slightly as GitHub changes.

1. **Make the repo public** so anyone can use the skill and get updates.
2. **Pull requests:** Settings > General > Features > Pull requests > **Collaborators
   only**.
3. **Issues:** leave them open to everyone. The only form is the contributor request, and
   blank issues are off. To pause requests, limit issue creation to collaborators.
4. **Protect `main`:** Settings > Rules > Rulesets > New branch ruleset.
   - Target the default branch and set enforcement to Active.
   - Require a pull request with 1 approval and review from code owners.
   - Require the `validate` status check.
   - Block force pushes and restrict deletions.
   - Add the repository admin role to the bypass list, so you can merge your own changes.
5. **Add a contributor:** Settings > Collaborators > Add people. They must accept the
   invitation. Remove them on the same page.

A collaborator on a personal repo gets write access, so do step 4 before adding anyone.
Without it, a collaborator could change `main` directly.

The MIT licence lets anyone copy the repo and change their own copy. Those changes never
reach this repo.
