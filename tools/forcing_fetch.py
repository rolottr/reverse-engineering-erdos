#!/usr/bin/env python3
"""List pinned forcing libraries or fetch read-only snapshots. Never build external code."""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MANIFEST = Path(__file__).resolve().parents[1] / "data/forcing_toolkits.json"


def repositories():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    seen = set()
    if data["schema_version"] != 1 or not data["repositories"]:
        raise ValueError("invalid forcing manifest")
    for item in data["repositories"]:
        key = item["id"]
        if (
            key in seen
            or not re.fullmatch(r"[a-zA-Z0-9][\w-]*", key)
            or not re.fullmatch(r"https://github\.com/[\w-]+/[\w.-]+", item["url"])
            or not re.fullmatch("[0-9a-f]{40}", item["commit_sha"])
            or not item["license_spdx"]
            or not item["toolchains"]
        ):
            raise ValueError(f"invalid manifest entry {key}")
        seen.add(key)
    return data["repositories"]


def git(root, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0")
    return subprocess.run(
        [
            "git",
            "-c",
            f"core.hooksPath={os.devnull}",
            "-c",
            "protocol.allow=never",
            "-c",
            "protocol.https.allow=always",
            "-c",
            "fetch.fsckObjects=true",
            *args,
        ],
        cwd=root,
        env=env,
        check=True,
        stdout=subprocess.PIPE,
        text=True,
        timeout=600,
    ).stdout.strip()


def fetch(repo, directory):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / repo["id"]
    if target.exists() or target.is_symlink():
        raise ValueError(f"destination exists: {target}")
    sha = repo["commit_sha"]
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        root = Path(tmp)
        git(root, "init", "--quiet", "--template=")
        git(root, "remote", "add", "origin", repo["url"])
        git(root, "remote", "set-url", "--push", "origin", "disabled://read-only")
        flags = []
        if repo.get("sparse_paths"):
            git(root, "sparse-checkout", "set", "--no-cone", "--", *repo["sparse_paths"])
            flags.append("--filter=blob:none")
        git(
            root,
            "fetch",
            "--quiet",
            "--no-tags",
            "--no-recurse-submodules",
            "--depth=1",
            *flags,
            "origin",
            sha,
        )
        if git(root, "rev-parse", "FETCH_HEAD") != sha:
            raise ValueError(f"revision mismatch for {repo['id']}")
        git(root, "checkout", "--quiet", "--no-recurse-submodules", "--detach", sha)
        git(root, "fsck", "--connectivity-only", "--no-dangling")
        tree = git(root, "rev-parse", "HEAD^{tree}")
        count = 0
        for parent, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d != ".git"]
            for name in files:
                path = Path(parent) / name
                if not path.is_symlink():
                    path.chmod(0o444)
                    count += 1
        root.rename(target)
    return {"id": repo["id"], "commit": sha, "tree": tree, "read_only_files": count}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--clone-dir", type=Path)
    mode.add_argument("--list", action="store_true", help="list curated references only (default)")
    parser.add_argument("--only", action="append", help="limit to one toolkit ID, repeatable")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    repos = repositories()
    if args.only and set(args.only) - {repo["id"] for repo in repos}:
        parser.error("unknown toolkit ID")
    failed = False
    rows = []
    for repo in repos:
        if args.only and repo["id"] not in args.only:
            continue
        if args.clone_dir:
            try:
                entry = fetch(repo, args.clone_dir)
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                print(f"{repo['id']}: {exc}", file=sys.stderr)
                failed = True
                continue
            if not args.json:
                print(json.dumps(entry))
        else:
            entry = repo
            if not args.json:
                print(
                    repo["id"],
                    repo["license_spdx"],
                    ", ".join(sorted(set(repo["toolchains"].values()))),
                    repo["url"],
                    repo["commit_sha"],
                    sep="\t",
                )
        rows.append(entry)
    if args.json:
        print(json.dumps(rows, indent=2))
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, TypeError, ValueError) as error:
        sys.exit(f"forcing_fetch: {error}")
