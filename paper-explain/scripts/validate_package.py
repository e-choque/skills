#!/usr/bin/env python3
"""Lightweight structural validation for paper-explain (standard library only).

Not a substitute for the official `skills-ref validate` or a real model evaluation.
"""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
errors = []
md = root / 'SKILL.md'
if not md.is_file():
    errors.append('Missing SKILL.md')
else:
    body = md.read_text(encoding='utf-8')
    if not body.startswith('---\n'):
        errors.append('SKILL.md must begin with --- YAML frontmatter')
    else:
        pieces = body.split('---\n', 2)
        if len(pieces) < 3:
            errors.append('SKILL.md frontmatter not closed')
        else:
            front = pieces[1]
            nm = re.search(r'^name:\s*(.+)$', front, re.M)
            ds = re.search(r'^description:\s*(.+)$', front, re.M)
            if not nm or nm.group(1).strip() != root.name:
                errors.append('name missing or does not match folder name')
            if not ds or not (1 <= len(ds.group(1).strip()) <= 1024):
                errors.append('description missing or too long')
            if len(body.splitlines()) > 500:
                errors.append('SKILL.md exceeds 500 lines')
    for path in re.findall(r'\]\((references/[^)]+|templates/[^)]+|examples/[^)]+|assets/[^)]+)\)', body):
        if not (root / path).exists():
            errors.append(f'Missing referenced file: {path}')
for svg in (root/'assets').glob('*.svg'):
    try:
        ET.parse(svg)
    except Exception as exc:
        errors.append(f'SVG not valid XML: {svg.name}: {exc}')
for sub in ('references', 'templates', 'examples', 'scripts', 'assets'):
    if not (root/sub).is_dir():
        errors.append(f'Missing directory: {sub}')
if errors:
    for e in errors:
        print('ERROR:', e, file=sys.stderr)
    raise SystemExit(1)
print('PASS: paper-explain folder, frontmatter, references, and SVG XML are structurally valid.')
