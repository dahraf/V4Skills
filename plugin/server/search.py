"""Search over the V4Skills index. Shared by scripts/catalog.py and the MCP server.

Standard library only, so the plugin stays self-contained.
"""

import re


def normalize(text: str) -> str:
    """Lowercase, unify Persian/Arabic letters and separators for matching."""
    text = text.lower().replace('ي', 'ی').replace('ك', 'ک').replace('‌', ' ')
    return re.sub(r'[-_/]+', ' ', text)


def expand_query(words: list[str], taxonomy: dict) -> tuple[list[str], set[str]]:
    """Return normalized terms and the use-case tags their aliases or labels point to (Persian included)."""
    query = normalize(' '.join(words))
    tags = set()
    for tag, spec in taxonomy['tags'].items():
        names = [tag.replace('-', ' '), spec['label'], *spec.get('aliases', [])]
        if any(normalize(n) in query for n in names if n):
            tags.add(tag)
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
