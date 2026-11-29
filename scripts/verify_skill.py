#!/usr/bin/env python3
"""Check the installed skill or just its config. No network access."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

from _audit_common import ROOT, check_config, read_json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', default=str(ROOT / 'config.json'))
    parser.add_argument('--config-only', action='store_true')
    parser.add_argument('--patterns', action='store_true', help='Print a compact question index without loading full recipes')
    args = parser.parse_args()
    try:
        config = check_config(read_json(args.config))
        if args.patterns:
            patterns = []
            for line in (ROOT / 'audit-pattern-questions.md').read_text(encoding='utf-8').splitlines():
                if re.match(r'^\| Q[0-9]+ \|', line):
                    cells = [cell.strip() for cell in line.split('|')]
                    patterns.append({'id': cells[1], 'perspective': cells[2], 'question': cells[3]})
            print(json.dumps({'patterns': patterns}))
            return 0
        if args.config_only:
            print(json.dumps({'valid': True, 'config': config}))
            return 0
        from jsonschema import Draft202012Validator
        Draft202012Validator.check_schema(read_json(ROOT / 'assets/audit.schema.json'))
        skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        name = re.search(r'^name: (.+)$', skill, re.M)
        description = re.search(r'^description: (.+)$', skill, re.M)
        if not name or name[1] != ROOT.name or not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', name[1]) or len(name[1]) > 64:
            raise ValueError('Skill metadata name must match its directory')
        if not description or not 1 <= len(description[1]) <= 1024:
            raise ValueError('Skill description must contain 1–1024 characters on one line')
        if len(skill.splitlines()) >= 500:
            raise ValueError('SKILL.md must stay below 500 lines')
        for pattern in ('*.md', 'references/*.md', 'assets/*.md'):
            for file in ROOT.glob(pattern):
                for target in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
                    if not target.startswith(('http:', 'https:', '#', 'mailto:')) and not (file.parent / target.split('#')[0]).exists():
                        raise ValueError(f'Broken relative link in {file.name}: {target}')
        result = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', str(ROOT / 'tests'), '-q'], cwd=ROOT, text=True, capture_output=True)
        if result.returncode:
            raise ValueError(result.stderr.strip() or result.stdout.strip())
        print(json.dumps({'valid': True, 'checks': ['config', 'schema', 'metadata', 'relative_links', 'cli_tests'], 'tests': result.stderr.strip()}))
        return 0
    except (ValueError, OSError, ImportError, KeyError, TypeError) as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
