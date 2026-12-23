#!/usr/bin/env python3
"""Verify the Drive Batch 3 project folders."""
import pathlib, re, sys
root = pathlib.Path(__file__).parent
projects = sorted(p for p in root.iterdir() if p.is_dir())
errors = []
for project in projects:
    index = project / "index.html"
    readme = project / "README.md"
    if not index.exists() or not readme.exists():
        errors.append(f"{project.name}: missing index.html or README.md")
        continue
    text = index.read_text(encoding="utf-8")
    for needle in ('name="viewport"', 'name="description"', "<title>"):
        if needle not in text:
            errors.append(f"{project.name}: missing {needle}")
    if re.search(r"https?://|api[_-]?key|BEGIN [A-Z ]*PRIVATE KEY", text, re.I):
        errors.append(f"{project.name}: external URL or credential-like string found")
print(f"{len(projects)} projects checked")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("All checks passed.")
