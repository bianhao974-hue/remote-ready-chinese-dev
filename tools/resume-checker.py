#!/usr/bin/env python3
"""Resume format checker — validates resume files for common issues."""

import re
import sys
from pathlib import Path


def check_resume(filepath):
    """Check a resume file for common formatting issues."""
    path = Path(filepath)
    if not path.exists():
        print(f"[ERROR] File not found: {filepath}")
        return False

    content = path.read_text(encoding="utf-8", errors="replace")
    issues = []
    suggestions = []

    # Check 1: Contains email
    if not re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', content):
        issues.append("No email address found")

    # Check 2: Contains phone number
    if not re.search(r'[\+\d][\d\s\-\(\)]{7,}', content):
        suggestions.append("No phone number detected (optional)")

    # Check 3: Contains GitHub
    if not re.search(r'github\.com/', content, re.I):
        suggestions.append("Consider adding your GitHub profile link")

    # Check 4: Contains LinkedIn
    if not re.search(r'linkedin\.com/', content, re.I):
        suggestions.append("Consider adding your LinkedIn profile")

    # Check 5: File size
    if path.stat().st_size < 500:
        issues.append(f"File is very small ({path.stat().st_size} bytes)")

    # Report
    if issues:
        print(f"[ISSUES] {filepath}")
        for i in issues:
            print(f"  ! {i}")
    if suggestions:
        print(f"[SUGGESTIONS] {filepath}")
        for s in suggestions:
            print(f"  ? {s}")

    if not issues and not suggestions:
        print(f"[OK] {filepath} — looks good!")
        return True
    return len(issues) == 0


def main():
    files = sys.argv[1:]
    if not files:
        print("Usage: python resume-checker.py <file1> [file2 ...]")
        print("       python resume-checker.py *.tex *.md")
        sys.exit(1)

    all_ok = True
    for f in files:
        if not check_resume(f):
            all_ok = False
        print()

    if all_ok:
        print("All files passed checks!")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
