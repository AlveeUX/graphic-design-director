#!/usr/bin/env python3
"""Print 'contributor' if this clone can push to the main repo, otherwise 'user'.

Nothing is uploaded: this is a dry run. GitHub enforces the real access rules.
"""

import os
import re
import subprocess

from learnings import ROOT

REPO = "AlveeUX/graphic-design-director"


def git(*args):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never",
               GIT_SSH_COMMAND="ssh -o BatchMode=yes")
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True,
                          text=True, timeout=30, env=env)


def access():
    try:
        top = git("rev-parse", "--show-toplevel")
        if top.returncode or os.path.realpath(top.stdout.strip()) != os.path.realpath(ROOT):
            return "user"
        url = git("remote", "get-url", "origin").stdout.strip()
        if not re.search(rf"github\.com[:/]{re.escape(REPO)}(\.git)?/?$", url, re.I):
            return "user"
        push = git("push", "--dry-run", "origin", "HEAD:refs/heads/learning/access-check")
        return "contributor" if push.returncode == 0 else "user"
    except (OSError, subprocess.TimeoutExpired):
        return "user"


if __name__ == "__main__":
    print(access())
