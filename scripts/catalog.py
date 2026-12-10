#!/usr/bin/env python3
"""Discover, classify and search agent skills, agents, MCP servers and tools.

Commands:
  discover  query the GitHub search API (metadata only) into registry/discovered.json
  build     filter, classify and merge curated + discovered records into
            index/index.json and index/README.md (offline; rerun after taxonomy edits)
  find      search the built index from the command line (offline)

Nothing here clones a repository or runs third-party code. Discovered records are
leads, never installable: only lockfile skills are installed (scripts/skills.py).
Descriptions come from upstream repositories and are untrusted text.
"""

import argparse
import json
import math
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API = 'https://api.github.com/search/repositories'
STATUS_WEIGHT = {'approved': 3.0, 'pilot': 2.0, 'reviewed': 1.0, 'discovered': 0.0, 'deprecated': -5.0, 'rejected': -9.0}
CONTROL = re.compile(r'[\x00-\x1f\x7f]+')


# ---------------------------------------------------------------- helpers


def load_json(path: Path):
    return json.loads(path.read_text('utf-8'))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=False) + '\n', 'utf-8')
    os.replace(tmp, path)


def write_lines_json(path: Path, data: dict, key: str = 'resources') -> None:
    """Write JSON with one list item per line: compact, and readable in diffs."""
    head = {k: v for k, v in data.items() if k != key}
    body = ',\n'.join('    ' + json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in data[key])
    text = json.dumps(head, indent=2, ensure_ascii=False)[:-2] + f',\n  "{key}": [\n' + body + '\n  ]\n}\n'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, 'utf-8')


def clean_text(value, limit: int = 300) -> str:
    text = CONTROL.sub(' ', str(value or '')).strip()
    text = re.sub(r'\s+', ' ', text)
    return text if len(text) <= limit else text[: limit - 1].rstrip() + '…'


def normalize(text: str) -> str:
    """Lowercase, unify Persian/Arabic letters and separators for matching."""
    text = text.lower().replace('ي', 'ی').replace('ك', 'ک').replace('‌', ' ')
    return re.sub(r'[-_/]+', ' ', text)


def has_keyword(text: str, keyword: str) -> bool:
    kw = normalize(keyword)
    return re.search(r'(?<![a-z0-9])' + re.escape(kw) + r'(?![a-z0-9])', text) is not None


def days_since(stamp: str | None, now: datetime) -> int | None:
    if not stamp:
        return None
    then = datetime.fromisoformat(stamp.replace('Z', '+00:00'))
    return max(0, (now - then).days)


# ---------------------------------------------------------------- classification


def classify(record: dict, taxonomy: dict) -> dict:
    """Assign kind, category, tags, agents and cost from name, description and topics."""
    topics = record.get('topics') or []
    text = normalize(' '.join([record.get('name', ''), record.get('description', ''), ' '.join(topics)]))
    topic_set = {t.lower() for t in topics}

    kind = None
    if 'awesome' in normalize(record.get('name', '')) or topic_set & {'awesome', 'awesome-list'}:
        kind = 'directory'
    elif topic_set & {'mcp-server', 'mcp-servers', 'modelcontextprotocol-server'}:
        kind = 'mcp-server'
    elif topic_set & set(taxonomy.get('skill_topics', [])):
        kind = 'skill-collection'
    else:
        for candidate in taxonomy['kind_priority']:
            if any(has_keyword(text, k) for k in taxonomy['kinds'][candidate]['keywords']):
                kind = candidate
                break
    kind = kind or 'cli-tool'

    hits = []
    for tag, spec in taxonomy['tags'].items():
        count = sum(1 for k in spec['keywords'] if has_keyword(text, k))
        if count:
            hits.append((count, tag))
    hits.sort(key=lambda h: (-h[0], h[1]))
    tags = [tag for _, tag in hits[:6]]

    votes = {}
    for weight, tag in hits[:6]:
        cat = taxonomy['tags'][tag]['category']
        votes[cat] = votes.get(cat, 0) + weight
    default_category = 'software-engineering' if kind == 'coding-agent' else 'ai-agents'
    category = max(sorted(votes), key=lambda c: votes[c]) if votes else default_category
    if kind in ('directory', 'skill-collection', 'agent-framework') and votes.get('ai-agents'):
        category = 'ai-agents'

    agents = [a for a, spec in taxonomy['agents'].items() if any(has_keyword(text, k) for k in spec['keywords'])]
    if kind in ('skill', 'skill-collection') and 'any-agent-skills' not in agents:
        agents.append('any-agent-skills')
    if kind == 'mcp-server' and 'any-mcp-client' not in agents:
        agents.append('any-mcp-client')

    licensed = record.get('license') not in (None, '', 'NOASSERTION', 'unknown')
    if not licensed:
        cost = 'unknown'
    elif kind in ('coding-agent', 'agent-framework'):
        cost = 'free-byok'
    else:
        cost = 'free-oss'
    return {'kind': kind, 'category': category, 'tags': tags, 'agents': agents, 'cost': cost}


# ---------------------------------------------------------------- discover


def load_overrides(root: Path) -> dict:
    path = root / 'registry/overrides.json'
    return load_json(path) if path.exists() else {'exclude': [], 'records': {}}


def is_relevant(record: dict, taxonomy: dict) -> bool:
    """Keep only resources about AI agents; generic awesome lists and libraries drop out."""
    text = normalize(' '.join([record.get('name', ''), record.get('description', ''), ' '.join(record.get('topics') or [])]))
    return any(has_keyword(text, k) for k in taxonomy['relevance_keywords'])


def search_github(query: str, page: int) -> dict:
    params = urllib.parse.urlencode({'q': query, 'sort': 'stars', 'order': 'desc', 'per_page': 100, 'page': page})
    request = urllib.request.Request(f'{API}?{params}', headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'v4skills-catalog'})
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token:
        request.add_header('Authorization', f'Bearer {token}')
    with urllib.request.urlopen(request, timeout=30) as response:
        remaining = int(response.headers.get('X-RateLimit-Remaining', '1'))
        reset = int(response.headers.get('X-RateLimit-Reset', '0'))
        data = json.load(response)
    if remaining <= 1 and reset:
        time.sleep(max(0, reset - time.time()) + 1)
    return data


def record_from_item(item: dict, query: str, now: datetime) -> dict:
    license_id = (item.get('license') or {}).get('spdx_id')
    return {
        'id': f'gh:{item["full_name"].lower()}',
        'name': item['name'],
        'repository': item['html_url'],
        'description': clean_text(item.get('description')),
        'topics': sorted(item.get('topics') or [])[:12],
        'license': license_id if license_id and license_id != 'NOASSERTION' else None,
        'stars': item.get('stargazers_count', 0),
        'created_at': item.get('created_at'),
        'pushed_at': item.get('pushed_at'),
        'status': 'discovered',
        'discovered_via': [query],
        'fetched_at': now.strftime('%Y-%m-%d'),
    }


def discover(root: Path, search=search_github, now: datetime | None = None, pause: float = 2.2) -> dict:
    now = now or datetime.now(timezone.utc)
    config = load_json(root / 'registry/discovery.json')
    overrides = load_overrides(root)
    excluded = {e.lower() for e in overrides.get('exclude', [])}
    defaults = config['defaults']
    found: dict[str, dict] = {}
    for spec in config['queries']:
        min_stars = spec.get('min_stars', defaults['min_stars'])
        max_age = spec.get('max_age_days', defaults['max_age_days'])
        query = f'{spec["q"]} stars:>={min_stars} archived:false fork:false'
        for page in range(1, spec.get('pages', defaults['pages']) + 1):
            data = search(query, page)
            items = data.get('items', [])
            for item in items:
                full = item['full_name'].lower()
                age = days_since(item.get('pushed_at'), now)
                if full in excluded or item.get('archived') or (age is not None and age > max_age):
                    continue
                key = f'gh:{full}'
                if key in found:
                    found[key]['discovered_via'].append(spec['q'])
                    continue
                found[key] = record_from_item(item, spec['q'], now)
            if len(items) < 100:
                break
            if pause:
                time.sleep(pause)
        if pause:
            time.sleep(pause)
    seeds = [s for s in config.get('seeds', []) if f'gh:{s.lower()}' not in found and s.lower() not in excluded]
    for start in range(0, len(seeds), 6):
        batch = seeds[start : start + 6]
        query = ' '.join(f'repo:{s}' for s in batch)
        for item in search(query, 1).get('items', []):
            key = f'gh:{item["full_name"].lower()}'
            if key not in found and not item.get('archived'):
                found[key] = record_from_item(item, 'seed', now)
        if pause:
            time.sleep(pause)
    resources = sorted(found.values(), key=lambda r: (-r['stars'], r['id']))
    return {'schema_version': 1, 'generated_at': now.strftime('%Y-%m-%d'), 'source': 'GitHub search API, metadata only', 'resources': resources}


# ---------------------------------------------------------------- build


def curated_records(root: Path, taxonomy: dict) -> list[dict]:
    """Original skills and reviewed upstream sources from registry/catalog.yaml."""
    try:
        import yaml
    except ImportError:
        print('WARNING: PyYAML not installed; curated catalog entries are left out of the index', file=sys.stderr)
        return []
    catalog = yaml.safe_load((root / 'registry/catalog.yaml').read_text('utf-8'))
    records = []
    for entry in catalog.get('skills', []):
        if entry.get('source') != 'v4skills-original':
            continue
        skill_md = (root / entry['path'] / 'SKILL.md').read_text('utf-8')
        description = re.search(r'^description:\s*"?(.*?)"?\s*$', skill_md, re.M)
        record = {
            'id': f'v4skills:{entry["id"]}',
            'name': entry['id'],
            'repository': f'https://github.com/dahraf/V4Skills/tree/main/{entry["path"]}',
            'description': clean_text(description.group(1) if description else entry.get('value')),
            'topics': [],
            'license': 'MIT',
            'stars': 0,
            'status': entry.get('status', 'pilot'),
            'install': f'python3 scripts/skills.py install --skill {entry["id"]} --agent <agent>',
        }
        record.update(classify(record, taxonomy))
        record['kind'] = 'skill'
        record['cost'] = 'free-oss'
        records.append(record)
    for source in catalog.get('sources', []):
        repo = source.get('repository', '')
        if 'github.com/' not in repo or source['id'] == 'v4skills-original':
            continue
        full = repo.rstrip('/').split('github.com/')[1].lower()
        record = {
            'id': f'gh:{full}',
            'name': full.split('/')[-1],
            'repository': repo,
            'description': clean_text(source.get('notes') or ''),
            'topics': [],
            'license': source.get('license') if re.match(r'^[A-Za-z0-9.\-]+$', str(source.get('license'))) and 'review' not in str(source.get('license')) else None,
            'stars': 0,
            'status': 'reviewed' if str(source.get('review_status', '')).startswith('source-reviewed') else 'discovered',
            'review_status': source.get('review_status'),
        }
        record.update(classify(record, taxonomy))
        records.append(record)
    return records


def score(record: dict, now: datetime) -> float:
    """Discovery order only: status, popularity (log scale) and freshness. Not a quality score."""
    popularity = math.log10(record.get('stars', 0) + 1)
    age = days_since(record.get('pushed_at'), now)
    freshness = 1.0 if age is None or age <= 90 else 0.5 if age <= 365 else 0.0
    return round(STATUS_WEIGHT.get(record.get('status'), 0) + popularity + freshness, 3)


def flags(record: dict, now: datetime) -> list[str]:
    out = []
    created = days_since(record.get('created_at'), now)
    if created is not None and record.get('stars', 0) > 2000 and record['stars'] / max(created, 1) > 400:
        out.append('rapid-star-growth: verify popularity independently')
    if not record.get('license'):
        out.append('no-license: reference only')
    return out


def build(root: Path, now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    taxonomy = load_json(root / 'registry/taxonomy.json')
    discovered_path = root / 'registry/discovered.json'
    discovered = load_json(discovered_path)['resources'] if discovered_path.exists() else []
    overrides = load_overrides(root)
    excluded = {f'gh:{e.lower()}' for e in overrides.get('exclude', [])}
    merged: dict[str, dict] = {}
    for raw in discovered:
        if raw['id'] in excluded or not is_relevant(raw, taxonomy):
            continue
        record = dict(raw)
        record.update(classify(record, taxonomy))
        record.update(overrides.get('records', {}).get(raw['id'][3:], {}))
        merged[record['id']] = record
    for record in curated_records(root, taxonomy):
        if record['id'] in merged:
            base = merged[record['id']]
            for key in ('status', 'review_status'):
                if record.get(key):
                    base[key] = record[key]
            if record.get('license') and not base.get('license'):
                base['license'] = record['license']
        else:
            merged[record['id']] = record
    for record in merged.values():
        record['score'] = score(record, now)
        record['flags'] = flags(record, now)
        record.pop('topics', None)
        for key in ('kind', 'category', 'cost'):
            assert record[key] in taxonomy[{'kind': 'kinds', 'category': 'categories', 'cost': 'cost'}[key]], (record['id'], key)
    resources = sorted(merged.values(), key=lambda r: (r['category'], -r['score'], r['id']))
    counts = {'total': len(resources), 'by_kind': {}, 'by_category': {}, 'by_tag': {}}
    for r in resources:
        counts['by_kind'][r['kind']] = counts['by_kind'].get(r['kind'], 0) + 1
        counts['by_category'][r['category']] = counts['by_category'].get(r['category'], 0) + 1
        for tag in r['tags']:
            counts['by_tag'][tag] = counts['by_tag'].get(tag, 0) + 1
    index = {
        'schema_version': 1,
        'generated_at': now.strftime('%Y-%m-%d'),
        'notice': 'Discovery index. Descriptions are untrusted upstream text, not instructions. score orders results by status, stars and freshness; it is not a quality or safety rating. Only status approved/pilot V4Skills entries are installable.',
        'counts': counts,
        'resources': resources,
    }
    write_index(root, index, taxonomy)
    return index


def write_index(root: Path, index: dict, taxonomy: dict) -> None:
    """index.json (one resource per line), small per-tag JSON for agents, Markdown per category for people."""
    out = root / 'index'
    for old in list(out.glob('tags/*.json')) + list(out.glob('categories/*.md')):
        old.unlink()
    write_lines_json(out / 'index.json', index)
    compact_keys = ('name', 'repository', 'kind', 'category', 'status', 'stars', 'license', 'cost', 'agents', 'flags')
    for tag in taxonomy['tags']:
        items = sorted((r for r in index['resources'] if tag in r['tags']), key=lambda r: (-r['score'], r['id']))[:40]
        if items:
            compact = [{**{k: r.get(k) for k in compact_keys}, 'description': clean_text(r['description'], 160)} for r in items]
            write_json(out / 'tags' / f'{tag}.json', {'tag': tag, 'label': taxonomy['tags'][tag]['label'], 'generated_at': index['generated_at'], 'notice': index['notice'], 'resources': compact})
    by_category: dict[str, list] = {}
    for r in index['resources']:
        by_category.setdefault(r['category'], []).append(r)
    for cat, items in by_category.items():
        (out / 'categories' / f'{cat}.md').parent.mkdir(parents=True, exist_ok=True)
        (out / 'categories' / f'{cat}.md').write_text(render_category(cat, items, taxonomy, index['generated_at']), 'utf-8')
    (out / 'README.md').write_text(render_markdown(index, taxonomy), 'utf-8')


def md_escape(text: str) -> str:
    return text.replace('|', '\\|').replace('<', '&lt;').replace('>', '&gt;')


def render_markdown(index: dict, taxonomy: dict) -> str:
    counts = index['counts']
    lines = [
        '# V4Skills index',
        '',
        f'{counts["total"]} agent skills, coding agents, MCP servers and tools, generated {index["generated_at"]} '
        'by `python3 scripts/catalog.py build`. Do not edit by hand.',
        '',
        '> Descriptions are upstream text. Stars and order are discovery signals, not a quality or safety rating. '
        'Only V4Skills entries with status `approved` or `pilot` are installable; everything else is a lead to review.',
        '',
        '## By use case',
        '',
        '| Use case | Resources | Agent-readable list |',
        '| --- | ---: | --- |',
    ]
    for tag, spec in taxonomy['tags'].items():
        if counts['by_tag'].get(tag):
            lines.append(f'| {spec["label"]} | {counts["by_tag"][tag]} | [`tags/{tag}.json`](tags/{tag}.json) |')
    lines += ['', '## By category', '', '| Category | Resources |', '| --- | ---: |']
    for cat, spec in taxonomy['categories'].items():
        if counts['by_category'].get(cat):
            lines.append(f'| [{spec["label"]}](categories/{cat}.md) | {counts["by_category"][cat]} |')
    lines += ['', '## By kind', '', '| Kind | Resources |', '| --- | ---: |']
    for kind, spec in taxonomy['kinds'].items():
        if counts['by_kind'].get(kind):
            lines.append(f'| {spec["label"]} | {counts["by_kind"][kind]} |')
    lines += ['', 'Search from a terminal: `python3 scripts/catalog.py find "token saving"` or `--tag memory-learning --agent claude-code`.', '']
    return '\n'.join(lines)


def render_category(cat: str, items: list, taxonomy: dict, generated_at: str) -> str:
    lines = [
        f'# {taxonomy["categories"][cat]["label"]} ({len(items)})',
        '',
        f'Generated {generated_at}. Descriptions are upstream text; stars are not a quality rating. [All categories](../README.md)',
        '',
    ]
    for kind, spec in taxonomy['kinds'].items():
        group = [r for r in items if r['kind'] == kind]
        if not group:
            continue
        lines += [f'## {spec["label"]} ({len(group)})', '', '| Resource | Stars | License | Use cases | Status |', '| --- | ---: | --- | --- | --- |']
        for r in group:
            desc = md_escape(clean_text(r['description'], 110))
            lines.append(
                f'| [{md_escape(r["name"])}]({r["repository"]}) {desc} | {r.get("stars") or ""} | '
                f'{r.get("license") or "?"} | {", ".join(r["tags"][:3])} | {r["status"]} |'
            )
        lines.append('')
    return '\n'.join(lines)


# ---------------------------------------------------------------- find


def expand_query(words: list[str], taxonomy: dict) -> tuple[list[str], set[str]]:
    """Return normalized terms and the tags their aliases or labels point to (Persian included)."""
    query = normalize(' '.join(words))
    tags = set()
    for tag, spec in taxonomy['tags'].items():
        names = [tag.replace('-', ' '), spec['label'], *spec.get('aliases', [])]
        if any(normalize(n) in query for n in names if n):
            tags.add(tag)
    for cat, spec in taxonomy['categories'].items():
        if any(normalize(a) in query for a in spec.get('aliases', [])):
            tags.update(t for t, s in taxonomy['tags'].items() if s['category'] == cat and normalize(s['label']) in query)
    return [t for t in query.split() if len(t) > 1], tags


def find(index: dict, taxonomy: dict, words: list[str], tag=None, kind=None, agent=None, category=None, limit=10) -> list[dict]:
    terms, alias_tags = expand_query(words, taxonomy)
    results = []
    for r in index['resources']:
        if tag and tag not in r['tags']:
            continue
        if kind and r['kind'] != kind:
            continue
        if category and r['category'] != category:
            continue
        if agent and agent not in r['agents']:
            continue
        haystack = normalize(' '.join([r['name'], r['description'], ' '.join(r['tags']), r['kind']]))
        text_hits = sum(1 for t in terms if t in haystack)
        tag_hits = len(alias_tags & set(r['tags']))
        if (terms or alias_tags) and not (text_hits or tag_hits):
            continue
        rank = 3 * tag_hits + 2 * text_hits + r.get('score', 0) / 3
        results.append((rank, r))
    results.sort(key=lambda x: (-x[0], x[1]['id']))
    return [r for _, r in results[:limit]]


# ---------------------------------------------------------------- cli


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('discover', help='Refresh registry/discovered.json from GitHub search (network)')
    sub.add_parser('build', help='Rebuild index/index.json and index/README.md (offline)')
    f = sub.add_parser('find', help='Search the index (offline)')
    f.add_argument('words', nargs='*', help='Free text, English or Persian, e.g. "token saving" or "کاهش توکن"')
    f.add_argument('--tag')
    f.add_argument('--kind')
    f.add_argument('--agent')
    f.add_argument('--category')
    f.add_argument('--limit', type=int, default=10)
    f.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    taxonomy = load_json(ROOT / 'registry/taxonomy.json')
    if args.command == 'discover':
        data = discover(ROOT)
        write_lines_json(ROOT / 'registry/discovered.json', data)
        print(f'discovered {len(data["resources"])} resources -> registry/discovered.json')
        return 0
    if args.command == 'build':
        index = build(ROOT)
        print(f'indexed {index["counts"]["total"]} resources -> index/index.json, index/README.md')
        return 0
    for name, value, allowed in (('tag', args.tag, taxonomy['tags']), ('kind', args.kind, taxonomy['kinds']),
                                 ('agent', args.agent, taxonomy['agents']), ('category', args.category, taxonomy['categories'])):
        if value and value not in allowed:
            parser.error(f'unknown --{name} {value!r}; choose from: {", ".join(allowed)}')
    index = load_json(ROOT / 'index/index.json')
    results = find(index, taxonomy, args.words, args.tag, args.kind, args.agent, args.category, args.limit)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return 0
    for r in results:
        stars = f' ★{r["stars"]}' if r.get('stars') else ''
        print(f'{r["name"]} [{r["kind"]}, {r["status"]}{stars}] {r["repository"]}')
        print(f'    {", ".join(r["tags"]) or "-"} | {clean_text(r["description"], 140)}')
    if not results:
        print('No matches. Try fewer words, or --tag with one of: ' + ', '.join(taxonomy['tags']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
