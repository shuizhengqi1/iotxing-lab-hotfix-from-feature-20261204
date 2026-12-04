#!/usr/bin/env python3
"""Refuse a hotfix/release deploy unless HEAD is current main plus an allowed typo-sized diff.

The gate does not replace review. It only blocks the common case: a
hotfix/* branch that still carries commits from a feature checkout.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ALLOWED_PREFIXES = (
    "src/shop/messages.py",
    "README.md",
    "docs/",
)


def git(*args: str, cwd: Path) -> str:
    return subprocess.check_output(["git", *args], cwd=cwd, text=True).strip()


def allowed(path: str) -> bool:
    if path.startswith("docs/"):
        return True
    return path in {"src/shop/messages.py", "README.md"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="origin/main")
    parser.add_argument("--cwd", default=".")
    args = parser.parse_args()
    cwd = Path(args.cwd).resolve()

    try:
        base = git("rev-parse", args.base, cwd=cwd)
    except subprocess.CalledProcessError as exc:
        print("GATE=fail reason=missing_base base=%s err=%s" % (args.base, exc))
        return 1

    head = git("rev-parse", "HEAD", cwd=cwd)
    merge_base = git("merge-base", base, head, cwd=cwd)
    ref = git("rev-parse", "--abbrev-ref", "HEAD", cwd=cwd)
    log = git("log", "--oneline", "%s..%s" % (base, head), cwd=cwd)
    files = [f for f in git("diff", "--name-only", "%s...%s" % (base, head), cwd=cwd).splitlines() if f]
    blocked = [f for f in files if not allowed(f)]

    print("GATE_REF=%s" % ref)
    print("GATE_HEAD=%s" % head)
    print("GATE_BASE=%s" % base)
    print("GATE_MERGE_BASE=%s" % merge_base)
    print("GATE_COMMITS<<<")
    print(log or "(none)")
    print(">>>")
    print("GATE_FILES<<<")
    print("\n".join(files) or "(none)")
    print(">>>")

    if merge_base != base:
        print(
            "GATE=fail reason=not_based_on_current_main main=%s merge-base=%s"
            % (base, merge_base)
        )
        return 1
    if not files:
        print("GATE=fail reason=empty_diff")
        return 1
    if blocked:
        print("GATE=fail reason=disallowed_paths " + ",".join(blocked))
        return 1
    print("GATE=pass")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
