#!/usr/bin/env python3
"""Read-only-by-default local installer for reviewed original V4Skills pilot skills.

Never downloads or executes skill code. Requires an explicit --apply to copy.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]


def validate_skill(root: Path, record: dict) -> Path:
    if record.get('type') != 'original' or record.get('status') != 'pilot':
        raise ValueError('Only reviewed original pilot skills can be installed')
    name = record['id']
    if not name or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for c in name):
        raise ValueError('Invalid skill ID')
    expected = f'skills/{name}'
    if record.get('path') != expected:
        raise ValueError('Skill path does not match ID')
    if (root / 'skills').is_symlink():
        raise ValueError('Skill root may not be a symlink')
    source = root / expected
    if source.is_symlink() or not source.is_dir():
        raise ValueError(f'Invalid skill directory: {name}')
    entries = list(source.iterdir())
    if {e.name for e in entries} != {'SKILL.md'} or not entries[0].is_file() or entries[0].is_symlink():
        raise ValueError(f'Unexpected files or symlinks in {name}')
    expected_hash = record.get('files', {}).get('SKILL.md')
    if not isinstance(expected_hash, str) or len(expected_hash) != 64:
        raise ValueError('Missing file digest')
    digest = hashlib.sha256((source / 'SKILL.md').read_bytes()).hexdigest()
    if digest != expected_hash:
        raise ValueError(f'Hash mismatch for {name}')
    return source


def install(root: Path, target: Path, selected: list[str], apply: bool) -> None:
    target = target.absolute()
    if any(part.is_symlink() for part in (target, *target.parents)):
        raise ValueError('Target and its parents may not be symlinks')
    data = json.loads((root / 'manifests/skills.lock.json').read_text('utf-8'))
    if data.get('schema_version') != 1:
        raise ValueError('Unknown lockfile schema')
    records = {r['id']: r for r in data['skills']}
    if len(records) != len(data['skills']):
        raise ValueError('Duplicate IDs in lockfile')
    names = selected or list(records)
    operations = []
    for name in names:
        if name not in records:
            raise ValueError(f'Unknown skill: {name}')
        source = validate_skill(root, records[name])
        destination = target / name
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(f'Refusing to overwrite existing skill: {destination}')
        operations.append((name, source, destination))
    if len(names) != len(set(names)):
        raise ValueError('Duplicate selected skill IDs')
    created = []
    try:
        for name, source, destination in operations:
            print(f'{"INSTALL" if apply else "DRY-RUN"}: {name} -> {destination}')
            if not apply:
                continue
            target.mkdir(parents=True, exist_ok=True)
            destination.mkdir(mode=0o755)
            created.append(destination)
            shutil.copy2(source / 'SKILL.md', destination / 'SKILL.md', follow_symlinks=False)
    except Exception:
        for destination in reversed(created):
            shutil.rmtree(destination)
        raise
    if not apply:
        print('No files changed. Pass --apply to install.')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='Explicitly copy files; default is dry-run')
    parser.add_argument('--target', type=Path, help='Explicit destination (required with --apply)')
    parser.add_argument('--skill', action='append', default=[], help='Skill ID (repeatable); default all original pilot skills')
    args = parser.parse_args()
    if args.apply and args.target is None:
        parser.error('--apply requires an explicit --target')
    target = args.target or Path.home() / '.agents' / 'skills'
    try:
        install(ROOT, target.expanduser(), args.skill, args.apply)
    except (ValueError, FileExistsError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
