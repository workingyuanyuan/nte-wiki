# Checks every Traditional Chinese string the records took from NTE_Assets (pipeline/nte_assets.py)
# against the mapping rule, and counts where each kind's Traditional Chinese text comes from.
#
#   uv run --with opencc-python-reimplemented pipeline/check_nte_hant.py [records dir]
#
# For each string whose `tw_from` is nte:<id|text>:<key>:
#   - the key's zh-Hans text is a Simplified string of the nanoka.cc files (pipeline/cache/<version>/zh/);
#   - the record's zh-cn text is that zh-Hans text, and its zh-tw text the key's zh-Hant text, put through
#     the same change (none, markup removed, outer 「」 removed; an anomaly file split into its parts), or
#     both are the same part of them (a name the page takes out of a condition or an item name);
#   - by text: every key with that zh-Hans text has the same zh-Hant text; by id: the key names the record's id;
#   - the zh-Hant text is not empty, a placeholder or still Simplified.
# Exit 1 on any violation. The counts are strings per kind: everness (everness.info), nte (NTE_Assets),
# page (a Taiwan name the site's pages give), opencc (converted from the Simplified text).

import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from build_records import archive_parts, bare, blocks  # noqa: E402
from fetch_nanoka import CACHE  # noqa: E402
from nte_assets import Hant, norm  # noqa: E402

FILES = ('anomalies', 'lists', 'systems', 'minigames')


def strip_tags(s):
    return re.sub(r'</?[A-Za-z0-9]*>', '', norm(s))


CHANGES = [lambda t: t, strip_tags, bare, lambda t: re.sub(r'^「(.*)」$', r'\1', t)]


def corpus():
    # Every string of the Simplified nanoka.cc files, normalised.
    out = set()

    def walk(o):
        if isinstance(o, str):
            out.add(norm(o))
        elif isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in [os.path.join(CACHE, 'zh', 'item.json'), os.path.join(CACHE, 'zh', 'achievement.json'), *glob.glob(os.path.join(CACHE, 'zh', 'monster', '*.json'))]:
        walk(json.load(open(f, encoding='utf-8')))
    return out


def pairs(obj, field):
    # [(zh-cn, zh-tw)] of one field of a record object, whatever its shape.
    if field in ('name', 'place') and isinstance(obj.get(field + 's' if field == 'name' else field), dict) and 'zh-tw' not in obj:
        d = obj['names'] if field == 'name' else obj['place']
        return [(d['zh-cn'], d['zh-tw'])]
    base = obj['text'] if 'zh-tw' not in obj and isinstance(obj.get('text'), dict) else obj
    cn, tw = base['zh-cn'], base['zh-tw']
    if isinstance(tw, str):
        return [(cn, tw)]
    if field == 'rules':
        return [(a['text'], b['text']) for a, b in zip(cn['rules'], tw['rules'])]
    if isinstance(tw[field], list):
        return list(zip(cn[field], tw[field]))
    return [(cn[field], tw[field])]


SKIP = {'everness', 'glossary', 'sources', 'reads', 'labels', 'cafe_name', 'tw_from'}
DEPTH = {'anomalies': 1, 'lists': 1, 'systems': 2, 'minigames': 1}


def objects(o, kind, depth, ids=()):
    # (kind, object, ids of it and the objects around it) for every object with a tw_from; the kind is
    # the file and its first keys (systems: two), achievement categories apart.
    if isinstance(o, dict):
        ids = (*ids, o['id']) if isinstance(o.get('id'), str) else ids
        if 'tw_from' in o:
            yield (kind + ' categories' if 'achievements' in o else kind), o, ids
        for k, v in o.items():
            if k not in SKIP:
                yield from objects(v, f'{kind}:{k}' if kind.count(':') < depth else kind, depth, ids)
    elif isinstance(o, list):
        for v in o:
            yield from objects(v, kind, depth, ids)


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else 'records'
    h = Hant()
    texts = corpus()
    joined = '\n'.join(texts)
    counts, bad, how = defaultdict(Counter), [], Counter()
    for f in FILES:
        rec = json.load(open(os.path.join(d, f + '.json'), encoding='utf-8'))
        if f == 'lists' and 'cafe_from' in rec:
            items = [(f + ':cafe name', {'zh-cn': rec['cafe_name']['zh-cn'], 'zh-tw': rec['cafe_name']['zh-tw'], 'tw_from': rec['cafe_from']}, None, ())]
        else:
            items = []
        for kind, obj, ids in objects(rec, f, DEPTH[f]):
            tf = obj['tw_from']
            items += [(kind, obj, fld, ids) for fld in tf] if isinstance(tf, dict) else [(kind, obj, None, ids)]
        for kind, obj, fld, ids in items:
            origin = obj['tw_from'][fld] if fld else obj['tw_from']
            vals = origin if isinstance(origin, list) else [origin]
            for i, o in enumerate(vals):
                counts[kind][(o or 'empty').split(':')[0]] += 1
                if not o or not o.startswith('nte:'):
                    continue
                _, by, key = o.split(':', 2)
                where = f"{kind} {'/'.join(ids)} {fld or ''}".strip()
                if key not in h.hans:
                    bad.append(f'{where}: no key {key}')
                    continue
                H, T = h.hans[key], h.hant[key]
                if H not in texts and H not in joined:
                    bad.append(f'{where}: the zh-Hans text of {key} is no Simplified text of the game data {H[:40]!r}')
                if fld == 'desc' and 'parts' in obj['zh-tw']:
                    titled = {j for j, b in enumerate(blocks(H)) if re.match(r'【[^】\n]+】(\n|$)', b)}
                    q, p = archive_parts(T, titled)
                    qc, pc = archive_parts(H, titled)
                    if (q, p) != (obj['zh-tw']['quote'], obj['zh-tw']['parts']) or (qc, pc) != (obj['zh-cn']['quote'], obj['zh-cn']['parts']):
                        bad.append(f'{where}: the record is not the text of {key}')
                    how['whole'] += 1
                else:
                    got = [(obj['zh-cn'], obj['zh-tw'])] if fld is None else pairs(obj, fld)
                    cn, tw = got[i]
                    if any(g(H) == cn and g(T) == tw for g in CHANGES):
                        how['whole'] += 1
                    elif cn and cn in strip_tags(H) and tw in strip_tags(T):
                        how['part'] += 1
                    else:
                        bad.append(f'{where}: {cn!r}/{tw!r} is not the text of {key} ({H[:30]!r}/{T[:30]!r})')
                if by == 'text':
                    if len({h.hant[k] for k in h.by_text[H]}) != 1:
                        bad.append(f'{where}: the keys with the zh-Hans text of {key} differ in zh-Hant')
                elif by == 'id':
                    if not any(x.lower() in key.lower() for x in (*ids, obj.get('file') or '') if x):
                        bad.append(f'{where}: {key} does not name the record id')
                why = h.usable(T, H)
                if why:
                    bad.append(f'{where}: zh-Hant of {key} is {why}')
    total = Counter()
    print(f'{"kind":32} everness   nte  page opencc  empty')
    for kind in sorted(counts):
        c = counts[kind]
        total.update(c)
        print(f'{kind:32} {c["everness"]:8} {c["nte"]:5} {c["page"]:5} {c["opencc"]:6} {c["empty"]:6}')
    print(f'{"total":32} {total["everness"]:8} {total["nte"]:5} {total["page"]:5} {total["opencc"]:6} {total["empty"]:6}')
    print(f"NTE strings checked: {how['whole']} whole, {how['part']} as part of the text (names taken out of a condition)")
    for b in bad[:50]:
        print('FAIL', b)
    if bad:
        sys.exit(f'{len(bad)} violations')
    print('PASS')


if __name__ == '__main__':
    main()
