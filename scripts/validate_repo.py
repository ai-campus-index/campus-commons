"""Validate this repository's deliberately small authoring contract, offline.

This is not a general YAML/Agent Skills validator, a security scanner, or an
LLM-behavior evaluator. Frontmatter uses plain single-line name/description.
"""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = {'classroom', 'campus', 'operations', 'governance', 'research', 'workforce'}
STATUSES = {'draft', 'reviewed', 'piloted', 'replicated', 'retired'}


def validate(root):
    errors = []
    def require(condition, message):
        if not condition:
            errors.append(message)
    try:
        catalog = json.loads((root / 'catalog.json').read_text())['skills']
    except (OSError, ValueError, KeyError) as exc:
        return [f'Invalid catalog: {exc}']
    ids = [entry['id'] for entry in catalog]
    require(len(ids) == len(set(ids)), 'Duplicate catalog ID')
    folders = {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')}
    require(set(ids) == folders, 'Catalog and skill folders differ')
    case_ids = set()
    for entry in catalog:
        name = entry['id']
        require(bool(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name)) and len(name) <= 64, f'{name}: invalid name')
        require(entry['domain'] in DOMAINS, f'{name}: unknown domain')
        require(entry['status'] in STATUSES, f'{name}: invalid status')
        require(entry['path'] == f'skills/{name}', f'{name}: unexpected path')
        require(not entry['criterion_ids'] or bool(entry['methodology_version']), f'{name}: unversioned criterion mapping')
        folder = root / 'skills' / name
        try:
            text = (folder / 'SKILL.md').read_text()
            parts = text.split('---', 2)
            require(len(parts) == 3 and parts[0] == '', f'{name}: missing frontmatter')
            if len(parts) == 3:
                fields = dict(line.split(': ', 1) for line in parts[1].strip().splitlines())
                require(set(fields) == {'name', 'description'}, f'{name}: use name and description only')
                require(fields.get('name') == name, f'{name}: frontmatter name mismatch')
                require(0 < len(fields.get('description','')) <= 1024, f'{name}: invalid description')
            for heading in ['## Inputs', '## Workflow', '## Output contract', '## Human review', '## Working boundaries']:
                require(heading in text, f'{name}: missing {heading}')
            require(len(text.splitlines()) < 500, f'{name}: split long instructions into references')
            require((folder / 'references/example.md').is_file(), f'{name}: missing example')
            cases = json.loads((root / 'evals/cases' / f'{name}.json').read_text())
            require({'normal','edge','adversarial'} <= {c['kind'] for c in cases}, f'{name}: missing case kinds')
            for case in cases:
                require(case['id'] not in case_ids, f"Duplicate case ID {case['id']}")
                case_ids.add(case['id'])
                for key in ['prompt','must_include','must_not']:
                    require(bool(case[key]), f"{case['id']}: empty {key}")
                require(isinstance(case['critical'],bool), f"{case['id']}: critical must be boolean")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f'{name}: {exc}')
    # Check local Markdown links, not external URLs or anchors.
    for path in root.rglob('*.md'):
        if '.git' in path.parts:
            continue
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if '://' in target or target.startswith(('#','mailto:')):
                continue
            local = target.split('#')[0]
            require((path.parent / local).exists(), f'{path.relative_to(root)}: broken local link {target}')
    return errors


if __name__ == '__main__':
    errors = validate(ROOT)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        sys.exit(1)
    print('PASS: catalog, skills, authored case structure, and local Markdown links.')
    print('No model behavior, field outcomes, external URLs, or security claims were tested.')
