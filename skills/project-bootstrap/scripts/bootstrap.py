#!/usr/bin/env python3
"""Copy the standard repo form into a project, or audit what is missing.

Never overwrites existing files. Standard library only.

  python bootstrap.py <repo> --type web|services|python [--name "Project"] [--dry-run]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "build", "dist", "target", ".gradle"}
TYPE_LABEL = {
    "web": "Web fullstack",
    "services": "Microservices monorepo",
    "python": "Python tool / ML / AI",
}
# asset path -> path in repo
FORM_FILES = {
    "README.md": "README.md",
    "CLAUDE.md": "CLAUDE.md",
    "docs/architecture.md": "docs/architecture.md",
    "docs/workflow.md": "docs/workflow.md",
    "docs/test-plan.md": "docs/test-plan.md",
    "docs/decisions/0000-template.md": "docs/decisions/0000-template.md",
    ".github/pull_request_template.md": ".github/pull_request_template.md",
}
PLACEHOLDER = re.compile(r"\{\{([A-Z0-9_]+)\}\}")


def walk(repo: Path, max_depth: int = 3):
    def _walk(d: Path, depth: int):
        if depth > max_depth:
            return
        for p in sorted(d.iterdir()):
            if p.name in SKIP_DIRS:
                continue
            yield p
            if p.is_dir():
                yield from _walk(p, depth + 1)
    yield from _walk(repo, 0)


def detect_ci_jobs(repo: Path) -> list[tuple[str, str]]:
    """Return (snippet name, working dir) for each buildable part found."""
    jobs, seen = [], set()
    for p in walk(repo, 2):
        if not p.is_file():
            continue
        rel = p.parent.relative_to(repo).as_posix() or "."
        kind = {
            "build.gradle": "java-gradle", "build.gradle.kts": "java-gradle",
            "pom.xml": "java-maven", "pyproject.toml": "python", "package.json": "node",
        }.get(p.name)
        if kind and (kind, rel) not in seen:
            seen.add((kind, rel))
            jobs.append((kind, rel))
    # a package.json next to a Java/Python build is tooling, not a frontend
    backend_dirs = {d for k, d in jobs if k != "node"}
    return [(k, d) for k, d in jobs if not (k == "node" and d in backend_dirs)]


def java_version(repo: Path, d: str) -> str:
    for name in ("build.gradle", "build.gradle.kts", "pom.xml"):
        f = repo / d / name
        if f.exists():
            m = re.search(r"languageVersion(?:\.set\()?\s*=?\s*JavaLanguageVersion\.of\((\d+)\)"
                          r"|<java\.version>(\d+)</java\.version>", f.read_text(errors="ignore"))
            if m:
                return m.group(1) or m.group(2)
    return "21"


def build_ci(repo: Path, jobs: list[tuple[str, str]]) -> str:
    out = (ASSETS / "ci/header.yml").read_text()
    used_ids: dict[str, int] = {}
    for kind, d in jobs:
        snippet = (ASSETS / f"ci/{kind}.yml").read_text()
        job_id = snippet.split(":", 1)[0].strip()
        n = used_ids.get(job_id, 0)
        used_ids[job_id] = n + 1
        if n:  # several parts of the same kind -> unique job ids (first one keeps the short id)
            snippet = snippet.replace(f"  {job_id}:", f"  {job_id}-{d.replace('/', '-')}:", 1)
        snippet = snippet.replace("{{DIR}}", d)
        if kind.startswith("java"):
            snippet = snippet.replace("{{JAVA_VERSION}}", java_version(repo, d))
        out += snippet
    return out


def hints(repo: Path, jobs: list[tuple[str, str]]) -> list[str]:
    found = []
    files = [p for p in walk(repo, 9) if p.is_file()]
    for kind, d in jobs:
        base = repo / d
        if kind.startswith("java") and not (base / "src/test").exists():
            found.append(f"{d}: no src/test — backend has no tests yet.")
        if kind == "python" and not ((base / "tests").exists() or (base / "test").exists()):
            found.append(f"{d}: no tests/ directory.")
    if not jobs and not any(p.parent.name in ("tests", "test") for p in files):
        found.append("No tests found yet.")
    if any("com/example" in p.as_posix() for p in files):
        found.append("Java package still 'com.example' — use your own group id (ADR if you change it).")
    if not (repo / ".gitignore").exists():
        found.append("No root .gitignore — add one for build output, .env, data/ and models/.")
    if any(p.name == ".env" for p in files):
        found.append(".env file present — make sure it is git-ignored and never committed.")
    try:
        tracked = subprocess.run(["git", "-C", str(repo), "ls-files", "-z"],
                                 capture_output=True, text=True, check=True).stdout.split("\0")
        big = [t for t in tracked if t and (repo / t).is_file() and (repo / t).stat().st_size > 1_000_000]
        if big:
            found.append("Large files tracked in git (>1 MB): " + ", ".join(big[:5])
                         + " — move to Git LFS / DVC / object storage.")
        log = subprocess.run(["git", "-C", str(repo), "log", "--format=%s", "-n", "30"],
                             capture_output=True, text=True).stdout.splitlines()
        conv = re.compile(r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([^)]+\))?!?: ")
        bad = [s for s in log if not conv.match(s) and not s.startswith("Merge")]
        if bad:
            found.append(f"{len(bad)}/{len(log)} recent commits are not Conventional Commits "
                         f"(e.g. '{bad[0]}').")
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    return found


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", type=Path)
    ap.add_argument("--type", required=True, choices=TYPE_LABEL)
    ap.add_argument("--name", default=None)
    ap.add_argument("--dry-run", action="store_true", help="only report, write nothing")
    a = ap.parse_args()
    repo: Path = a.repo.resolve()
    if not repo.is_dir():
        print(f"not a directory: {repo}", file=sys.stderr)
        return 1
    name = a.name or repo.name.replace("-", " ").replace("_", " ").title()
    fill = {"PROJECT_NAME": name, "PROJECT_TYPE": TYPE_LABEL[a.type]}

    plan: dict[str, str] = {dst: (ASSETS / src).read_text() for src, dst in FORM_FILES.items()}
    if (repo / "package.json").exists():
        plan["commitlint.config.mjs"] = (ASSETS / "commitlint.config.mjs").read_text()
        lint_alt = [".pre-commit-config.yaml"]
    else:
        plan[".pre-commit-config.yaml"] = (ASSETS / ".pre-commit-config.yaml").read_text()
        lint_alt = ["commitlint.config.mjs", ".commitlintrc.json", ".commitlintrc.yml"]
    jobs = detect_ci_jobs(repo)
    workflows = repo / ".github/workflows"
    if not (workflows.exists() and any(workflows.iterdir())):
        plan[".github/workflows/ci.yml"] = build_ci(repo, jobs)

    created, skipped = [], []
    for dst, text in plan.items():
        target = repo / dst
        if target.exists() or (dst == ".pre-commit-config.yaml" and any((repo / x).exists() for x in lint_alt)):
            note = ""
            if target.exists() and target.suffix == ".md" and len(target.read_text(errors="ignore").splitlines()) < 5:
                note = " (exists but nearly empty — consider merging the template in)"
            skipped.append(dst + note)
            continue
        for k, v in fill.items():
            text = text.replace("{{" + k + "}}", v)
        created.append(dst)
        if not a.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)

    verb = "Would create" if a.dry_run else "Created"
    print(f"Repo: {repo}  type: {TYPE_LABEL[a.type]}")
    print(f"Detected buildable parts: {', '.join(f'{k} in {d}' for k, d in jobs) or 'none'}")
    print(f"\n{verb} ({len(created)}):")
    for c in created:
        print(f"  + {c}")
    print(f"\nAlready present, left untouched ({len(skipped)}):")
    for s in skipped:
        print(f"  = {s}")

    if not a.dry_run:
        print("\nPlaceholders to fill:")
        any_left = False
        for c in created:
            names = sorted(set(PLACEHOLDER.findall((repo / c).read_text())))
            if names:
                any_left = True
                print(f"  {c}: {', '.join(names)}")
        if not any_left:
            print("  none")

    h = hints(repo, jobs)
    if h:
        print("\nAudit hints:")
        for x in h:
            print(f"  ! {x}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
