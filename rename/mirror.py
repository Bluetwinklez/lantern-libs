#!/usr/bin/env python3
"""Publish one upstream snapshot as an orphan commit in a Lantern repository.

    python mirror.py CHECKOUT REPO --upstream URL [--branch NAME] [--rename]

Prints the new commit id and records `old -> new` in revs.json, which
lantern_rename.py uses to repoint Cargo manifests. The repository is created
(public) when it doesn't exist yet. Needs git and an authenticated gh.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lantern_rename as lr

GIT_ID = ["-c", "user.name=Bluetwinklez", "-c", "user.email=144558175+Bluetwinklez@users.noreply.github.com"]


def run(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("checkout", type=Path)
    ap.add_argument("repo")
    ap.add_argument("--upstream", required=True)
    ap.add_argument("--branch", default="main")
    ap.add_argument("--description", default="")
    ap.add_argument("--rename", action="store_true", help="apply the Lantern rename (for upstream's own code)")
    ap.add_argument("--stage", type=Path, help="stage into this folder and stop (to edit before publishing)")
    ap.add_argument("--from-stage", action="store_true", help="CHECKOUT is already staged")
    args = ap.parse_args()

    revs_path = HERE / "revs.json"
    revs = json.loads(revs_path.read_text()) if revs_path.exists() else {}
    if args.from_stage:
        work = args.checkout.resolve()
        old = (work / ".upstream-rev").read_text().strip()
        (work / ".upstream-rev").unlink()
    else:
        old = run("git", "rev-parse", "HEAD", cwd=args.checkout)
        work = (args.stage or args.checkout.parent / f"stage-{args.checkout.name}").resolve()
        shutil.copytree(args.checkout, work, ignore=shutil.ignore_patterns(".git", ".github"))
        if args.rename:
            lr.rewrite_contents(work)
            lr.rename_paths(work)
            lr.map_revs(work, revs)
            lr.notice(work, args.upstream, old)
        else:
            # third-party forks: only repoint their git dependencies, change nothing else
            rx = lr.re.compile(r"github\.com/storytold/(egui|winit)")
            for path in work.rglob("Cargo.*"):
                text = lr.read(path)
                if text is None:
                    continue
                new = rx.sub(r"github.com/Bluetwinklez/lantern-\1", text)
                for o, n in revs.items():
                    new = new.replace(o, n)
                if new != text:
                    lr.write(path, new)
            lr.write(work / "LANTERN-MIRROR.md",
                     f"Snapshot of {args.upstream} at {old}, published for Lantern builds.\n"
                     "Licences and copyright notices are upstream's, unchanged. Differences: upstream's\n"
                     "CI workflows were removed and git dependency addresses point at Lantern mirrors.\n")
        if args.stage:
            (work / ".upstream-rev").write_text(old)
            print(work)
            return

    full = f"Bluetwinklez/{args.repo}"
    exists = subprocess.run(["gh", "repo", "view", full], capture_output=True).returncode == 0
    if not exists:
        run("gh", "repo", "create", full, "--public", "--description", args.description or f"Lantern mirror of {args.upstream.split('/')[-1]}")
    run("git", "init", "-q", "-b", args.branch, cwd=work)
    run("git", "config", "core.autocrlf", "false", cwd=work)
    run("git", "config", "core.longpaths", "true", cwd=work)
    run("git", "add", "-A", "-f", cwd=work)
    run("git", *GIT_ID, "commit", "-q", "-m", f"Import for Lantern from {args.upstream} at {old[:12]}", cwd=work)
    new = run("git", "rev-parse", "HEAD", cwd=work)
    run("git", "push", "-q", f"https://github.com/{full}.git", f"HEAD:refs/heads/{args.branch}", cwd=work)
    revs[old] = new
    revs_path.write_text(json.dumps(revs, indent=2) + "\n")
    shutil.rmtree(work, onexc=lambda f, p, e: (Path(p).chmod(0o666), f(p)))
    print(f"{full} {args.branch} {old[:12]} -> {new}")


if __name__ == "__main__":
    main()
