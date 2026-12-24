"""Read skill metadata without executing or installing any skill."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = Path.home()
roots = [BASE / '.codex/skills', BASE / '.agents/skills', BASE / '.codex/plugins/cache']
rows = []
for root in roots:
    if not root.exists():
        continue
    for path in sorted(root.rglob('SKILL.md')):
        try:
            raw = path.read_text(encoding='utf-8-sig')
        except (OSError, UnicodeError):
            continue
        header = raw.split('---', 2)[1] if raw.startswith('---') else ''
        name = re.search(r'^name:\s*(.+)$', header, re.M)
        desc = re.search(r'^description:\s*(.*?)(?=\n[A-Za-z_][\w-]*:|\Z)', header, re.S | re.M)
        label = name.group(1).strip() if name else path.parent.name
        summary = ' '.join(desc.group(1).split()).lstrip('|> ') if desc else 'See SKILL.md; metadata unavailable'
        rows.append([label, str(path), summary, 'Skill file present; runtime prerequisites not implied', 'Select by phase and relevance; read full instructions before use'])
with (ROOT / 'docs/SKILL_CATALOG.csv').open('w', encoding='utf-8', newline='') as out:
    writer = csv.writer(out)
    writer.writerow(['name', 'path', 'capability', 'status', 'limitation'])
    writer.writerows(rows)
print(f'Inventoried {len(rows)} skill files; catalog may include cached versions not active in this session.')
