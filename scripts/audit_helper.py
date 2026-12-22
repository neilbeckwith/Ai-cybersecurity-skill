#!/usr/bin/env python3
"""Read-only static inventory for the AI Cybersecurity Checklist.

The helper reports signals for reviewer triage. It redacts secret-like values
and avoids reading common dependency, build, and version-control directories.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Iterable

SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "vendor", "dist", "build",
    "target", ".next", ".nuxt", ".cache", "coverage", "__pycache__",
    ".venv", "venv", ".tox", ".pytest_cache",
}
TEXT_SUFFIXES = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".json", ".toml",
    ".yaml", ".yml", ".ini", ".cfg", ".conf", ".env", ".md", ".txt",
    ".html", ".css", ".php", ".rb", ".go", ".rs", ".java", ".cs", ".sql",
    ".sh", ".tf", ".xml",
}
MAX_FILE_BYTES = 1_000_000
MAX_FILES = 20_000

SECRET_PATTERNS = [
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b")),
    ("generic assigned secret", re.compile(
        r"(?i)\b(api[_-]?key|secret|token|password)\b\s*[:=]\s*['\"][^'\"]{8,}['\"]"
    )),
]
RISK_PATTERNS = [
    ("unsafe HTML insertion", re.compile(r"dangerouslySetInnerHTML|innerHTML\s*=")),
    ("dynamic code execution", re.compile(r"\beval\s*\(|new Function\s*\(")),
    ("shell command construction", re.compile(r"shell\s*=\s*True|exec\s*\(\s*['\"]")),
    ("wildcard CORS", re.compile(r"Access-Control-Allow-Origin['\"]?\s*[:=]\s*['\"]\*")),
    ("disabled TLS verification", re.compile(r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false")),
]
HEADER_NAMES = [
    "Content-Security-Policy", "Strict-Transport-Security",
    "X-Content-Type-Options", "Referrer-Policy", "Permissions-Policy",
    "X-Frame-Options", "frame-ancestors",
]
MANIFESTS = {
    "package.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml",
    "requirements.txt", "pyproject.toml", "Pipfile.lock", "Gemfile.lock",
    "composer.lock", "go.mod", "go.sum", "Cargo.toml", "Cargo.lock",
}


def iter_files(root: Path) -> Iterable[Path]:
    count = 0
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            count += 1
            if count > MAX_FILES:
                return
            yield Path(current) / name


def read_text(path: Path) -> str | None:
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return None
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def relative(root: Path, path: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def audit(root: Path) -> dict:
    root = root.resolve()
    result = {
        "target": str(root),
        "files_scanned": 0,
        "manifests": [],
        "ci_files": [],
        "test_files": [],
        "security_files": [],
        "crawler_files": [],
        "headers_found": {},
        "secret_like_patterns": [],
        "risky_patterns": [],
        "notes": [
            "Static signals support triage and require runtime verification.",
            "Secret-like values are redacted from this report.",
        ],
    }
    header_hits = {name: [] for name in HEADER_NAMES}

    for path in iter_files(root):
        result["files_scanned"] += 1
        rel = relative(root, path)
        lower = rel.lower()
        name = path.name

        if name in MANIFESTS:
            result["manifests"].append(rel)
        if ".github/workflows/" in lower or name in {".gitlab-ci.yml", "Jenkinsfile"}:
            result["ci_files"].append(rel)
        if any(part in lower for part in ("test", "spec", "e2e")) and path.suffix in TEXT_SUFFIXES:
            result["test_files"].append(rel)
        if name in {"SECURITY.md", "NOTICE.md", "LICENSE", "LICENSE.md"}:
            result["security_files"].append(rel)
        if name in {"robots.txt", "ai.txt", "sitemap.xml"}:
            result["crawler_files"].append(rel)

        if path.suffix.lower() not in TEXT_SUFFIXES and name not in {"Dockerfile", "Jenkinsfile"}:
            continue
        text = read_text(path)
        if text is None:
            continue

        for header in HEADER_NAMES:
            if header.lower() in text.lower():
                header_hits[header].append(rel)
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                result["secret_like_patterns"].append({"type": label, "file": rel, "value": "[redacted]"})
        for label, pattern in RISK_PATTERNS:
            if pattern.search(text):
                result["risky_patterns"].append({"type": label, "file": rel})

    result["headers_found"] = {k: sorted(set(v)) for k, v in header_hits.items() if v}
    for key in ("manifests", "ci_files", "test_files", "security_files", "crawler_files"):
        result[key] = sorted(set(result[key]))
    return result


def markdown_report(data: dict) -> str:
    lines = [
        "# Static audit signals",
        "",
        f"Target: `{data['target']}`",
        f"Files scanned: {data['files_scanned']}",
        "",
    ]
    sections = [
        ("Dependency manifests", data["manifests"]),
        ("CI files", data["ci_files"]),
        ("Test files", data["test_files"][:100]),
        ("Security and notice files", data["security_files"]),
        ("Crawler files", data["crawler_files"]),
    ]
    for title, values in sections:
        lines.extend([f"## {title}", ""])
        lines.extend([f"- `{value}`" for value in values] or ["- None detected"])
        lines.append("")

    lines.extend(["## Security headers in configuration or code", ""])
    if data["headers_found"]:
        for header, files in data["headers_found"].items():
            lines.append(f"- {header}: " + ", ".join(f"`{f}`" for f in files))
    else:
        lines.append("- None detected")
    lines.append("")

    lines.extend(["## Secret-like patterns, values redacted", ""])
    if data["secret_like_patterns"]:
        for item in data["secret_like_patterns"]:
            lines.append(f"- {item['type']} in `{item['file']}`: [redacted]")
    else:
        lines.append("- None detected")
    lines.append("")

    lines.extend(["## Risky code patterns for reviewer verification", ""])
    if data["risky_patterns"]:
        for item in data["risky_patterns"]:
            lines.append(f"- {item['type']} in `{item['file']}`")
    else:
        lines.append("- None detected")
    lines.extend(["", "## Notes", ""])
    lines.extend([f"- {note}" for note in data["notes"]])
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only static inventory for a security checklist audit.")
    parser.add_argument("target", help="Application directory to inspect")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--output", help="Optional output file path")
    args = parser.parse_args(argv)

    root = Path(args.target)
    if not root.is_dir():
        parser.error(f"target directory does not exist: {root}")

    data = audit(root)
    output = json.dumps(data, indent=2) + "\n" if args.format == "json" else markdown_report(data)
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
