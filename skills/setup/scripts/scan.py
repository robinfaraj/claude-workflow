#!/usr/bin/env python3
"""Locate likely check definitions without loading the project's code or environment."""

import json
from pathlib import Path
import re

# These are places to inspect. A file or script name is never proof a check works.
ROOT_FILES = (
    "AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "docs/testing.md", ".murch/checks.md",
    "Makefile", "justfile", "Taskfile.yml", "turbo.json", "pnpm-workspace.yaml",
    "pyproject.toml", "pytest.ini", "tox.ini", "Cargo.toml", "go.mod", "build.gradle",
    "pom.xml", "Gemfile", "composer.json", ".pre-commit-config.yaml", "tsconfig.json",
    "biome.json", "biome.jsonc", "lefthook.yml", "mise.toml", "Package.swift",
)
CI_FILES = (".gitlab-ci.yml", ".circleci/config.yml", "Jenkinsfile", "azure-pipelines.yml",
            ".github/CODEOWNERS", "CODEOWNERS", ".coderabbit.yaml")
LOCAL_FILES = ("playwright.config.*", "vitest.config.*", "cypress.config.*", "sentry*config.*",
               "instrumentation.*", "instrumentation-client.*", "src/services/tracing.*",
               "otel.config.*", "src/instrumentation.*", "src/tracing.*", "opentelemetry.*")
LOCKS = {"pnpm-lock.yaml": "pnpm", "yarn.lock": "yarn", "bun.lock": "bun",
         "bun.lockb": "bun", "package-lock.json": "npm"}
CHECK = re.compile(r"(?:^|[:_-])(check|verify|type-?check|test|lint|ci|build|review|unit|e2e|"
                   r"boundaries|validate|coverage|smoke|integration|audit|format|quality)(?:$|[:_-])", re.I)


def scan(root):
    root = root.resolve()
    warnings = []

    def regular(path):
        # Don't follow links out of the selected checkout or read named pipes.
        return (not any((root / p).is_symlink() for p in path.relative_to(root).parents)
                and not path.is_symlink() and path.is_file())

    def names(paths):
        return sorted({p.relative_to(root).as_posix() for p in paths if regular(p)})

    def manifest(path):
        try:
            with path.open("rb") as src:
                data = src.read(512_001)
            if len(data) > 512_000:
                raise ValueError()
            value = json.loads(data)
            if not isinstance(value, dict) or not isinstance(value.get("scripts", {}), dict):
                raise ValueError()
            return value
        except (ValueError, RecursionError, OSError):
            warnings.append(f"Inspect {path.relative_to(root)} manually. Unreadable, oversized or malformed.")
            return {}

    sources = [root]
    for folder in ("apps", "packages", "services"):
        parent = root / folder
        if parent.is_symlink() or not parent.is_dir():
            continue
        sources.extend(sorted(p for p in parent.iterdir() if not p.is_symlink() and p.is_dir()))
    if len(sources) > 81:
        warnings.append("Only the first 80 nested directories were scanned. Check the affected workspace.")
    sources = sources[:81]
    scripts, managers = {}, {tool for path, tool in LOCKS.items() if regular(root / path)}
    config = []
    for folder in sources:
        for pattern in LOCAL_FILES:
            parent = folder
            for part in Path(pattern).parent.parts:
                parent = parent / part
                if parent.is_symlink():
                    break
            else:
                config.extend(parent.glob(Path(pattern).name))
        path = folder / "package.json"
        if not regular(path):
            continue
        data = manifest(path)
        keys = [k for k in data.get("scripts", {}) if CHECK.search(k)
                and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9:_.-]{0,62}", k)]
        if keys or folder == root:
            scripts[path.relative_to(root).as_posix()] = sorted(keys)[:32]
        manager = str(data.get("packageManager", "")).split("@")[0]
        if manager in LOCKS.values():
            managers.add(manager)

    workflows = root / ".github/workflows"
    ci = [root / name for name in CI_FILES]
    if not (root / ".github").is_symlink() and not workflows.is_symlink() and workflows.is_dir():
        ci.extend(p for p in workflows.iterdir() if p.suffix in (".yaml", ".yml"))
    if len(managers) > 1:
        warnings.append("Multiple package managers. Confirm the right one for the package with CI.")
    return {
        "project_files": names(root / name for name in ROOT_FILES),
        "ci_and_review": names(ci),
        "test_and_trace_configs": names(config),
        "package_managers": sorted(managers),
        "candidate_script_names": scripts,
        "warnings": warnings,
    }


if __name__ == "__main__":
    print(json.dumps(scan(Path.cwd()), indent=2))
