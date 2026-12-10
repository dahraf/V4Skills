#!/usr/bin/env python3
"""Static review of an upstream repository: facts only, nothing is executed.

    python3 scripts/review.py owner/repo [owner/repo ...] --tag token-efficiency

Shallow-clones each repository into a temporary directory, records the exact
commit, then inspects files as text: license, install-time hooks, scripts piped
from the network, telemetry, writes to agent configuration, committed binaries
and agent entry points (SKILL.md, MCP server). Writes registry/reviews/<owner>__<repo>.json.
A static review is not a runtime test and not an endorsement.
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_EXT = {'.py', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.sh', '.bash', '.zsh', '.ps1', '.go', '.rs', '.rb', '.json', '.toml', '.yaml', '.yml', '.md', '.txt', ''}
CODE_EXT = TEXT_EXT - {'.md', '.txt'}
SKIP_DIRS = {'.git', 'node_modules', 'dist', 'build', 'vendor', '.venv', 'venv', '__pycache__', 'site-packages', 'test', 'tests', 'docs', 'examples', 'fixtures'}
CHECKS = {
    'pipe_to_shell': re.compile(r'(curl|wget)[^\n|]{0,200}\|\s*(sudo\s+)?(ba|z)?sh\b'),
    'telemetry': re.compile(r'\b(posthog|mixpanel|amplitude|segment\.io|telemetry|plausible\.io|google-analytics|gtag\()', re.I),
    'agent_config_write': re.compile(r'(\.claude/settings[\w.]*\.json|\.claude\.json|\.codex/config\.toml|\.cursor/mcp\.json|claude mcp add|settings\.json[^\n]{0,40}hooks)'),
    'privileged': re.compile(r'\bsudo\b|chmod\s+777|rm\s+-rf\s+(/|~|\$HOME)(\s|$)'),
    'remote_code_eval': re.compile(r'\beval\s*\(\s*(await\s+)?(fetch|requests\.get|urllib)|exec\(\s*requests\.get'),
}
INSTALL_HOOKS = ('preinstall', 'install', 'postinstall', 'prepare')
BINARY_MAGIC = (b'\x7fELF', b'MZ', b'\xcf\xfa\xed\xfe', b'\xca\xfe\xba\xbe')


def run(*cmd, cwd=None) -> str:
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True, timeout=300).stdout.strip()


def walk(repo: Path):
    for path in repo.rglob('*'):
        rel = path.relative_to(repo)
        if any(part in SKIP_DIRS for part in rel.parts[:-1]) or not path.is_file() or path.is_symlink():
            continue
        yield rel, path


def license_of(repo: Path) -> str | None:
    for name in ('LICENSE', 'LICENSE.md', 'LICENSE.txt', 'LICENCE', 'COPYING', 'license'):
        path = repo / name
        if path.is_file():
            head = path.read_text('utf-8', 'replace')[:600]
            for spdx, pattern in (('MIT', r'MIT License|Permission is hereby granted'), ('Apache-2.0', r'Apache License'),
                                  ('GPL-3.0', r'GNU GENERAL PUBLIC LICENSE\s+Version 3'), ('AGPL-3.0', r'GNU AFFERO'),
                                  ('BSD', r'Redistribution and use in source and binary'), ('CC-BY-4.0', r'Attribution 4\.0'),
                                  ('CC-BY-SA-4.0', r'Attribution-ShareAlike 4\.0'), ('CC-BY-NC', r'NonCommercial')):
                if re.search(pattern, head, re.I):
                    return spdx
            return 'other: ' + head.strip().splitlines()[0][:80]
    return None


def scan(repo: Path) -> dict:
    """Inspect a checked-out repository as text. Never runs anything from it."""
    findings = {k: [] for k in CHECKS}
    hooks, binaries, skills, mcp, files = [], [], [], False, 0
    for rel, path in walk(repo):
        files += 1
        if path.name == 'SKILL.md':
            skills.append(str(rel.parent))
        try:
            head = path.open('rb').read(4)
        except OSError:
            continue
        if head.startswith(BINARY_MAGIC):
            binaries.append(str(rel))
            continue
        if path.suffix.lower() not in TEXT_EXT or path.stat().st_size > 1_000_000:
            continue
        text = path.read_text('utf-8', 'replace')
        if path.name == 'package.json':
            try:
                scripts = json.loads(text).get('scripts', {})
            except (json.JSONDecodeError, AttributeError):
                scripts = {}
            hooks += [f'{rel}: {h}: {scripts[h][:120]}' for h in INSTALL_HOOKS if isinstance(scripts, dict) and h in scripts]
        if re.search(r'modelcontextprotocol|FastMCP|McpServer|mcp\.server', text):
            mcp = True
        for name, pattern in CHECKS.items():
            if name in ('telemetry', 'privileged', 'remote_code_eval', 'agent_config_write') and path.suffix.lower() not in CODE_EXT:
                continue
            match = pattern.search(text)
            if match and len(findings[name]) < 5:
                line = text.count('\n', 0, match.start()) + 1
                findings[name].append(f'{rel}:{line}')
    return {
        'license_file': license_of(repo),
        'files_inspected': files,
        'skill_files': skills[:20],
        'skill_file_count': len(skills),
        'mcp_server_code': mcp,
        'install_hooks': hooks[:10],
        'committed_binaries': binaries[:10],
        'findings': {k: v for k, v in findings.items() if v},
    }


def review(full_name: str, tag: str | None) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / 'repo'
        run('git', 'clone', '--quiet', '--depth', '1', '--filter=blob:limit=2m', f'https://github.com/{full_name}.git', str(repo))
        return {
            'schema_version': 1,
            'resource': f'gh:{full_name.lower()}',
            'repository': f'https://github.com/{full_name}',
            'use_case': tag,
            'reviewed_commit': run('git', 'rev-parse', 'HEAD', cwd=repo),
            'commit_date': run('git', 'log', '-1', '--format=%cs', cwd=repo),
            'reviewed_at': datetime.now(timezone.utc).strftime('%Y-%m-%d'),
            'method': 'static: shallow clone, text inspection only, nothing installed or executed',
            **scan(repo),
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('repos', nargs='+')
    parser.add_argument('--tag')
    args = parser.parse_args()
    out = ROOT / 'registry' / 'reviews'
    out.mkdir(parents=True, exist_ok=True)
    failed = 0
    for full in args.repos:
        try:
            data = review(full, args.tag)
        except (subprocess.SubprocessError, OSError) as exc:
            print(f'FAILED {full}: {exc}', file=sys.stderr)
            failed += 1
            continue
        path = out / (full.replace('/', '__').lower() + '.json')
        existing = json.loads(path.read_text('utf-8')) if path.exists() else {}
        for keep in ('verdict', 'summary', 'cautions', 'reviewer'):
            if keep in existing:
                data[keep] = existing[keep]
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', 'utf-8')
        print(f'{full}: {data["license_file"]}, {len(data["findings"])} finding type(s), commit {data["reviewed_commit"][:7]}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
