#!/usr/bin/env python3
"""Env File Validator - check .env files for common mistakes.

Detects duplicate keys, empty values, missing '=' signs, keys with spaces
or lowercase letters, unquoted values containing spaces, and bad line formats.
Usage:
    python3 env_file_validator.py .env
    python3 env_file_validator.py --strict .env        (also flag lowercase keys)
Run with no arguments for a built-in demo on sample content.
"""

import argparse
import re
import sys

KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def validate_lines(lines, strict=False):
    """Validate .env lines. Returns a list of (line_no, level, message)."""
    issues = []
    seen = {}
    for lineno, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].strip()
        if "=" not in line:
            issues.append((lineno, "ERROR", f"Missing '=' sign: {raw.strip()!r}"))
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not KEY_RE.match(key):
            issues.append((lineno, "ERROR", f"Invalid key {key!r} (use UPPER_SNAKE_CASE)"))
        elif strict and key != key.upper():
            issues.append((lineno, "WARNING", f"Lowercase key {key!r} - use uppercase"))
        if key in seen:
            issues.append((lineno, "ERROR",
                           f"Duplicate key {key!r} (first defined on line {seen[key]})"))
        else:
            seen[key] = lineno
        if value == "":
            issues.append((lineno, "WARNING", f"Empty value for key {key!r}"))
        elif " " in value and not (value.startswith(('"', "'")) and value.endswith(('"', "'"))):
            issues.append((lineno, "WARNING",
                           f"Unquoted value with spaces for key {key!r} - quote it"))
        if "#" in value and not (value.startswith(('"', "'"))):
            issues.append((lineno, "WARNING",
                           f"Value for {key!r} contains '#' - it may be read as a comment"))
    return issues, seen


def validate_file(path, strict=False):
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        return None, None, f"File not found: {path}"
    issues, keys = validate_lines(lines, strict)
    return issues, keys, None


def report(issues, keys, label):
    errors = sum(1 for _, lvl, _ in issues if lvl == "ERROR")
    warnings = sum(1 for _, lvl, _ in issues if lvl == "WARNING")
    print(f"Checking {label}: {len(keys)} key(s) found")
    if not issues:
        print("OK - no problems found.")
    for lineno, level, msg in issues:
        print(f"  Line {lineno}: [{level}] {msg}")
    print(f"Summary: {errors} error(s), {warnings} warning(s)")
    return errors


SAMPLE = """# Sample .env
APP_NAME=My App
DATABASE_URL=postgres://localhost:5432/mydb
API_KEY=
api_key=duplicate-lowercase
DATABASE_URL=postgres://localhost:5432/otherdb
BAD KEY=oops
SECRET=hello # not a real secret
DEBUG=true
"""


def demo():
    print("Env File Validator - Demo")
    print("=" * 40)
    issues, keys = validate_lines(SAMPLE.splitlines(), strict=True)
    report(issues, keys, "sample .env content")


def main():
    parser = argparse.ArgumentParser(description="Validate a .env file for common mistakes.")
    parser.add_argument("path", nargs="?", help="Path to the .env file")
    parser.add_argument("--strict", action="store_true", help="Also flag lowercase keys")
    args = parser.parse_args()

    if not args.path:
        demo()
        return
    issues, keys, error = validate_file(args.path, args.strict)
    if error:
        print(f"Error: {error}")
        raise SystemExit(1)
    sys.exit(1 if report(issues, keys, args.path) else 0)


if __name__ == "__main__":
    main()
