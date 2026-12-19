# Builds the game-text records from the cached game data, in each page language:
#   records/characters/<slug>.json  archive entries (`profile_detail`), outfit descriptions and the
#                                   skill text (`abilities`, `nouns`; skills_record, pipeline/skill_text.py)
#   records/voices/<slug>.json      voice lines (`voices`: daily and combat), when they were read
#   records/arcs.json               the description of each Arc in the All Arcs table
#   records/items.json              the description of each item on the progression page
#   records/anomalies.json          anomaly commissions, archive files and enemy manual entries (--monsters)
#   records/lists.json              glider skins, mod parts, figurines, gifts, achievements, profile items,
#                                   furniture, ingredients, recipes and café decorations (--lists)
#   records/systems.json            Bond, exploration items and bosses (--systems; pipeline/system_pages.py)
# English, Simplified Chinese, Japanese and Korean come from the nanoka.cc files
# (pipeline/fetch_nanoka.py); Traditional Chinese from everness.info (pipeline/fetch_everness.mjs),
# else, for the anomaly files, enemy manual, lists and system pages, the game's zh-Hant text from
# NTE_Assets (pipeline/nte_assets.py; tw_text), whose origin each record keeps in `tw_from`.
# The text is kept as the game writes it; only line endings are normalised. The exception: text
# that neither has is converted from the Simplified text (OpenCC s2twp, names from the Taiwan pages).
#
#   python3 pipeline/build_records.py [slug ...]
#   python3 pipeline/build_records.py --voices [slug ...]   (voice lines only)
#   python3 pipeline/build_records.py --skills [slug ...]   (skill text only, into the existing records)
#   uv run --with opencc-python-reimplemented pipeline/build_records.py --monsters
#   uv run --with opencc-python-reimplemented pipeline/build_records.py --lists

import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pages import DOCS, cells, sections, table_rows  # noqa: E402
from fetch_nanoka import BASE, CACHE, VERSION, character_ids  # noqa: E402

NANOKA = {'en': 'en', 'zh-cn': 'zh', 'ja': 'ja', 'ko': 'ko'}
EVERNESS = os.path.join(os.path.dirname(__file__), 'cache', 'everness')
OUT = 'records/characters'


def first_cells(md, which):
    # First cells of the table rows in the given sections, with lines such as A → B → C split.
    names = []
    for title, text in sections(md):
        if which(title):
            for row in table_rows(text):
                names += cells(row)[0].split(' → ')
    return names


def arc_names(md):
    # The All Arcs table: the second section of the Arcs page in every language.
    secs = [t for t, _ in sections(md)]
    return first_cells(md, lambda t: t == secs[1])


def item_names(md, skip):
    # Every table after the first section (levels) of the progression page.
    # The Hunter Level section (a table of levels, not items) is left out too.
    from build_pages import L
    hunter = {lab['hunter_h'] for lab in L.values()}
    secs = [t for t, _ in sections(md)]
    return first_cells(md, lambda t: t != secs[0] and t != skip and t not in hunter)


def arc_keys():
    arcs = load(os.path.join(CACHE, 'weapon.json'))
    by = {a['en']: k for k, a in arcs.items()}
    names = arc_names(open(f'{DOCS}/systems/arcs.md', encoding='utf-8').read())
    missing = [n for n in names if n not in by]
    if missing:
        sys.exit(f'Arcs not in weapon.json: {missing}')
    return {n: by[n] for n in names}


def item_keys():
    from build_pages import L
    items = load(os.path.join(CACHE, 'en', 'item.json'))
    by = {}
    for i in items.values():
        by.setdefault(i['name'], []).append(i['id'])
    names = item_names(open(f'{DOCS}/systems/progression.md', encoding='utf-8').read(), L['en']['items_h'])
    bad = {n: by.get(n) for n in names if len(by.get(n, [])) != 1}
    if bad:
        sys.exit(f'items without exactly one match in item.json: {bad}')
    return {n: by[n][0] for n in names}


# The item lists (pipeline/list_pages.py): {list: [item id]} in item.json order. Mod parts whose
# English, Japanese or Korean text is still the Simplified original (or an English name with Han
# characters in it) are left out; so are items
# without a name, and figurine-cabinet entries with no text (the "Remove" button).
# The lists from 2026-12-09 (profile items, furniture, ingredients, recipes, café decorations) leave
# out every item whose English, Japanese or Korean text is still the Simplified original, and
# placeholders; their rows are listed by PROFILE, FURNITURE and the item types below.
LISTS = ('gliders', 'mod-parts', 'figurines', 'gifts')
NEW_LISTS = ('titles', 'namecards', 'frames', 'avatars', 'accessories', 'furniture', 'ingredients', 'recipes', 'cafe')
# Profile items by id prefix; the per-character sets (`Universal_*_<character>`) included. The second
# avatar of each character (`Universal_avatar2_`, a combat avatar "under development") is not listed.
PROFILE = {'titles': ('Title_',), 'namecards': ('BusinessCard_', 'Universal_BusinessCard_'),
           'frames': ('Frame_', 'Universal_frame_'), 'avatars': ('Avatar_', 'Universal_avatar1_')}
# Items the café uses: the `cafe` tag, or an English use line that names the café.
CAFE = r'café|Cafe by Origen'
# Furniture sections, read from the item ids (the game data has no furniture category field): an
# override for one id first, then the first pattern that matches. Music: also a record player whose id
# says nothing. Overrides place an item by what its name and use line say it is.
FURNITURE_IDS = {'Furniture_teapoy_009': 'storage', 'Furniture_Ornament_032': 'storage', 'Furniture_Ornament_033': 'storage',
                 'Furniture_cabinet_0010': 'tables', 'Furniture_cabinet_0015': 'tables',
                 **{f'Furniture_FlowerPot_00{n}': 'vases' for n in range(1, 6)},
                 **{f'Furniture_shelf_00{n}': 'plants' for n in range(1, 5)}}
FURNITURE = [('cafe', r'^Store_'), ('figures', r'^Furniture_Figues_'), ('seating', r'^Furniture_Chair_'),
             ('tables', r'^Furniture_teapoy_'), ('storage', r'^Furniture_(cabinet|shelf)_'), ('beds', r'^Furniture_Bed_'),
             ('lighting', r'^Furniture_Light_'), ('rugs', r'^Furniture_carpet'), ('paintings', r'^Furniture_draw_'),
             ('posters', r'^(Big|Small)Poster'), ('screens', r'_pinfeng$'), ('books', r'_book$'), ('vases', r'_handicraft$'),
             ('plants', r'^Furniture_(bonsai|Basin)_|^Flower_|^BigFlower'), ('music', r'^Furniture_(Jukebox|Piano)_'),
             ('aquarium', r'^Furniture_(Fishtank|landscaping)_'), ('collectibles', r'^Furniture_auction_'), ('other', r'')]


def furniture_group(i):
    if i['id'] in FURNITURE_IDS:
        return FURNITURE_IDS[i['id']]
    if (i['context'] or '').startswith('Home decor that plays music'):
        return 'music'
    return next(g for g, pat in FURNITURE if re.search(pat, i['id']))


def translated(data, key):
    # False for an item whose English, Japanese or Korean text is still the Simplified original, an
    # English name with Han characters in it, or a placeholder (<!> in the text, "test" in the id;
    # 测试 is also a real name: Fadia's namecard 测试游戏).
    en = data['en'][key]
    if not en['name'] or re.search(r'[\u4e00-\u9fff]', en['name']) or re.search(r'(^|_)test', key, re.I):
        return False
    if any('<!>' in (data[lang][key][f] or '') for lang in data for f in ('name', 'context')):
        return False
    # Japanese names written in kanji alone (絹豆腐, 牛乳, and 星夜 the same as the Simplified name) are
    # Japanese: a short Japanese text counts as the original only when it is the Simplified text and
    # has a character that Japanese does not write (one outside Shift_JIS).
    def original(lang, f):
        t, zh = data[lang][key][f] or '', data['zh-cn'][key][f] or ''
        if lang == 'ja' and len(t) <= 20:
            return t == zh and not jis(t)
        return chinese(t, lang)
    return not any(original(lang, f) for lang in ('en', 'ja', 'ko') for f in ('name', 'context', 'description'))


def jis(text):
    try:
        text.encode('cp932')
        return True
    except UnicodeEncodeError:
        return False


def label_only(i):
    # True when the English use line only names what the item grants ("Namecard: Deal!"), not how
    # it is obtained.
    ctx, name = (i['context'] or '').rstrip('.').lower(), (i['name'] or '').rstrip('.').lower()
    m = re.fullmatch(r'[a-z ]+: (.+)', ctx)
    return bool(m) and name.endswith(m.group(1)) or bool(re.fullmatch(r'grants an? [a-z ]+', ctx))


def list_keys():
    data = {lang: {i['id']: i for i in load(os.path.join(CACHE, src, 'item.json')).values()} for lang, src in NANOKA.items()}
    out = {k: [] for k in LISTS + NEW_LISTS}
    for key, i in data['en'].items():
        if not i['name']:
            continue
        tags = i.get('tag_ids') or []
        if translated(data, key) and i['type_id'] != 'ITEM_TYPE_QUEST':
            kind = next((k for k, pre in PROFILE.items() if key.startswith(pre)), None)
            if kind:
                out[kind].append(key)
            if i['type_id'] == 'ITEM_TYPE_DECORATION':
                out['accessories'].append(key)
            if i['type_id'] in ('ITEM_TYPE_FURNITURE', 'ITEM_TYPE_BIG_FLOWER') or i['type_id'].startswith('ITEM_TYPE_LANDSPACE'):
                out['furniture'].append(key)
            if i['type_id'] == 'ITEM_TYPE_COOK_MATERIAL':
                out['ingredients'].append(key)
            if i['type_id'] == 'ITEM_TYPE_COOK_BOOK':
                out['recipes'].append(key)
            if 'cafe' in tags or re.search(CAFE, i['context'] or ''):
                out['cafe'].append(key)
        if i['type_id'] == 'ITEM_TYPE_GLIDE':
            out['gliders'].append(key)
        if i['type_id'] == 'ITEM_TYPE_VEHICLE_SKIN' and not re.search(r'[\u4e00-\u9fff]', i['name']) and not any(
                chinese(data[lang][key][f] or '', lang) for lang in ('en', 'ja', 'ko') for f in ('name', 'context', 'description')):
            out['mod-parts'].append(key)
        if 'FIGURES' in tags and (i['description'] or i['context']):
            out['figurines'].append(key)
        if 'Gift' in tags:
            out['gifts'].append(key)
    return out


def chinese(text, lang):
    # True when English, Japanese or Korean text is the Simplified Chinese original: mostly Han
    # characters, with no kana or hangul to speak of.
    if not text:
        return False
    han = len(re.findall(r'[\u4e00-\u9fff]', text)) / len(text)
    own = len(re.findall(r'[\u3040-\u30ff]' if lang == 'ja' else r'[\uac00-\ud7a3]', text)) / len(text)
    return han > 0.3 and (lang == 'en' or own < 0.02)


def outfit_keys(slug, cid):
    from build_pages import outfit_groups
    md = open(f'{DOCS}/characters/{slug}.md', encoding='utf-8').read()
    data = load(os.path.join(CACHE, 'en', 'character', cid + '.json'))
    groups = outfit_groups(md, {f['name']: f['fashion_id'] for f in data['fashion']}, slug)
    return [k for g in groups for k in g]


def clean(s):
    return s.replace('\r\n', '\n').replace('\r', '\n').strip()


def load(path):
    return json.load(open(path, encoding='utf-8'))


# everness.info edition for a page language whose nanoka.cc text is untranslated.
EDITION = {'en': 'en', 'ja': 'ja'}


def untranslated(text, lang):
    # True when English or Japanese game text is still the Simplified Chinese original
    # (Elyms's archive in 1.5.4): mostly Han characters, and no kana for Japanese.
    if lang not in EDITION or not text:
        return False
    han = len(re.findall(r'[\u4e00-\u9fff]', text)) / len(text)
    kana = len(re.findall(r'[\u3040-\u30ff]', text)) / len(text)
    return han > 0.3 and (lang == 'en' or kana < 0.02)


def character_data(cid):
    return {lang: load(os.path.join(CACHE, src, 'character', cid + '.json')) for lang, src in NANOKA.items()}


def untranslated_parts(cid):
    # [(lang, 'espers', cid) or (lang, 'cosmetics', fashion_id)] whose text comes from everness.info.
    data, out = character_data(cid), []
    for lang, d in data.items():
        if any(untranslated(e['name'] + e['desc'], lang) for e in d['profile_detail']):
            out.append((lang, 'espers', cid))
        out += [(lang, 'cosmetics', f['fashion_id']) for f in d['fashion'] if untranslated(f['desc'] or '', lang)]
    return out


def record(slug, cid):
    data = character_data(cid)
    archive = {lang: [{'title': clean(e['name']), 'text': clean(e['desc'])} for e in d['profile_detail']] for lang, d in data.items()}
    sources = {lang: f'{BASE}/{src}/character/{cid}.json' for lang, src in NANOKA.items()}
    reads = {}
    # A character whose game data has no archive entries at all (Exe in 1.5.4) needs no everness.info page.
    if archive['en']:
        ev = load(os.path.join(EVERNESS, cid + '.json'))
        archive['zh-tw'] = [{'title': clean(e['title']), 'text': clean(e['text'])} for e in ev['entries']]
        sources['zh-tw'], reads['zh-tw'] = ev['url'], ev['read']
    fixes = untranslated_parts(cid)
    for lang, part, key in fixes:
        if part == 'espers':
            e = zh_tw(f'{key}.{EDITION[lang]}')
            archive[lang] = [{'title': clean(x['title']), 'text': clean(x['text'])} for x in e['entries']]
            sources[lang], reads[lang] = e['url'], e['read']
    # A character whose archive the game has not opened yet has one placeholder entry.
    if [e['title'] for e in archive['en']] in (['Profile locked'], []):
        archive = {}
    counts = {lang: len(v) for lang, v in archive.items()}
    if archive and len(set(counts.values())) != 1:
        sys.exit(f'{slug}: archive entry counts differ: {counts}')

    outfits = {}
    for lang, d in data.items():
        for f in d['fashion']:
            outfits.setdefault(f['fashion_id'], {})[lang] = {'name': clean(f['name']), 'text': clean(f['desc'] or '')}
    for fid, o in outfits.items():
        p = os.path.join(EVERNESS, fid + '.json')
        if os.path.exists(p):
            e = load(p)
            o['zh-tw'] = {'name': e['name'], 'text': e['description'], 'url': e['url'], 'read': e['read']}
    for lang, part, key in fixes:
        if part == 'cosmetics':
            e = zh_tw(f'{key}.{EDITION[lang]}')
            outfits[key][lang] = {'name': e['name'], 'text': e['description'], 'url': e['url'], 'read': e['read']}

    return {
        'slug': slug,
        'id': cid,
        'version': VERSION,
        'sources': sources,
        'reads': reads,
        'archive': archive,
        'outfits': outfits,
        'skills': skills_record(slug, cid),
    }


SKILL_MISMATCH = []  # (slug, what, everness text, NTE_Assets text): printed after each run


def skills_record(slug, cid):
    # The text of the four skills and the two passives, phase by phase: name, brief text
    # (`simple_desc`, else `desc`) and full text (`desc`), and the terms (`nouns`) that text points to,
    # in every language, with the game's markup (pipeline/skill_text.py). Traditional Chinese from the
    # skill tab of everness.info (fetch_everness.mjs --skills), else from NTE_Assets zh-Hant; each
    # everness.info string is compared with NTE_Assets and a difference is reported, not resolved.
    # None for a character whose game data holds a placeholder (Exe in 1.5.4: untranslated text).
    from skill_text import TYPES, clean as sclean, nouns, phase_name, shown
    data = character_data(cid)
    shown_all = {lang: [a for a in d['abilities'] if a['type'] in TYPES] for lang, d in data.items()}
    if placeholder_skills(data['en']):
        return None
    zh = shown_all['zh-cn']
    for lang, ab in shown_all.items():
        if [a['type'] for a in ab] != [a['type'] for a in zh] or [len(a['phases']) for a in ab] != [len(a['phases']) for a in zh]:
            sys.exit(f"{slug}: the {lang} skills have other phases than the Simplified ones: "
                     f"{[(a['type'], len(a['phases'])) for a in ab]} / {[(a['type'], len(a['phases'])) for a in zh]}")
    p = os.path.join(EVERNESS, cid + '.skills.json')
    ev = load(p) if os.path.exists(p) else None
    cards = None
    if ev:
        allz = data['zh-cn']['abilities']
        if len(ev['cards']) != len(allz):
            sys.exit(f"{slug}: everness.info shows {len(ev['cards'])} skills, the game data {len(allz)}")
        cards = [dict(c, phases=everness_phases(slug, c, a)) for c, a in zip(ev['cards'], allz) if a['type'] in TYPES]

    def tw(field, raw, ev_text, ids=(), patterns=()):
        # (text, origin): everness.info's text, else NTE_Assets; a difference between them is reported.
        t, o = nte().get(raw, 'skills', ids, patterns)
        if ev_text is not None:
            if t is not None and shown(t) != shown(ev_text):
                # everness.info showing the text of another phase (Chaos in 1.5.4: its brief texts are
                # one phase off) is a misplaced text, not another wording: NTE_Assets's text, whose
                # Simplified text is this phase's, is taken. Any other difference keeps everness.info's.
                other = [k for k, v in nte().hant.items() if v and shown(v) == shown(ev_text) and nte().hans[k] != sclean(raw)]
                SKILL_MISMATCH.append((slug, field + (' (everness.info shows the text of ' + other[0] + '; NTE_Assets taken)' if other else ''), sclean(ev_text), sclean(t)))
                if other:
                    return sclean(t), f"nte:{o['by']}:{o['key']}"
            return sclean(ev_text), 'everness'
        if t is not None:
            return sclean(t), f"nte:{o['by']}:{o['key']}"
        sys.exit(f'{slug}: no Traditional Chinese text for {field}: {sclean(raw)[:60]}')

    abilities = []
    for i, a in enumerate(zh):
        ab = {'type': a['type'], 'phases': []}
        for j, ph in enumerate(a['phases']):
            out = {f: {} for f in ('name', 'brief', 'full')}
            for lang, ablist in shown_all.items():
                q = ablist[i]['phases'][j]
                out['name'][lang] = sclean(q['name'])
                out['full'][lang] = sclean(q['desc'])
                out['brief'][lang] = sclean(q['simple_desc'] if q['simple_desc'] is not None else q['desc'])
            e = cards[i]['phases'][j] if cards else None
            raw = {'name': ph['name'], 'full': ph['desc'], 'brief': ph['simple_desc'] if ph['simple_desc'] is not None else ph['desc']}
            out['tw_from'] = {}
            for f in ('name', 'brief', 'full'):
                out[f]['zh-tw'], out['tw_from'][f] = tw(f"{a['type']} {j + 1} {f}", raw[f], e and e[f])
            # The name the Skills table shows (no slot prefix, no tags).
            out['label'] = {lang: phase_name(n, out['name']['zh-cn'], a['type']) for lang, n in out['name'].items()}
            ab['phases'].append(out)
        abilities.append(ab)

    # The terms the shown text points to, in the game data's order; each must be in every edition.
    used = set()
    for lang, ablist in shown_all.items():
        for a in ablist:
            for ph in a['phases']:
                used.update(nouns(ph['desc'] or '') + nouns(ph['simple_desc'] or ''))
    terms = []
    by_title = {}
    for c in cards or []:
        for t in c['terms']:
            by_title.setdefault(sclean(t['title']), t)
    for n in (data['zh-cn'].get('nouns') or {}).values():
        if n['id'] not in used:
            continue
        term = {'id': n['id']}
        for lang, d in data.items():
            m = next((x for x in (d.get('nouns') or {}).values() if x['id'] == n['id']), None)
            if not m:
                sys.exit(f"{slug}: term {n['id']} is not in the {lang} game data")
            term[lang] = {'title': sclean(m['title']), 'desc': sclean(m['desc'])}
        title_t, _ = nte().get(n['title'], 'skills', [n['id']], ['{id}_name'])
        e = by_title.get(sclean(title_t)) if title_t else None
        if cards and not e:
            # everness.info lists a term under each skill whose text points to it.
            SKILL_MISMATCH.append((slug, f"term {n['id']}", 'not on everness.info', sclean(title_t or '')))
        title, o1 = tw(f"term {n['id']} title", n['title'], e and e['title'], [n['id']], ['{id}_name'])
        desc, o2 = tw(f"term {n['id']} text", n['desc'], e and e['text'], [n['id']], ['{id}_des'])
        term['zh-tw'], term['tw_from'] = {'title': title, 'desc': desc}, {'title': o1, 'desc': o2}
        terms.append(term)
    missing = used - {t['id'] for t in terms}
    if missing:
        sys.exit(f'{slug}: the skill text points to terms the game data lacks: {sorted(missing)}')
    return {'sources': {'zh-tw': ev['url']} if ev else {}, 'reads': {'zh-tw': ev['read']} if ev else {},
            'abilities': abilities, 'nouns': terms, 'city': city_record(slug, data, ev, tw)}


CITY_LEFT_OUT = []  # (slug, skill id, level, why): levels not shown on systems/life-skills


def city_record(slug, data, ev, tw):
    # The Life Skills (abilities of type `city`): each skill's name and the text of each level
    # (`desc`), in every language; Traditional Chinese from everness.info's 都市特技 card ("等級 N: text"
    # per level), else NTE_Assets (ST_CityCharacterAbility/<id>_name, <id>_lv<N>). A level whose text is
    # empty or a placeholder in any language is left out and listed in CITY_LEFT_OUT.
    from nte_assets import PLACEHOLDER
    from skill_text import clean as sclean, plain
    allz = data['zh-cn']['abilities']
    out = []
    for i, a in enumerate(allz):
        if a['type'] != 'city':
            continue
        per = {lang: next(x for x in d['abilities'] if x['id'] == a['id']) for lang, d in data.items()}
        for lang, x in per.items():
            if len(x['phases']) != len(a['phases']):
                sys.exit(f"{slug}: Life Skill {a['id']} has {len(x['phases'])} levels in {lang}, {len(a['phases'])} in Simplified Chinese")
        card = ev['cards'][i] if ev else None
        levels_ev = {}
        if card:
            if card['slot'] != '都市特技':
                sys.exit(f"{slug}: everness.info card {i + 1} is {card['slot']}, the game data a Life Skill")
            for part in re.split(r'(?<!\r)\n\n', card['full']):
                m = re.match(r'等級 (\d+): (.*)$', part, re.S)
                if not m:
                    sys.exit(f"{slug}: everness.info Life Skill {card['name']}: no level in {part[:40]!r}")
                levels_ev[int(m.group(1))] = m.group(2)
        skill = {'id': a['id'], 'name': {lang: sclean(x['name']) for lang, x in per.items()}, 'levels': [], 'tw_from': {}}
        skill['name']['zh-tw'], skill['tw_from']['name'] = tw(f"city {a['id']} name", a['name'], card and card['name'], [a['id']], ['{id}_name'])
        for j, ph in enumerate(a['phases']):
            lv = int(re.sub(r'\D', '', ph['name']))
            texts = {lang: sclean(x['phases'][j]['desc']) for lang, x in per.items()}
            bad = [lang for lang, t in texts.items() if not plain(t).strip() or PLACEHOLDER.search(t)]
            if bad:
                CITY_LEFT_OUT.append((slug, a['id'], lv, 'empty or placeholder in ' + ', '.join(bad)))
                continue
            if any(sclean(x['phases'][j]['simple_desc'] or x['phases'][j]['desc']) != texts[lang] for lang, x in per.items()):
                CITY_LEFT_OUT.append((slug, a['id'], lv, 'note: brief text differs from the full text; the full text is shown'))
            level = {'lv': lv, 'text': texts}
            level['text']['zh-tw'], level['tw_from'] = tw(f"city {a['id']} Lv.{lv}", ph['desc'], levels_ev.get(lv) if card else None, [f"{a['id']}_lv{lv}"], ['{id}'])
            skill['levels'].append(level)
        if skill['levels']:
            out.append(skill)
    return out


def everness_phases(slug, card, ability):
    # [{name, brief, full}] of one skill card of everness.info (fetch_everness.mjs --skills): a skill of
    # several phases gives each as its name on a line, then its text, with an empty line between phases;
    # the game's own line breaks are \r\n there, the page's \n. A skill of one phase has no name line,
    # or one with the skill's name.
    from skill_text import plain
    n = len(ability['phases'])
    expect = [plain(nte().get(p['name'], 'skills')[0] or '').strip() for p in ability['phases']]
    out = []
    for k in ('brief', 'full'):
        text = card[k]
        if n == 1:
            first, *rest = re.split(r'(?<!\r)\n', text, maxsplit=1)
            parts = [(first, rest[0])] if rest and first.strip() in (card['name'], expect[0]) else [(card['name'], text)]
        else:
            parts = [tuple(re.split(r'(?<!\r)\n', p, maxsplit=1) + [''])[:2] for p in re.split(r'(?<!\r)\n\n', text)]
            if len(parts) != n:
                sys.exit(f"{slug}: everness.info shows {len(parts)} phases of {card['name']} ({k}), the game data {n}")
        for j, (name, body) in enumerate(parts):
            if n > 1 and expect[j] and name.strip() != expect[j]:
                sys.exit(f"{slug}: everness.info phase {j + 1} of {card['name']} is {name!r}, NTE_Assets {expect[j]!r}")
            if k == 'brief':
                out.append({'name': name.strip()})
            out[j][k] = body
    return out


def placeholder_skills(character):
    # Pre-release files can include gifts while the English skills are still in
    # Chinese (Exe in 1.5.4). Recheck the file on each build.
    from skill_text import TYPES, plain
    first = next((a for a in character.get('abilities') or [] if a['type'] in TYPES), None)
    if not first or not first.get('phases'):
        return True
    desc = plain(first['phases'][0].get('desc') or '').strip()
    return not desc or chinese(desc, 'en')


def tw_names():
    # {slug: (English names, Traditional Chinese short name)}: the names build_pages links a voice
    # line by, and the page title's last part (異能者·零 gives 零).
    from build_pages import characters, voice_names
    chars = characters()
    names = voice_names(chars)
    return {s: (names[s], t['zh-tw'].split('·')[-1]) for s, t in chars.items()}


TW_NAMES = {}


def voices_record(slug, cid):
    # The voice lines in two lists, daily and combat (`battle`), in the game's order. Traditional
    # Chinese from the voice tab of everness.info, matched by position: each list must have the
    # same length in every language, and a title's parts (split at ·) must match in number.
    data = character_data(cid)
    if not data['en']['voices']['daily']:
        return None
    p = os.path.join(EVERNESS, cid + '.voices.json')
    if not os.path.exists(p):
        return None
    ev = load(p)
    lines = {lang: {k: [{'title': clean(e['name']), 'text': clean(e['desc'])} for e in d['voices'][k]] for k in ('daily', 'battle')}
             for lang, d in data.items()}
    lines['zh-tw'] = {k: [{'title': clean(e['title']), 'text': clean(e['text'])} for e in ev[k]] for k in ('daily', 'battle')}
    for k in ('daily', 'battle'):
        counts = {lang: len(v[k]) for lang, v in lines.items()}
        if len(set(counts.values())) != 1:
            sys.exit(f'{slug}: {k} voice line counts differ: {counts}')
        for a, b in zip(lines['zh-cn'][k], lines['zh-tw'][k]):
            if a['title'].count('·') != b['title'].count('·'):
                sys.exit(f"{slug}: {k} voice lines out of step: {a['title']} / {b['title']}")
        # A line about another character must name that character in its Traditional Chinese
        # title too, so that a reordered list cannot link a line to the wrong character.
        for e, t in zip(lines['en'][k], lines['zh-tw'][k]):
            # A Taiwan title may shorten a three-character name to its first two (明音凜, 明音).
            for other, (en, tw) in TW_NAMES.items():
                if other != slug and any(re.search(r'\b' + re.escape(n) + r'\b', e['title']) for n in en) and tw[:2] not in t['title']:
                    sys.exit(f"{slug}: {k} voice line {e['title']!r} has the Traditional Chinese title {t['title']!r}, without {tw}")
        empty = [(lang, e['title']) for lang, v in lines.items() for e in v[k] if not e['text']]
        if empty:
            sys.exit(f'{slug}: voice lines without text: {empty}')
    return {
        'slug': slug,
        'id': cid,
        'version': VERSION,
        'sources': {lang: f'{BASE}/{src}/character/{cid}.json' for lang, src in NANOKA.items()} | {'zh-tw': ev['url']},
        'reads': {'zh-tw': ev['read']},
        'lines': lines,
    }


def zh_tw(key):
    p = os.path.join(EVERNESS, key + '.json')
    if not os.path.exists(p):
        sys.exit(f'{key}: no Traditional Chinese text in {EVERNESS}; run pipeline/fetch_everness.mjs')
    return load(p)


def arcs_record():
    out = {}
    for name, key in arc_keys().items():
        o = {}
        for lang, src in NANOKA.items():
            d = load(os.path.join(CACHE, src, 'weapon', key + '.json'))
            o[lang] = {'name': clean(d['name']), 'text': clean(d['description'] or '')}
        e = zh_tw(key)
        o['zh-tw'] = {'name': e['name'], 'text': e['description'], 'url': e['url'], 'read': e['read']}
        out[key] = o
    return {'version': VERSION, 'sources': {lang: f'{BASE}/{src}/weapon/' for lang, src in NANOKA.items()}, 'arcs': out}


def items_record():
    data = {lang: {i['id']: i for i in load(os.path.join(CACHE, src, 'item.json')).values()} for lang, src in NANOKA.items()}
    out = {}
    for name, key in item_keys().items():
        o = {lang: {'name': clean(d[key]['name']), 'text': clean(d[key]['description'] or '')} for lang, d in data.items()}
        e = zh_tw(key)
        if '\n' in clean(data['zh-cn'][key]['context'] or ''):
            sys.exit(f'{key}: the use text has several lines; the Traditional Chinese page cannot be split')
        o['zh-tw'] = {'name': e['name'], 'text': e['description'], 'url': e['url'], 'read': e['read']}
        out[key] = o
    return {'version': VERSION, 'sources': {lang: f'{BASE}/{src}/item.json' for lang, src in NANOKA.items()}, 'items': out}


def tw_glossary():
    # {Simplified name: Taiwan name} for the conversion of the anomaly and enemy text, longest
    # first: character names (page titles), the Anomaly Hunt bosses of the progression page
    # (its Taiwan names, matched to the game's Simplified names through the English rows),
    # the Han names of the names page, the names quoted on the version pages and in the
    # achievements that everness.info shows.
    from build_pages import characters
    out = {}
    for t in characters().values():
        for cn, tw in zip([t['zh-cn']] + t['zh-cn'].split('·'), [t['zh-tw']] + t['zh-tw'].split('·')):
            out[cn] = tw
    zh = {clean(v['en']): clean(v['zh']) for v in load(os.path.join(CACHE, 'monster.json')).values()}
    rows = lambda md: [cells(r) for r in table_rows(md) if len(cells(r)) == 3]
    for en, tw in zip(rows(open(f'{DOCS}/systems/progression.md', encoding='utf-8').read()), rows(open(f'{DOCS}/zh-tw/systems/progression.md', encoding='utf-8').read())):
        m, n = re.search(r'Anomaly Hunt:? "?([^"]+)"?$', en[1]), re.search(r'異象追獵「(.+)」$', tw[1])
        if m and n and m.group(1) in zh:
            out[zh[m.group(1)]] = n.group(1)
    for r in table_rows(open(f'{DOCS}/zh-tw/names.md', encoding='utf-8').read()):
        c = cells(r)
        if len(c) == 5 and re.fullmatch(r'[一-鿿·]{2,}', c[1]) and re.fullmatch(r'[一-鿿·]{2,}', c[2]):
            out[c[2]] = c[1]
    # Names quoted on the version pages (Taiwan notices), paired in order with the same names on
    # the Simplified pages that scripts/to-zh-cn.py writes from them: anomaly commissions and events.
    for f in sorted(glob.glob(f'{DOCS}/zh-tw/versions/*.md')):
        q = lambda path: re.findall(r'「([^」\n]+)」', open(path, encoding='utf-8').read())
        tw, cn = q(f), q(f.replace('/zh-tw/', '/zh-cn/'))
        if len(tw) == len(cn):
            for a, b in zip(cn, tw):
                out.setdefault(a, b)
    # Names quoted in the conditions of the achievements that everness.info shows in Traditional
    # Chinese (anomaly commissions, items), paired in order with the Simplified condition's names.
    if os.path.exists(os.path.join(EVERNESS, 'achievements.json')):
        from opencc import OpenCC
        match, _ = achievement_match(OpenCC('s2twp'))
        zh = {a['id']: a for c in load(os.path.join(CACHE, 'zh', 'achievement.json'))['categories'] for a in c['achievements']}
        q = lambda t: re.findall(r'「([^」\n]+)」', t)
        for aid, e in match.items():
            cn, tw = q(clean(zh[aid]['desc'])), q(e['desc'])
            if len(cn) == len(tw):
                for a, b in zip(cn, tw):
                    out.setdefault(a, b)
    return dict(sorted(out.items(), key=lambda kv: -len(kv[0])))


# Forms s2twp leaves that the Taiwan pages write otherwise (AGENTS.md: 計畫, as the site writes it).
TW_FORMS = [('計劃', '計畫'), ('想象', '想像'), ('后街', '後街')]


def to_tw(text, cc, gloss):
    # OpenCC s2twp with the glossary's names kept as the Taiwan pages write them.
    keep = []
    for cn, tw in gloss.items():
        if cn in text:
            text = text.replace(cn, f'{len(keep)}')
            keep.append(tw)
    text = cc.convert(text)
    for a, b in TW_FORMS:
        text = text.replace(a, b)
    return re.sub('(\\d+)', lambda m: keep[int(m.group(1))], text)


# Keys of NTE_Assets derived from an item id, per field of item.json ({id}: the item id; case ignored).
ITEM_KEYS = {
    'name': ['{id}_name', '{id}', 'item_{id}_name', 'Name_{id}'],
    'context': ['{id}_usedesc', '{id}_use', '{id}_Context', '{id}_usedes', '{id}_uesdesc', '{id}_usedec', 'item_{id}_usedesc', '{id}_desc', '{id}_des'],
    'description': ['{id}_desc', '{id}_des', '{id}_description', 'item_{id}_desc', 'Desc_{id}', '{id}_usedesc', '{id}'],
}
def nte():
    # One lookup per run, kept on the nte_assets module (this file also runs as __main__).
    import nte_assets
    if not hasattr(nte_assets, 'shared'):
        nte_assets.shared = nte_assets.Hant()
    return nte_assets.shared


def tw_text(raw, shown, cc, gloss, kind, ids=(), patterns=(), f=None):
    # (Traditional Chinese text, where it is from) for one string the page shows: `raw` is the
    # Simplified game text as nanoka.cc gives it and `shown` what the page shows of it (f(raw)).
    # The game's zh-Hant text from NTE_Assets (pipeline/nte_assets.py) when the mapping holds, put
    # through the same f; else the conversion of `shown`. Origin: 'nte:<id|text>:<key>' or 'opencc';
    # None for an empty string.
    if not shown:
        return shown, None
    t, o = nte().get(raw, kind, ids, patterns)
    if t is not None:
        return (f(t) if f else t), f"nte:{o['by']}:{o['key']}"
    return to_tw(shown, cc, gloss), 'opencc'


def item_tw(z, raw, key, cc, gloss, kind, have=None, f=None):
    # ({field: text}, {field: origin}) of an item's name, use and description (and sources, when z has
    # them): everness.info's text where `have` gives it, else as tw_text gives it.
    src = {'name': 'name', 'use': 'context', 'text': 'description'}
    have, tw, origin = have or {}, {}, {}
    for fld in ('name', 'use', 'text'):
        if fld in have:
            tw[fld], origin[fld] = have[fld], 'everness' if z[fld] else None
        else:
            tw[fld], origin[fld] = tw_text(raw[src[fld]] or '', z[fld], cc, gloss, kind, [key], ITEM_KEYS[src[fld]], f)
    if 'sources' in z:
        pairs = [tw_text(x, clean(x), cc, gloss, kind) for x in raw['sources']]
        tw['sources'], origin['sources'] = [p[0] for p in pairs], [p[1] for p in pairs]
    return tw, origin


def everness_item(e, z):
    # {field: text} that an everness.info item page gives. Its first text line is the use only when the
    # item has one; a page without the use line (noUse) has only the name and description, and an empty
    # description there, for an item the Simplified data describes, is text everness.info lacks.
    if e.get('noUse'):
        return {'name': e['name'], **({'text': e['description']} if e['description'] or not z['text'] else {})}
    body = [x for x in [e['use'], *e['description'].split('\n')] if x]
    use, text = (body[0], body[1:]) if z['use'] else ('', body)
    return {'name': e['name'], 'use': use, 'text': '\n'.join(text)}


def blocks(desc):
    return [b.strip() for b in clean(desc).split('\n\n') if b.strip()]


def archive_parts(desc, titled):
    # An anomaly file is blocks of text separated by empty lines: a quotation (and, in some
    # files, text before the first title), then parts that each start with a title line
    # ("【异象故事】" in Simplified Chinese and Japanese, "[이상 스토리]" in Korean, a bare line in
    # English; the brackets are dropped) and run on over the untitled
    # blocks after it. `titled` holds the indexes of the blocks that start a part, read from the
    # Simplified file, whose titles are marked; every edition has the same blocks.
    bl = blocks(desc)
    first = min(titled) if titled else len(bl)
    quote, parts = bl[0] if first else '', []
    if first > 1:
        parts.append({'title': '', 'text': '\n'.join(bl[1:first])})
    for i in range(first, len(bl)):
        if i in titled:
            title, _, text = bl[i].partition('\n')
            parts.append({'title': re.sub(r'^(?:【(.*)】|\[(.*)\])$', lambda m: m.group(1) or m.group(2), title.strip()), 'text': text.strip()})
        else:
            parts[-1]['text'] = (parts[-1]['text'] + '\n' + bl[i]).strip()
    return quote, parts


def slugify(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


def bare(name):
    return re.sub(r'^[「"“](.*)[」"”]$', r'\1', clean(name))


def monsters_record():
    from opencc import OpenCC
    cc, gloss = OpenCC('s2twp'), tw_glossary()
    index = load(os.path.join(CACHE, 'monster.json'))
    files = {lang: {k: load(os.path.join(CACHE, src, 'monster', k + '.json')) for k, v in index.items() if v['source_type'] in ('DT_Vision', 'DT_MonsterManualConfig')} for lang, src in NANOKA.items()}
    anomalies, enemies, commissions = {}, [], []
    for k in sorted(files['en']):
        en = files['en'][k]
        v = en.get('Vision') or {}
        if v.get('VisionManualId') and v.get('VisionDesc') and v['VisionManualId'] not in anomalies:
            a = {'id': v['VisionManualId'], 'file': k, 'slug': slugify(bare(v['VisionManualName'])), 'code': v['VisionCode']}
            zb = blocks(files['zh-cn'][k]['Vision']['VisionDesc'])
            titled = {i for i, b in enumerate(zb) if re.match(r'【[^】\n]+】(\n|$)', b)}
            for lang in NANOKA:
                d = files[lang][k]['Vision']
                if untranslated(d['VisionDesc'], lang):
                    sys.exit(f'{k}: the {lang} anomaly file is the Simplified Chinese original')
                if len(blocks(d['VisionDesc'])) != len(zb):
                    sys.exit(f'{k}: the {lang} anomaly file has {len(blocks(d["VisionDesc"]))} blocks, the Simplified file {len(zb)}')
                quote, parts = archive_parts(d['VisionDesc'], titled)
                a[lang] = {'name': bare(d['VisionManualName']), 'code': clean(d['VisionCode']), 'permission': clean(d['VisionPermission']), 'level': clean(d['VisionLevel']), 'quote': quote, 'parts': parts}
            z, raw, o = a['zh-cn'], files['zh-cn'][k]['Vision'], {}
            name, o['name'] = tw_text(raw['VisionManualName'], z['name'], cc, gloss, 'anomalies', [a['id']], ['ST_Manual/ManualVision_{id}_name'], bare)
            permission, o['permission'] = tw_text(raw['VisionPermission'], z['permission'], cc, gloss, 'anomalies')
            a['zh-tw'] = {'name': name, 'code': z['code'], 'permission': permission, 'level': z['level']}
            # The file as one text, split into the same blocks and parts as the Simplified file.
            desc, how = nte().get(raw['VisionDesc'], 'anomalies', [a['id']], ['ST_Manual/ManualVision_{id}_des'])
            if desc is not None and len(blocks(desc)) != len(zb):
                nte().refused.append(('anomalies', 'block count differs', clean(raw['VisionDesc']), [how['key']]))
                desc = None
            if desc is not None:
                quote, parts = archive_parts(desc, titled)
                o['desc'] = f"nte:{how['by']}:{how['key']}"
            else:
                quote, parts = to_tw(z['quote'], cc, gloss), [{'title': to_tw(p['title'], cc, gloss), 'text': to_tw(p['text'], cc, gloss)} for p in z['parts']]
                o['desc'] = 'opencc'
            a['zh-tw'].update(quote=quote, parts=parts)
            a['tw_from'] = o
            anomalies[a['id']] = a
        if v.get('VisionName'):
            # An anomaly commission: its name, code and difficulty, the anomaly file it leads to
            # and the enemy manual entry it belongs to.
            c = {'id': v['VisionId'], 'file': k, 'anomaly': v.get('VisionManualId') if v.get('VisionDesc') else None,
                 'enemy': k if index[k]['source_type'] == 'DT_MonsterManualConfig' else None}
            for lang in NANOKA:
                d = files[lang][k]['Vision']
                if untranslated(d['VisionName'], lang):
                    sys.exit(f'{k}: the {lang} anomaly commission name is the Simplified Chinese original')
                c[lang] = {'name': bare(d['VisionName']), 'code': clean(d['VisionCode']), 'difficulty': clean(d['DifficultyDisplayText'])}
            z = c['zh-cn']
            name, origin = tw_text(files['zh-cn'][k]['Vision']['VisionName'], z['name'], cc, gloss, 'commissions', f=bare)
            c['zh-tw'] = {'name': name, 'code': z['code'], 'difficulty': z['difficulty']}
            c['tw_from'] = {'name': origin}
            commissions.append(c)
        if index[k]['source_type'] == 'DT_MonsterManualConfig':
            e = {'id': k, 'sort': en['Sort'], 'type': en['EnemyType'], 'anomaly': v.get('VisionManualId') if v.get('VisionDesc') else None}
            for lang in NANOKA:
                d = files[lang][k]
                if untranslated(d['DiscoveredDesc'], lang):
                    sys.exit(f'{k}: the {lang} enemy manual entry is the Simplified Chinese original')
                e[lang] = {'name': clean(d['MonsterName']), 'place': clean(d['EnemyPlace']), 'text': clean(d['DiscoveredDesc']), 'hint': clean(d['UndiscoveredDesc'] or '')}
            raw, keys = files['zh-cn'][k], {'name': ['ST_AbyssBattle/{id}'], 'place': [], 'text': ['ST_MonsterManual/{id}_Found'], 'hint': ['ST_MonsterManual/{id}_Unfound']}
            pairs = {f: tw_text(raw[field] or '', e['zh-cn'][f], cc, gloss, 'enemies', [k], keys[f])
                     for f, field in (('name', 'MonsterName'), ('place', 'EnemyPlace'), ('text', 'DiscoveredDesc'), ('hint', 'UndiscoveredDesc'))}
            e['zh-tw'], e['tw_from'] = {f: p[0] for f, p in pairs.items()}, {f: p[1] for f, p in pairs.items()}
            enemies.append(e)
    enemies.sort(key=lambda e: e['sort'])
    return {'version': VERSION, 'sources': {lang: f'{BASE}/{src}/monster/' for lang, src in NANOKA.items()}, 'glossary': gloss,
            'anomalies': sorted(anomalies.values(), key=lambda a: a['id']), 'enemies': enemies,
            'commissions': sorted(commissions, key=lambda c: c['en']['code'])}


def achievement_match(cc):
    # {achievement id: everness entry} for the achievements that everness.info's achievements page
    # shows in Traditional Chinese: among the achievements with the same reward, the one whose
    # converted title and condition are closest to the Taiwan text, if clearly closer than the next.
    from difflib import SequenceMatcher
    p = os.path.join(EVERNESS, 'achievements.json')
    if not os.path.exists(p):
        return {}, None
    ev = load(p)
    zh = [a for c in load(os.path.join(CACHE, 'zh', 'achievement.json'))['categories'] for a in c['achievements']]
    out = {}
    for e in ev['entries']:
        score = sorted(((SequenceMatcher(None, cc.convert(clean(a['title'])) + '\n' + cc.convert(clean(a['desc'])), e['title'] + '\n' + e['desc']).ratio(), a['id'])
                        for a in zh if f"x{a['reward']}" == e['reward'][0]), reverse=True)
        if score and score[0][0] >= 0.75 and (len(score) == 1 or score[1][0] < score[0][0] - 0.05):
            if score[0][1] in out:
                sys.exit(f"everness.info achievements page: two entries match {score[0][1]}")
            out[score[0][1]] = e
    return out, ev


def lists_record():
    from opencc import OpenCC
    cc, gloss = OpenCC('s2twp'), tw_glossary()
    data = {lang: {i['id']: i for i in load(os.path.join(CACHE, src, 'item.json')).values()} for lang, src in NANOKA.items()}
    ids = character_ids()
    fans, favor = {}, {}  # favor: the affection a preferring character gains, the same for each of them
    for slug, cid in ids.items():
        character = load(os.path.join(CACHE, 'en', 'character', cid + '.json'))
        if placeholder_skills(character):
            continue
        for g in character.get('preferrable_gifts') or []:
            fans.setdefault(g['item_id'].lower(), []).append(slug)
            favor.setdefault(g['item_id'].lower(), set()).add(g['amount'])
    lists, read = {}, {}
    for name, keys in list_keys().items():
        rows = []
        for key in keys:
            o = {'id': key, 'rarity': data['en'][key]['rarity'], 'type': data['en'][key]['type_id']}
            for lang in NANOKA:
                d = data[lang][key]
                o[lang] = {'name': clean(d['name']), 'use': clean(d['context'] or ''), 'text': clean(d['description'] or ''), 'sources': [clean(x) for x in d['sources']]}
            z = o['zh-cn']
            ep = os.path.join(EVERNESS, key + '.json')
            have = None
            if os.path.exists(ep):
                e = load(ep)
                have = everness_item(e, z)
                read[key] = {'url': e['url'], 'read': e['read']}
            o['zh-tw'], o['tw_from'] = item_tw(z, data['zh-cn'][key], key, cc, gloss, name, have)
            if name == 'gifts':
                o['fans'] = fans.get(key.lower(), [])
                if key.lower() in favor:
                    (o['favor'],) = favor[key.lower()]
            if name in PROFILE or name == 'accessories':
                o['label'] = label_only(data['en'][key])
            if name == 'furniture':
                o['group'] = furniture_group(data['en'][key])
            rows.append(o)
        lists[name] = merged(rows) if name in NEW_LISTS else rows
    match, ev = achievement_match(cc)
    ach = {lang: load(os.path.join(CACHE, src, 'achievement.json'))['categories'] for lang, src in NANOKA.items()}
    cats = []
    for i, c in enumerate(ach['en']):
        cat = {'id': c['id'], 'achievements': []}
        for lang in NANOKA:
            if ach[lang][i]['id'] != c['id']:
                sys.exit(f"achievement.json: category {i} is {ach[lang][i]['id']} in {lang}, {c['id']} in English")
            cat[lang] = {'label': clean(ach[lang][i]['type_label']), 'name': clean(ach[lang][i]['name'])}
        pairs = {f: tw_text(ach['zh-cn'][i][field], cat['zh-cn'][f], cc, gloss, 'achievements') for f, field in (('label', 'type_label'), ('name', 'name'))}
        cat['zh-tw'], cat['tw_from'] = {f: p[0] for f, p in pairs.items()}, {f: p[1] for f, p in pairs.items()}
        for j, a in enumerate(c['achievements']):
            r = {'id': a['id'], 'hidden': a['is_hidden']}
            for lang in NANOKA:
                b = ach[lang][i]['achievements'][j]
                if b['id'] != a['id']:
                    sys.exit(f"achievement.json: achievement {j} of {c['id']} is {b['id']} in {lang}, {a['id']} in English")
                r[lang] = {'title': clean(b['title']), 'desc': clean(b['desc'])}
            e = match.get(a['id'])
            if e:
                r['zh-tw'], r['tw_from'] = {'title': e['title'], 'desc': e['desc']}, {'title': 'everness', 'desc': 'everness'}
            else:
                b = ach['zh-cn'][i]['achievements'][j]
                pairs = {f: tw_text(b[f], r['zh-cn'][f], cc, gloss, 'achievements', [a['id']], [f'ST_Achievement/{{id}}_{suf}'])
                         for f, suf in (('title', 'Title'), ('desc', 'Content'))}
                r['zh-tw'], r['tw_from'] = {f: p[0] for f, p in pairs.items()}, {f: p[1] for f, p in pairs.items()}
            cat['achievements'].append(r)
        cats.append(cat)
    # The café's name as each edition's tag writes it (tag id `cafe`), for the café sections.
    key = lists['cafe'][0]['id']
    cafe = {lang: clean(data[lang][key]['tags'][data['en'][key]['tag_ids'].index('cafe')]) for lang in NANOKA}
    cafe['zh-tw'], cafe_from = tw_text(cafe['zh-cn'], cafe['zh-cn'], cc, gloss, 'cafe')
    return {'version': VERSION, 'sources': {lang: f'{BASE}/{src}/' for lang, src in NANOKA.items()}, 'glossary': gloss, 'cafe_name': cafe, 'cafe_from': cafe_from,
            'everness': read, 'achievements_page': {'url': ev['url'], 'read': ev['read'], 'matched': sorted(match)} if ev else None,
            **lists, 'achievements': cats}


def merged(rows):
    # One row for items whose name, use and description are the same in every edition (two fish
    # tanks, five recipes in 1.5.4), with the places of both.
    out, seen = [], {}
    for o in rows:
        k = tuple((o[lang]['name'], o[lang]['use'], o[lang]['text']) for lang in NANOKA)
        if k in seen:
            first = seen[k]
            for lang in NANOKA:
                first[lang]['sources'] = list(dict.fromkeys(first[lang]['sources'] + o[lang]['sources']))
            tw = dict(zip(first['zh-tw']['sources'], first['tw_from']['sources']))
            for x, f in zip(o['zh-tw']['sources'], o['tw_from']['sources']):
                tw.setdefault(x, f)
            first['zh-tw']['sources'], first['tw_from']['sources'] = list(tw), list(tw.values())
            continue
        seen[k] = o
        out.append(o)
    return out


def save(path, obj):
    json.dump(obj, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    ids = character_ids()
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:] == ['--lists']:
        r = lists_record()
        save('records/lists.json', r)
        print('records/lists.json:', ', '.join(f'{len(r[k])} {k}' for k in LISTS + NEW_LISTS), '|', sum(len(c['achievements']) for c in r['achievements']), 'achievements,',
              len(r['everness']), 'items and', len((r['achievements_page'] or {}).get('matched', [])), 'achievements with Traditional Chinese text from everness.info')
        print(nte().summary())
        sys.exit()
    if sys.argv[1:] == ['--systems']:
        from system_pages import OUT as SYSTEMS, systems_record
        save(SYSTEMS, systems_record())
        print(SYSTEMS, 'written')
        print(nte().summary())
        sys.exit()
    if sys.argv[1:] == ['--monsters']:
        r = monsters_record()
        save('records/anomalies.json', r)
        print('records/anomalies.json:', len(r['commissions']), 'anomaly commissions,', len(r['anomalies']), 'anomaly files,', len(r['enemies']), 'enemy manual entries')
        print(nte().summary())
        sys.exit()
    if not sys.argv[1:]:
        save('records/arcs.json', arcs_record())
        save('records/items.json', items_record())
        print('records/arcs.json, records/items.json written')
    if sys.argv[1:2] == ['--skills']:
        # Skill text only: the rest of each record stays as it was read.
        for slug in sys.argv[2:] or list(ids):
            path = os.path.join(OUT, slug + '.json')
            r = load(path)
            if r['version'] != VERSION:
                sys.exit(f'{slug}: refresh the entire character record for {VERSION} before using --skills')
            r['skills'] = skills_record(slug, ids[slug])
            save(path, r)
            sk = r['skills']
            print(slug, f"{sum(len(a['phases']) for a in sk['abilities'])} phases, {len(sk['nouns'])} terms, "
                        f"{len(sk['city'])} Life Skills with {sum(len(c['levels']) for c in sk['city'])} levels" if sk else 'no skill text (placeholder)')
        for slug, cid, lv, why in CITY_LEFT_OUT:
            print(f'Life Skill {slug} {cid} Lv.{lv}: {why}')
        for slug, what, ev, nt in SKILL_MISMATCH:
            print(f'everness.info and NTE_Assets differ: {slug} {what}\n  everness: {ev}\n  NTE:      {nt}')
        print(len(SKILL_MISMATCH), 'differences between everness.info and NTE_Assets')
        print(nte().summary())
        sys.exit()
    os.makedirs('records/voices', exist_ok=True)
    voices = '--voices' in sys.argv
    TW_NAMES.update(tw_names())
    for slug in [a for a in sys.argv[1:] if a != '--voices'] or list(ids):
        if voices:
            # Voice lines only: the archive and outfit records stay as they were read.
            v = voices_record(slug, ids[slug])
            if v:
                save(os.path.join('records/voices', slug + '.json'), v)
            print(slug, f"{len(v['lines']['en']['daily'])} daily, {len(v['lines']['en']['battle'])} combat voice lines" if v else 'no voice lines read')
            continue
        r = record(slug, ids[slug])
        save(os.path.join(OUT, slug + '.json'), r)
        print(slug, len(r['archive'].get('en', [])), 'entries,', len(r['outfits']), 'outfits')
