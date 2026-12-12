# The game's own text on the endgame modes page (systems/endgame.md): the use and description of
# the items the page names (the Beyond the Rails currencies, the Fracture Circle's Haniel card and the
# 999 Nights titles), in a table after the last section, in each language's own edition. English,
# Simplified Chinese, Japanese and Korean come from the nanoka.cc item files, Traditional Chinese from
# the everness.info item pages (the Taiwan localisation), never converted.
#
#   python3 pipeline/endgame_pages.py --records   # records/endgame.json, from pipeline/cache/
#   python3 pipeline/endgame_pages.py             # the table in every language (build_pages.py calls it)
#
# Fetch first: pipeline/fetch_nanoka.py (item.json) and
#   CHROMIUM=<chrome-headless-shell> node pipeline/fetch_everness.mjs --items <the ids in ITEMS>

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pages import DOCS, LANGS, PREFIX, L, md_escape, section, set_source  # noqa: E402

RECORD = 'records/endgame.json'
EVERNESS = os.path.join(os.path.dirname(__file__), 'cache', 'everness')
NANOKA = {'en': 'en', 'zh-cn': 'zh', 'ja': 'ja', 'ko': 'ko'}
# Item ids (the `id` field of item.json, which is also the everness.info page name), in table order.
ITEMS = ['Abyss_ticket', 'abysspoint_common', 'NewBieGoals_Display_04', 'Title_FinalTower_001', 'Title_FinalTower_002', 'Title_FinalTower_003']

LAB = {
    'en': dict(head='Item text', item='Item', use='Use'),
    'zh-tw': dict(head='道具說明', item='道具', use='用途'),
    'zh-cn': dict(head='道具说明', item='道具', use='用途'),
    'ja': dict(head='アイテムの説明', item='アイテム', use='用途'),
    'ko': dict(head='아이템 설명', item='아이템', use='용도'),
}


def clean(s):
    return re.sub(r'\r\n?', '\n', s or '').strip()


def build_record():
    from fetch_nanoka import BASE, CACHE, VERSION
    data = {}
    for lang, src in NANOKA.items():
        items = json.load(open(os.path.join(CACHE, src, 'item.json'), encoding='utf-8'))
        data[lang] = {i['id']: i for i in items.values()}
    han = re.compile(r'[一-鿿]')
    out = {}
    for key in ITEMS:
        o = {}
        for lang, d in data.items():
            i = d.get(key) or sys.exit(f'{key}: not in the {lang} item file')
            o[lang] = {'name': clean(i['name']), 'use': clean(i['context']), 'text': clean(i['description'])}
        # An English or Korean edition still in Simplified Chinese is not the game's text in that language.
        for lang in ('en', 'ko'):
            if any(han.search(o[lang][f]) for f in ('name', 'use', 'text')):
                sys.exit(f'{key}: the {lang} text is untranslated')
        path = os.path.join(EVERNESS, f'{key}.json')
        if not os.path.exists(path):
            sys.exit(f'{key}: fetch its everness.info page first (fetch_everness.mjs --items {key})')
        e = json.load(open(path, encoding='utf-8'))
        o['zh-tw'] = {'name': e['name'], 'use': clean(e['use']), 'text': clean(e['description']), 'url': e['url'], 'read': e['read']}
        out[key] = o
    rec = {'version': VERSION, 'sources': {lang: f'{BASE}/{src}/item.json' for lang, src in NANOKA.items()}, 'items': out}
    with open(RECORD, 'w', encoding='utf-8') as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(RECORD, 'written,', len(out), 'items')


def cell(s):
    return md_escape(' '.join(s.split())) if s else '—'


def build_endgame():
    if not os.path.exists(RECORD):
        return
    items = json.load(open(RECORD, encoding='utf-8'))['items']
    for lang in LANGS:
        path = f'{DOCS}/{PREFIX[lang]}systems/endgame.md'
        if not os.path.exists(path):
            continue
        lab = LAB[lang]
        md = open(path, encoding='utf-8').read()
        # Footnote definitions stay at the end of the page, after the table: set them aside
        # before the old table goes, since its section runs to the end of the file.
        m = re.search(r'\n(\[\^[^\]]+\]: .*\n?)+\Z', md)
        body, notes = (md[:m.start()], md[m.start():]) if m else (md, '')
        s = section(body, lab['head'])
        if s:
            body = body[:s[0] - len(f"## {lab['head']}\n")].rstrip('\n') + '\n' + body[s[1]:]
        if not notes and '[^' in body:
            sys.exit(f'{path}: footnote references without definitions')
        rows = [f"| {lab['item']} | {lab['use']} | {L[lang]['desc']} |", '| --- | --- | --- |']
        for key in ITEMS:
            t = items[key][lang]
            rows.append(f"| {cell(t['name'])} | {cell(t['use'])} | {cell(t['text'])} |")
        md = body.rstrip('\n') + f"\n\n## {lab['head']}\n\n" + '\n'.join(rows) + '\n' + ('\n' + notes.strip('\n') + '\n' if notes else '')
        ex = dict(items[ITEMS[0]]['zh-tw'])
        ex['name'] = items[ITEMS[0]][lang]['name']
        md = set_source(md, lang, 'item', ex, drop='items/')
        open(path, 'w', encoding='utf-8').write(md)
    print('Endgame item text written')


if __name__ == '__main__':
    if '--records' in sys.argv[1:]:
        build_record()
    else:
        build_endgame()
