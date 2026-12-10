#!/usr/bin/env python3
"""Read-only-by-default local installer for reviewed original V4Skills pilot skills.

Never downloads or executes skill code. Install and uninstall are dry runs
unless --apply is passed together with an explicit --target or --agent.

Commands:
  list       show lockfile skills and whether their files match the lock
  verify     check lockfile, skill files, frontmatter, adapters and catalog
  install    copy verified skills into an agent's skill directory
  uninstall  remove skills this installer recorded, only if unmodified
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECEIPT = '.v4skills-install.json'
DEFAULT_TARGET = '~/.agents/skills'
COMMANDS = ('list', 'verify', 'install', 'uninstall')
ADAPTER_KEYS = ('schema_version', 'id', 'name', 'skill_file', 'user_dir', 'project_dir', 'also_discovers')


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_lock(root: Path) -> dict:
    data = json.loads((root / 'manifests/skills.lock.json').read_text('utf-8'))
    if data.get('schema_version') != 1:
        raise ValueError('Unknown lockfile schema')
    records = {r['id']: r for r in data['skills']}
    if len(records) != len(data['skills']):
        raise ValueError('Duplicate IDs in lockfile')
    return records


def load_adapters(root: Path) -> dict:
    adapters = {}
    for path in sorted((root / 'adapters').glob('*.json')):
        data = json.loads(path.read_text('utf-8'))
        missing = [k for k in ADAPTER_KEYS if k not in data]
        if missing:
            raise ValueError(f'Adapter {path.name} is missing {", ".join(missing)}')
        if data['schema_version'] != 1 or data['id'] != path.stem:
            raise ValueError(f'Adapter {path.name} has a bad schema version or ID')
        adapters[data['id']] = data
    return adapters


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
    if sha256(source / 'SKILL.md') != expected_hash:
        raise ValueError(f'Hash mismatch for {name}')
    return source


def frontmatter(text: str) -> dict:
    """Parse the flat `key: value` frontmatter that SKILL.md files use."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        raise ValueError('SKILL.md must start with a --- frontmatter block')
    fields = {}
    for line in lines[1:]:
        if line.strip() == '---':
            return fields
        key, sep, value = line.partition(':')
        if sep and key.strip():
            fields[key.strip()] = value.strip().strip('"\'')
    raise ValueError('Unterminated frontmatter block')


def check_catalog(root: Path, records: dict) -> list[str]:
    """Cross-check lockfile skills against registry/catalog.yaml (needs PyYAML)."""
    try:
        import yaml
    except ImportError:
        return ['catalog check skipped: PyYAML is not installed']
    catalog = yaml.safe_load((root / 'registry/catalog.yaml').read_text('utf-8'))
    errors = []
    sources = {s['id'] for s in catalog.get('sources', [])}
    entries = {}
    for entry in catalog.get('skills', []):
        if entry['id'] in entries:
            errors.append(f'catalog: duplicate skill ID {entry["id"]}')
        entries[entry['id']] = entry
        project_local = entry.get('source') is None and entry.get('status') == 'existing-project-local'
        if entry.get('source') not in sources and not project_local:
            errors.append(f'catalog: {entry["id"]} names unknown source {entry.get("source")}')
    for name, record in records.items():
        entry = entries.get(name)
        if entry is None:
            errors.append(f'catalog: locked skill {name} has no catalog entry')
        elif entry.get('status') != record.get('status') or entry.get('path') != record.get('path'):
            errors.append(f'catalog: {name} status/path differs from the lockfile')
    for name, entry in entries.items():
        if entry.get('source') == 'v4skills-original' and name not in records:
            errors.append(f'catalog: original skill {name} is not pinned in the lockfile')
    return errors


def verify(root: Path) -> list[str]:
    """Return a list of problems; an entry starting with 'catalog check skipped' is a warning."""
    problems = []
    records = load_lock(root)
    for name, record in records.items():
        try:
            source = validate_skill(root, record)
            meta = frontmatter((source / 'SKILL.md').read_text('utf-8'))
        except ValueError as exc:
            problems.append(f'{name}: {exc}')
            continue
        if meta.get('name') != name:
            problems.append(f'{name}: frontmatter name is {meta.get("name")!r}')
        if not meta.get('description'):
            problems.append(f'{name}: frontmatter description is empty')
    on_disk = {p.name for p in (root / 'skills').iterdir() if p.is_dir()}
    for name in sorted(on_disk - set(records)):
        problems.append(f'skills/{name} is not pinned in the lockfile')
    try:
        load_adapters(root)
    except (ValueError, json.JSONDecodeError) as exc:
        problems.append(str(exc))
    problems.extend(check_catalog(root, records))
    return problems


def expand(path: str, project: Path | None) -> Path | None:
    if path.startswith('~'):
        return Path(path).expanduser()
    return project / path if project else None


def resolve_target(root: Path, target: Path | None, agent: str | None, project: Path | None) -> Path:
    if target is not None:
        return target.expanduser()
    if agent is None:
        return Path(DEFAULT_TARGET).expanduser()
    adapters = load_adapters(root)
    if agent not in adapters:
        raise ValueError(f'Unknown agent: {agent} (known: {", ".join(adapters)})')
    key = 'project_dir' if project else 'user_dir'
    return expand(adapters[agent][key], project)


def discovery_dirs(root: Path, project: Path | None) -> set[Path]:
    dirs = set()
    for adapter in load_adapters(root).values():
        for path in (adapter['user_dir'], adapter['project_dir'], *adapter['also_discovers']):
            resolved = expand(path, project)
            if resolved is not None:
                dirs.add(resolved.absolute())
    return dirs


def check_target(target: Path) -> Path:
    target = target.absolute()
    if any(part.is_symlink() for part in (target, *target.parents)):
        raise ValueError('Target and its parents may not be symlinks')
    return target


def read_receipt(target: Path) -> dict:
    path = target / RECEIPT
    if not path.exists():
        return {'schema_version': 1, 'installed': {}}
    data = json.loads(path.read_text('utf-8'))
    if data.get('schema_version') != 1 or not isinstance(data.get('installed'), dict):
        raise ValueError(f'Unknown install receipt format: {path}')
    return data


def write_receipt(target: Path, data: dict) -> None:
    path = target / RECEIPT
    if not data['installed']:
        path.unlink(missing_ok=True)
        return
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n', 'utf-8')
    os.replace(tmp, path)


def install(root: Path, target: Path, selected: list[str], apply: bool, project: Path | None = None) -> None:
    target = check_target(target)
    records = load_lock(root)
    names = selected or list(records)
    if len(names) != len(set(names)):
        raise ValueError('Duplicate selected skill IDs')
    operations = []
    for name in names:
        if name not in records:
            raise ValueError(f'Unknown skill: {name}')
        source = validate_skill(root, records[name])
        destination = target / name
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(f'Refusing to overwrite existing skill: {destination}')
        operations.append((name, source, destination))
    for other in sorted(discovery_dirs(root, project) - {target}):
        for name, _, _ in operations:
            if (other / name).exists():
                print(f'WARNING: {name} already exists in {other}; an agent that reads both may prefer one copy')
    receipt = read_receipt(target) if apply else None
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
            receipt['installed'][name] = {
                'sha256': records[name]['files']['SKILL.md'],
                'installed_at': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            }
        if apply:
            write_receipt(target, receipt)
    except Exception:
        for destination in reversed(created):
            shutil.rmtree(destination)
        raise
    if not apply:
        print('No files changed. Pass --apply to install.')


def uninstall(target: Path, selected: list[str], apply: bool) -> None:
    target = check_target(target)
    receipt = read_receipt(target)
    installed = receipt['installed']
    names = selected or sorted(installed)
    if not names:
        print(f'Nothing recorded as installed in {target}')
        return
    for name in names:
        if name not in installed:
            raise ValueError(f'{name} was not installed by V4Skills in {target}; leaving it alone')
        destination = target / name
        if destination.is_symlink() or not destination.is_dir():
            raise ValueError(f'{destination} is missing or not a plain directory')
        if {e.name for e in destination.iterdir()} != {'SKILL.md'}:
            raise ValueError(f'{destination} has files V4Skills did not install; remove it by hand')
        if sha256(destination / 'SKILL.md') != installed[name]['sha256']:
            raise ValueError(f'{destination / "SKILL.md"} was edited after install; remove it by hand')
    for name in names:
        print(f'{"REMOVE" if apply else "DRY-RUN remove"}: {target / name}')
        if apply:
            shutil.rmtree(target / name)
            del installed[name]
            write_receipt(target, receipt)
    if not apply:
        print('No files changed. Pass --apply to remove.')


def list_skills(root: Path) -> None:
    for name, record in load_lock(root).items():
        try:
            validate_skill(root, record)
            state = 'ok'
        except ValueError as exc:
            state = f'INVALID ({exc})'
        print(f'{name:28} {record.get("status", "?"):8} {state}')


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list', help='List lockfile skills')
    sub.add_parser('verify', help='Check lockfile, skills, adapters and catalog')
    for name in ('install', 'uninstall'):
        p = sub.add_parser(name, help=f'{name.capitalize()} skills (dry run by default)')
        p.add_argument('--apply', action='store_true', help='Explicitly change files; default is a dry run')
        p.add_argument('--target', type=Path, help='Explicit destination skills directory')
        p.add_argument('--agent', help='Use an adapter directory: codex, opencode or claude-code')
        p.add_argument('--project', type=Path, help='With --agent, use the project-level directory under this path')
        p.add_argument('--skill', action='append', default=[], help='Skill ID (repeatable); default all')
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in COMMANDS and argv[0] not in ('-h', '--help'):
        argv.insert(0, 'install')  # backward compatible: `skills.py --apply --target DIR`
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == 'list':
            list_skills(ROOT)
            return 0
        if args.command == 'verify':
            problems = verify(ROOT)
            for problem in problems:
                print(('WARNING: ' if problem.startswith('catalog check skipped') else 'ERROR: ') + problem)
            errors = [p for p in problems if not p.startswith('catalog check skipped')]
            print('verify: OK' if not errors else f'verify: {len(errors)} problem(s)')
            return 1 if errors else 0
        if args.apply and args.target is None and args.agent is None:
            parser.error('--apply requires an explicit --target or --agent')
        if args.project and not args.agent:
            parser.error('--project requires --agent')
        if args.target and args.agent:
            parser.error('use either --target or --agent, not both')
        project = args.project.expanduser().absolute() if args.project else None
        target = resolve_target(ROOT, args.target, args.agent, project)
        if args.command == 'install':
            install(ROOT, target, args.skill, args.apply, project)
        else:
            uninstall(target, args.skill, args.apply)
    except (ValueError, FileExistsError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
