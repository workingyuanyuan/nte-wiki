# The game-data parts of three system pages, in every language:
#   systems/affection.md    Bond: the Bond Level table (Affection per level, the stage item each
#                           stage level gives) and the stage items of each character with what they
#                           unlock. The Likeability_ items of story characters (Taygedo, Aubury,
#                           Miles and others) are left out: nothing shows that Bond with them is open,
#                           and two of them carry each other's name.
#   systems/exploration.md  portable anomalies and Taygedo's battle items (name, use, description),
#                           the Lost Locker Keys (codes by block, and the key's own text), the Anomaly
#                           Commissions by district (names from the achievements that complete them),
#                           collectibles (Oracle Stones, Lost Wallets) and the achievements that count them
#   systems/bosses.md       Anomaly Hunt and Anomaly Pilgrimage bosses with their weakness, material
#                           and the characters that use it, Anomaly Hunt stats, High-Risk Commissions
#                           and the rules of their difficulties
# The record is records/systems.json; each page keeps its hand-written sections, and this script
# replaces only the sections whose headings it writes (or adds them at the end).
# English, Simplified Chinese, Japanese and Korean are the game's own editions (nanoka.cc).
# Traditional Chinese is everness.info's Taiwan text where it has the entry
# (pipeline/fetch_everness.mjs --items), else the game's zh-Hant text from NTE_Assets, else the
# Simplified text converted (build_records.tw_text); `tw_from` in the record says which. A page that
# shows text from NTE_Assets cites it in every language.
#
#   python3 pipeline/system_pages.py --fetch      # the High-Risk Commission files (DT_AdvVision) from nanoka.cc
#   uv run --with opencc-python-reimplemented pipeline/build_records.py --systems   # records/systems.json
#   python3 pipeline/build_pages.py                # calls build_systems() at the end
#
# Left out, and why: items whose name or text is a placeholder (`<!>`, 暂无, background
# description stubs), the test copy of Cheese (PortableVision_TestLimitScene), quest items
# (ITEM_TYPE_QUEST, the "Tungsten" switches) and the `Scaled_` puzzle items, whose use outside a
# quest no source states; English, Japanese or Korean text that is still the Simplified original.

import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pages import DOCS, LANGS, PREFIX, cells, characters, md_escape, section, set_nte_source, set_source, table_rows, tw_origins  # noqa: E402
from fetch_nanoka import BASE, CACHE, LANGS as NLANGS, VERSION, character_ids, get  # noqa: E402

NANOKA = {'en': 'en', 'zh-cn': 'zh', 'ja': 'ja', 'ko': 'ko'}
EVERNESS = os.path.join(os.path.dirname(__file__), 'cache', 'everness')
OUT = 'records/systems.json'

# Bond Level at which each stage item is given: the drop tables behind each level's reward, as
# Icy Veins' item pages show them (Acquainted 2, Familiar 4, Close Friends 6, Heartbond 8),
# agreeing with GameWith's list of Bond Level rewards. The Bike Pass level is unknown.
STAGES = ['1', '2', '3', '4', 'bike']
STAGE_LEVEL = {'1': 2, '2': 4, '3': 6, '4': 8}

# Portable anomalies (ITEM_TYPE_IMPORTANT) and Taygedo's battle items (consumables) shown on the
# exploration page, in this order.
PORTABLE = ['PortableVision_Anomaly_058', 'PortableVision_Anomaly_010', 'PortableVision_Anomaly_041', 'PortableVision_Anomaly_059',
            'PortableVision_Anomaly_060', 'PortableVision_Anomaly_061', 'PortableVision_BlueDrawing', 'PortableVision_OrangeDrawing',
            'PortableVision_Hospital_Smoke']
BATTLE = ['PortableVision_Hammer', 'PortableVision_Speaker', 'PortableVision_Spray', 'PortableVision_Truck']

# Collectibles on the exploration page: Oracle Stones and the crystal that shows them, Lost Wallets
# and the cookie that lowers the warrant. everness.info's Taiwan page for Lost_wallet names a later
# item ("團三郎的惡作劇", Danzaburou's Mischief) that game data 1.5.4 lacks, so its Traditional Chinese
# text is taken as for the other text without an everness.info page (NTE_Assets, else converted).
COLLECT = ['OracleStone', 'Divination_Crystal', 'Lost_wallet', 'Item_reduce_sin']
NO_EVERNESS = {'Lost_wallet'}
# Achievements whose conditions name the collectibles, in this order (21's Gifts, ReroRero Phone
# Booths, chests, lost items); Playstation_012 and Playstation_020 repeat explore_20 and explore_18.
COLLECT_ACH = ['explore_16', 'explore_17', 'explore_18', 'explore_19', 'explore_20', 'explore_21', 'interest_35', 'Play_51',
               'Life_79', 'Life_80', 'Life_81']

# Anomaly Commissions: one per achievement "Complete Anomaly Commission X" (Playstation_032 repeats
# explore_41), with the district each lies in. Districts are those of ntestation's 异象委托 page
# (revision of 2026-11-26) that a second source gives too: GameWith's commission list (74175) and Icy
# Veins' overview by area for the five first districts, Icy Veins for Duskmoor and "Lilliput in the
# Looking Glass", The Click's Spooky Cookies guide for "No Rest for the Cookies". Four achievements
# name the anomaly instead of the commission; only ntestation ties each to its commission (赤门 to
# 校园旧时光, 灵感终结者 to 灵感夺回大作战, 素徊偶 to 孤独玩家, 血染妖刀 to 何处是归乡), so their district
# carries ntestation's footnote (NTS_ONLY). 音霸魔王's commission is 律动大师 in the game data's
# monster list.
DISTRICT_OF = {
    'bridge': ['explore_15', 'explore_1', 'explore_2', 'explore_3', 'explore_7', 'explore_6', 'explore_10', 'explore_11', 'explore_13', 'explore_8'],
    'unheard': ['explore_30', 'explore_4', 'explore_5'],
    'illusion': ['explore_12', 'explore_9', 'explore_14', 'explore_33', 'explore_39', 'explore_45'],
    'miguel': ['explore_47', 'explore_48', 'explore_31', 'explore_35', 'explore_37', 'explore_43', 'explore_44', 'explore_42'],
    'herland': ['explore_38', 'explore_32', 'explore_34', 'explore_36', 'explore_40', 'explore_49', 'explore_41', 'explore_46', 'explore_50',
                'explore_51', 'explore_54'],
    'duskmoor': ['explore_57', 'explore_58', 'explore_59', 'explore_60', 'explore_56', 'explore_55', 'explore_61', 'explore_63'],
    'pukaland': ['explore_62', 'explore_64'],
}
NTS_ONLY = {'explore_7', 'explore_10', 'explore_39', 'explore_14'}
NTS_NOTE = '5'  # the label of the hand-written footnote to ntestation's 异象委托 page, the same in every language
# District names: English, Japanese and Korean from the shop names in the game data's item sources
# (Duskmoor and Pukaland from the names page); Traditional Chinese as the other pages write them.
# Unheard Shores has no name in the game data files: English from GameWith and Icy Veins, kept in
# Japanese and Korean, the Simplified name in Traditional characters.
DISTRICTS = {
    'bridge': {'en': 'Bridge Crossings', 'zh-tw': '橋間地', 'zh-cn': '桥间地', 'ja': '橋間地', 'ko': '브릿지 구역'},
    'unheard': {'en': 'Unheard Shores', 'zh-tw': '未聞浦', 'zh-cn': '未闻浦', 'ja': 'Unheard Shores', 'ko': 'Unheard Shores'},
    'illusion': {'en': 'Illusion Town', 'zh-tw': '繪空町', 'zh-cn': '绘空町', 'ja': '絵空町', 'ko': '에소라마치'},
    'miguel': {'en': 'Miguel District', 'zh-tw': '米格爾區', 'zh-cn': '米格尔区', 'ja': 'ミゲル区', 'ko': '미구엘 구역'},
    'herland': {'en': 'New Herland District', 'zh-tw': '新赫蘭德區', 'zh-cn': '新赫兰德区', 'ja': 'ニューホランド', 'ko': '뉴 헤랜드 구역'},
    'duskmoor': {'en': 'Duskmoor', 'zh-tw': '泊暮區', 'zh-cn': '泊暮区', 'ja': '星暮保護区', 'ko': '어스름 구역'},
    'pukaland': {'en': 'Pukaland', 'zh-tw': '噗卡樂園', 'zh-cn': '噗卡乐园', 'ja': 'プカランド', 'ko': '푸카 파라다이스'},
}

ELEMENT = {'UNBAL_BAR_' + k: k for k in ('COSMOS', 'NATURE', 'INCANTATION', 'PSYCHE', 'CHAOS', 'LAKSHANA')}
RES_KEY = {'COSMOS': 'Cosmos', 'NATURE': 'Nature', 'INCANTATION': 'Incantation', 'PSYCHE': 'Psyche', 'CHAOS': 'Chaos', 'LAKSHANA': 'Lakshana'}
# Attribute names: Chinese as pipeline/README.md fixes them; Japanese and Korean from the game data.
ATTR = {
    'en': {'COSMOS': 'Cosmos', 'NATURE': 'Anima', 'INCANTATION': 'Incantation', 'PSYCHE': 'Psyche', 'CHAOS': 'Chaos', 'LAKSHANA': 'Lakshana'},
    'zh-tw': {'COSMOS': '光', 'NATURE': '靈', 'INCANTATION': '咒', 'PSYCHE': '魂', 'CHAOS': '暗', 'LAKSHANA': '相'},
    'zh-cn': {'COSMOS': '光', 'NATURE': '灵', 'INCANTATION': '咒', 'PSYCHE': '魂', 'CHAOS': '暗', 'LAKSHANA': '相'},
    'ja': {'COSMOS': '光', 'NATURE': '霊', 'INCANTATION': '呪', 'PSYCHE': '魂', 'CHAOS': '闇', 'LAKSHANA': '相'},
    'ko': {'COSMOS': '빛', 'NATURE': '령', 'INCANTATION': '주', 'PSYCHE': '혼', 'CHAOS': '암', 'LAKSHANA': '상'},
}

PLACEHOLDER = re.compile(r'<!>|暂无|普通礼物|特殊礼物|测试|background description|Background Description')


def load(path):
    return json.load(open(path, encoding='utf-8'))


def clean(s):
    return (s or '').replace('\r\n', '\n').replace('\r', '\n').strip()


def strip_tags(s):
    return re.sub(r'</?[A-Za-z0-9]*>', '', clean(s))


def fetch():
    # The High-Risk Commission files: one per DT_AdvVision entry of monster.json and language.
    ids = [k for k, v in load(os.path.join(CACHE, 'monster.json')).items() if v['source_type'] == 'DT_AdvVision']
    for lang in NLANGS:
        for m in ids:
            get(f'{BASE}/{lang}/monster/{m}.json', os.path.join(CACHE, lang, 'monster', m + '.json'))
    return ids


# --- record -------------------------------------------------------------------------------

def items():
    return {lang: {i['id']: i for i in load(os.path.join(CACHE, src, 'item.json')).values()} for lang, src in NANOKA.items()}


def han_original(text, lang, zh=None):
    # True when English, Japanese or Korean text is still the Simplified Chinese original: English
    # mostly Han characters; Japanese or Korean the same as the Simplified text, or a longer text
    # mostly Han with no kana or hangul (a short Japanese name in kanji is not).
    if lang == 'zh-cn' or not text:
        return False
    han = len(re.findall(r'[一-鿿]', text)) / len(text)
    if lang == 'en':
        return han > 0.3
    own = len(re.findall(r'[぀-ヿ]' if lang == 'ja' else r'[가-힣]', text)) / len(text)
    return (han > 0 and text == zh) or (len(text) >= 20 and han > 0.3 and own < 0.02)


def item_text(data, key, cc, gloss, read, everness=True, kind='systems'):
    # {lang: {name, use, text}} of an item, and 'tw_from' (where each Traditional Chinese text is from):
    # everness.info where it has the page, else NTE_Assets, else converted (build_records.tw_text).
    from build_records import item_tw
    o = {}
    for lang in NANOKA:
        d = data[lang][key]
        o[lang] = {'name': clean(d['name']), 'use': strip_tags(d['context']), 'text': strip_tags(d['description'])}
        if any(han_original(o[lang][f], lang, strip_tags(data['zh-cn'][key][f2])) for f, f2 in (('name', 'name'), ('use', 'context'), ('text', 'description'))):
            return None
    z = o['zh-cn']
    have = None
    p = os.path.join(EVERNESS, key + '.json')
    if everness and os.path.exists(p):
        e = load(p)
        if e.get('noUse'):
            have = {'name': e['name'], **({'text': e['description']} if e['description'] else {})}
        else:
            have = {'name': e['name'], 'text': e['description'] if z['text'] else '', **({'use': e['use']} if e['use'] else {})}
        read[key] = {'url': e['url'], 'read': e['read']}
    o['zh-tw'], o['tw_from'] = item_tw(z, data['zh-cn'][key], key, cc, gloss, kind, have, strip_tags)
    return o


def char_maps():
    # en page title -> slug, and character id -> slug for the characters with a page.
    chars = characters()
    by_name = {t['en']: s for s, t in chars.items()}
    return chars, by_name, {cid: s for s, cid in character_ids().items()}


def suffix(name):
    return re.split(r'[：:]\s*', name, maxsplit=1)[-1].strip()


def prefix(name):
    return re.split(r'[：:]\s*', name, maxsplit=1)[0].strip()


def bond_record(data, cc, gloss, read):
    chars, by_name, by_cid = char_maps()
    # Affection per Bond Level: the same in every character file that has Bond (gift_reward).
    levels = None
    for f in sorted(glob.glob(os.path.join(CACHE, 'en', 'character', '*.json'))):
        g = load(f).get('gift_reward') or []
        if g:
            lv = [(int(x['level']), x['max_value']) for x in g]
            if levels and lv != levels:
                sys.exit(f'{f}: Bond Level Affection differs from the other characters')
            levels = lv
    people = {}
    for key in data['en']:
        m = re.fullmatch(r'Friendship_(\w+?)_(\w+)', key)
        if not m or m.group(1) not in STAGES:
            continue
        t = item_text(data, key, cc, gloss, read)
        if t is None:
            continue
        cid = m.group(2)
        people.setdefault(cid, {})[m.group(1)] = {'id': key, **{lang: {'name': t[lang]['name'], 'use': t[lang]['use']} for lang in LANGS},
                                                  'tw_from': {f: t['tw_from'][f] for f in ('name', 'use')}}
    # One row per character: Hotori, Daffodill and Jiuyuan have stage items under two ids.
    merged = {}
    for cid, st in people.items():
        any_stage = next(iter(st.values()))
        en = suffix(any_stage['en']['name'])
        slug = by_name.get(en)
        names = {lang: chars[slug][lang] if slug else suffix(any_stage[lang]['name']) for lang in LANGS}
        r = merged.setdefault(en, {'ids': [], 'slug': slug, 'names': names, 'stages': {}})
        r['ids'].append(cid)
        for s, t in st.items():
            if s in r['stages']:
                sys.exit(f'{en}: two {s} stage items')
            r['stages'][s] = t
    rows = sorted(merged.values(), key=lambda r: r['names']['en'])
    stage_names = {}
    for s in STAGES:
        ex = next(r['stages'][s] for r in rows if s in r['stages'])
        stage_names[s] = {lang: prefix(ex[lang]['name']) for lang in LANGS}
    return {'levels': [{'level': lv, 'affection': a, 'stage': next((s for s, l in STAGE_LEVEL.items() if l == lv), None)} for lv, a in levels],
            'stage_names': stage_names, 'characters': rows}


def exploration_record(data, cc, gloss, read):
    out = {'portable': [], 'battle': []}
    for kind, keys in (('portable', PORTABLE), ('battle', BATTLE)):
        for key in keys:
            d = data['en'][key]
            if PLACEHOLDER.search((d['name'] or '') + (d['context'] or '') + (d['description'] or '')):
                sys.exit(f'{key}: placeholder text')
            t = item_text(data, key, cc, gloss, read)
            if t:
                out[kind].append({'id': key, **{lang: t[lang] for lang in LANGS}, 'tw_from': t['tw_from']})
    keys = sorted((k for k in data['en'] if k.startswith('CabinetKey_')), key=lambda k: int(k.split('_')[1]))
    codes = [re.search(r'[A-Z]\d+$', clean(data['en'][k]['name'])).group(0) for k in keys]
    blocks = {}
    for c in codes:
        blocks.setdefault(c[0], []).append(c)
    sample = item_text(data, keys[0], cc, gloss, read)
    out['keys'] = {'count': len(codes), 'blocks': blocks, 'sample': keys[0],
                   'text': {lang: {'name': re.sub(r'\s*-\s*[A-Z]\d+$|-[A-Z]\d+$', '', sample[lang]['name']), 'use': sample[lang]['use'], 'text': sample[lang]['text']} for lang in LANGS},
                   'tw_from': sample['tw_from']}
    out['collectibles'] = []
    for key in COLLECT:
        t = item_text(data, key, cc, gloss, read, everness=key not in NO_EVERNESS)
        if t is None:
            sys.exit(f'{key}: untranslated text')
        out['collectibles'].append({'id': key, **{lang: t[lang] for lang in LANGS}, 'tw_from': t['tw_from']})
    out.update(commissions_record())
    return out


def achievement_texts():
    # {achievement id: {lang: {title, desc}}} from records/lists.json (Traditional Chinese there is
    # everness.info's text or the converted Simplified text).
    lists = load('records/lists.json')
    return {a['id']: {**{lang: a[lang] for lang in LANGS}, 'tw_from': a['tw_from']} for c in lists['achievements'] for a in c['achievements']}


def commission_name(desc, lang):
    m = re.search(r'Commission:\s*(.+?)\.?$', desc) if lang == 'en' else re.search(r'「(.+?)」', desc)
    if not m:
        sys.exit(f'no commission name in {desc!r}')
    return m.group(1).strip()


def commissions_record():
    ach = achievement_texts()
    anomalies = load('records/anomalies.json')
    # Anomaly page of a commission: by the commission's name in the monster list, or by the
    # anomaly's own name where the achievement names the anomaly.
    slug_of = {a['id']: a['slug'] for a in anomalies['anomalies']}
    page = {c['zh-cn']['name']: slug_of[c['anomaly']] for c in anomalies['commissions'] if c['anomaly'] in slug_of}
    page.update({a['zh-cn']['name']: a['slug'] for a in anomalies['anomalies']})
    listed = [k for ks in DISTRICT_OF.values() for k in ks]
    found = [k for k, a in ach.items() if re.search(r'异象委托', a['zh-cn']['desc'])]
    names_seen = {}
    for k in found:
        names_seen.setdefault(commission_name(ach[k]['zh-cn']['desc'], 'zh-cn'), []).append(k)
    missing = [ks for ks in names_seen.values() if not set(ks) & set(listed)]
    if missing or len(listed) != len(set(listed)) or len(listed) != len(names_seen):
        sys.exit(f'commission achievements and DISTRICT_OF differ: {missing}')
    rows = []
    for district, ks in DISTRICT_OF.items():
        for k in ks:
            names = {lang: commission_name(ach[k][lang]['desc'], lang) for lang in LANGS}
            # The Traditional Chinese name is quoted in the achievement's condition: it is from where that is.
            rows.append({'id': k, 'district': district, 'one_source': k in NTS_ONLY, 'anomaly': page.get(names['zh-cn']), 'names': names,
                         'tw_from': {'name': ach[k]['tw_from']['desc']}})
    extra = [{'id': k, 'names': ach[k]} for k in COLLECT_ACH]
    return {'commissions': rows, 'districts': DISTRICTS, 'collect_achievements': extra}


def monster(lang, key):
    return load(os.path.join(CACHE, NANOKA[lang], 'monster', key + '.json'))


def users(data):
    # {material id: [character id]} from the character files' ascension and skill costs.
    out = {}
    for f in sorted(glob.glob(os.path.join(CACHE, 'en', 'character', '*.json'))):
        d = load(f)
        s = json.dumps(d['breakthrough']) + json.dumps([a.get('materials') for a in d['abilities']])
        for m in set(re.findall(r'Worldboss_material_\d+|weeklycloneboss_a\d+_\d+', s)):
            out.setdefault(m, []).append(d['id'])
    return out


def char_cells(cids, chars, by_cid):
    # [{slug or None, names}] of the characters with these ids, one per character.
    out, seen = [], set()
    for cid in cids:
        slug = by_cid.get(cid)
        names = {lang: chars[slug][lang] for lang in LANGS} if slug else None
        if not slug:
            en = load(os.path.join(CACHE, 'en', 'character', cid + '.json'))['name']
            if any(load(os.path.join(CACHE, 'en', 'character', c + '.json'))['name'] == en for c in by_cid):
                continue  # a second file of a character that has a page (Esper Zero)
            names = {lang: clean(load(os.path.join(CACHE, NANOKA.get(lang, 'zh'), 'character', cid + '.json'))['name']) for lang in LANGS}
        key = slug or names['en']
        if key not in seen:
            seen.add(key)
            out.append({'slug': slug, 'names': names})
    return sorted(out, key=lambda c: c['names']['en'])


def mode_boss(source, lang):
    # The boss named in an item's source line: 'Anomaly Hunt "X"', 'Anomaly Hunt: X', '异象追猎「X」'.
    m = re.search(r'[「"]([^」"]+)[」"]$|: (.+)$', source)
    return (m.group(1) or m.group(2)).strip() if m else None


def bosses_record(data, cc, gloss, read):
    from build_records import tw_text
    chars, by_name, by_cid = char_maps()
    use = users(data)
    anomalies = load('records/anomalies.json')
    enemies = {e['id']: e for e in anomalies['enemies']}
    slug_of = {a['id']: a['slug'] for a in anomalies['anomalies']}
    index = load(os.path.join(CACHE, 'monster.json'))

    def material(key):
        t = item_text(data, key, cc, gloss, read)
        return {**{lang: t[lang]['name'] for lang in LANGS}, 'tw_from': t['tw_from']['name']}

    hunts = []
    for key, v in index.items():
        if v['source_type'] != 'DT_MonsterManualConfig' or v.get('enemy_type') != 'WeeklyBoss':
            continue
        en = monster('en', key)
        wb = (en.get('WorldBossID') or '').lower()
        child = next((c for c in en['Child'] if c['Id'].lower() == wb), None)
        if not child or not child.get('WorldLevelArray'):
            sys.exit(f'{key}: no world boss stats')
        top = child['WorldLevelArray'][-1]
        st = top['Stats']
        weak = ELEMENT[child['UnbalBarTypeList'][0]]
        mat = next(k for k in data['en'] if k.startswith('Worldboss_material_0') and en['DropID'] and
                   any(mode_boss(s, 'en') == clean(en['MonsterName']) for s in data['en'][k]['sources']))
        e = enemies[key]
        res = {k: st['DamageResist' + RES_KEY[k] + 'Base'] for k in RES_KEY}
        others = sorted(set(v for k, v in res.items() if k != weak))
        hunts.append({'id': key, 'sort': en['Sort'], 'names': {lang: e[lang]['name'] for lang in LANGS}, 'place': {lang: e[lang]['place'] for lang in LANGS},
                      'tw_from': {f: e['tw_from'][f] for f in ('name', 'place')},
                      'anomaly': slug_of.get(e['anomaly']),
                      'weakness': weak, 'pixels': en['StaminaNum'], 'material': {'id': mat, 'names': material(mat)},
                      'characters': char_cells(use.get(mat, []), chars, by_cid),
                      'levels': [x['MonsterWorldLevel'] for x in child['WorldLevelArray']],
                      'stats': {'level': top['MonsterWorldLevel'], 'hp': st['HPMaxBase'], 'atk': st['AtkBase'], 'def': st['DefBase'],
                                'break': st['UnbalMax'], 'res_weak': res[weak], 'res_other': others}})
    hunts.sort(key=lambda h: h['sort'])

    # Anomaly Pilgrimage bosses: from the materials' sources, so that a boss without an enemy
    # manual entry (Amber Broodmother) is listed too. Traditional Chinese boss names from the
    # Taiwan names on the progression page.
    tw_boss = {}
    for en_r, tw_r in zip(table_rows(open(f'{DOCS}/systems/progression.md', encoding='utf-8').read()),
                          table_rows(open(f'{DOCS}/zh-tw/systems/progression.md', encoding='utf-8').read())):
        a, b = cells(en_r), cells(tw_r)
        if len(a) == 3 and len(b) == 3:
            m, n = re.search(r'Anomaly Pilgrimage:? "?([^"]+)"?$', a[1]), re.search(r'異象巡禮「(.+)」$', b[1])
            if m and n:
                tw_boss[m.group(1)] = n.group(1)
    pilg = {}
    for key in sorted(k for k in data['en'] if re.fullmatch(r'weeklycloneboss_a\d+_\d+', k)):
        src = [s for s in data['en'][key]['sources'] if s.startswith('Anomaly Pilgrimage') and 'Box' not in s]
        if not src:
            continue
        boss = key.rsplit('_', 1)[0]
        if boss not in pilg:
            names = {}
            for lang in NANOKA:
                s = [x for x in data[lang][key]['sources'] if not re.search(r'Box|自选箱|選択箱|선택상자', x)]
                names[lang] = mode_boss(s[0], lang)
            # The Taiwan name the progression page gives, else the name as tw_text gives it.
            names['zh-tw'], origin = (tw_boss[names['en']], 'page') if names['en'] in tw_boss else tw_text(names['zh-cn'], names['zh-cn'], cc, gloss, 'bosses')
            manual = next((k for k, v in index.items() if v.get('en') == names['en'] and v['source_type'] == 'DT_MonsterManualConfig'), None)
            place = {lang: enemies[manual][lang]['place'] for lang in LANGS} if manual else None
            pilg[boss] = {'id': boss, 'names': names, 'place': place, 'pixels': monster('en', manual)['StaminaNum'] if manual else None,
                          'tw_from': {'name': origin, 'place': enemies[manual]['tw_from']['place'] if manual else None}, 'materials': []}
        pilg[boss]['materials'].append({'id': key, 'names': material(key), 'characters': char_cells(use.get(key, []), chars, by_cid)})

    # High-Risk Commissions (DT_AdvVision), in the order of their codes.
    risk = []
    for key, v in index.items():
        if v['source_type'] != 'DT_AdvVision':
            continue
        per, raws = {}, {}
        for lang in NANOKA:
            d = monster(lang, key)
            a = raws[lang] = d['AdvVision'][0] if isinstance(d['AdvVision'], list) else d['AdvVision']
            target = a['TargetDescriptions'][0]['Value']
            m = re.search(r'「([^」]+)」', target) if lang != 'en' else re.match(r'Defeat (.+?) - Difficulty', target)
            rules = [{'difficulty': int(x['Key']), 'text': strip_tags(x['Value'])} for x in a['DetailDescriptions']]
            per[lang] = {'name': re.sub(r'^「(.*)」$', r'\1', clean(a['VisionName'])), 'enemy': m.group(1), 'rules': rules}
            if lang == 'en':
                cond = a['FirstLvlUnlockConditionArray']
                info = {'code': clean(a['VisionCode']), 'levels': [x['Value'] for x in a['CharacterMinLvls']],
                        'seconds': a['ChallengeSecondMap'][0]['Value'], 'difficulties': a['DiffLvlNums'],
                        'hunter': next((c['HunterLevel'] for c in cond if 'HunterLevel' in c), None),
                        'after': 'commission' if any('VisionID' in c for c in cond) else 'quest'}
        for lang in ('en', 'ja', 'ko'):
            if han_original(per[lang]['name'], lang, per['zh-cn']['name']) or any(han_original(r['text'], lang, z['text']) for r, z in zip(per[lang]['rules'], per['zh-cn']['rules'])):
                sys.exit(f'{key}: {lang} text is the Simplified original')
        z, raw = per['zh-cn'], raws['zh-cn']
        name, o_name = tw_text(raw['VisionName'], z['name'], cc, gloss, 'bosses', f=lambda t: re.sub(r'^「(.*)」$', r'\1', t))
        # The enemy as the target line names it (击败「X」·难度1), as for the other languages.
        enemy, o_enemy = tw_text(raw['TargetDescriptions'][0]['Value'], z['enemy'], cc, gloss, 'bosses', f=lambda t: re.search(r'「([^」]+)」', t).group(1))
        rules = [tw_text(x['Value'], r['text'], cc, gloss, 'bosses', f=strip_tags) for x, r in zip(raw['DetailDescriptions'], z['rules'])]
        per['zh-tw'] = {'name': name, 'enemy': enemy, 'rules': [{'difficulty': r['difficulty'], 'text': t} for r, (t, _) in zip(z['rules'], rules)]}
        risk.append({'id': key, **info, **{lang: per[lang] for lang in LANGS},
                     'tw_from': {'name': o_name, 'enemy': o_enemy, 'rules': [o for _, o in rules]}})
    risk.sort(key=lambda r: r['en']['name'])
    return {'hunts': hunts, 'pilgrimages': list(pilg.values()), 'high_risk': risk}


def systems_record():
    from opencc import OpenCC
    from build_records import tw_glossary
    cc, gloss = OpenCC('s2twp'), tw_glossary()
    data = items()
    read = {'affection': {}, 'exploration': {}, 'bosses': {}}
    return {'version': VERSION, 'sources': {lang: f'{BASE}/{src}/' for lang, src in NANOKA.items()},
            'bond': bond_record(data, cc, gloss, read['affection']), 'exploration': exploration_record(data, cc, gloss, read['exploration']),
            'bosses': bosses_record(data, cc, gloss, read['bosses']), 'everness': read}


# --- pages --------------------------------------------------------------------------------

LS = {
    'en': dict(
        levels='Bond Levels', level='Bond Level', affection='Affection for the level', stage='Stage item', stages='Stage items', character='Character', unlocks='Unlocks',
        by_district='Commissions by district', district='District', commissions='Commissions', collect='Collectibles', collect_ach='Collectible achievements', ach='Achievement', cond='Condition',
        at_level='{name} (Bond Level {lv})',
        portable='Portable anomalies', battle='Battle items', item='Item', use='Use', desc='Description', keys='Lost Locker Keys',
        block='Block', codes='Key codes', key_text='The key', key_line='{n} keys in four blocks, A to D; each key opens one "Griddy" locker.',
        hunts='Anomaly Hunts', boss='Boss', weakness='Weakness', material='Material', chars='Characters', pixels='Character Pixels',
        stats_line='Each boss has {n} levels, from {lo} to {hi}{exc}; the values are those of the highest level.', stats_exc=' ({name}: {lo} to {hi})', hunt_stats='Anomaly Hunt stats', lvl='Level', hp='HP', atk='ATK', dfn='DEF', brk='Break gauge', res='RES',
        res_cell='{weak}: {w}; other attributes: {o}', pilg='Anomaly Pilgrimages', place='Location', none_line='No character uses {names} for ascension or skill upgrades.',
        risk='High-Risk Commissions', commission='Commission', code='Code', enemy='Enemy', hunter='Hunter Level', rules_for='Difficulties {d}, {who}:', all='every commission', rules='Difficulty rules', diff='Difficulty', rule='Rules',
        and_=' and ', or_=' or ', sep=', ', dash='—', pct='{x}%', num='{:,}'),
    'zh-tw': dict(
        levels='羈遇等級', level='羈遇等級', affection='該級所需好感度', stage='階段道具', stages='階段道具', character='角色', unlocks='解鎖內容',
        by_district='各區的異象委託', district='區域', commissions='委託', collect='收集品', collect_ach='收集成就', ach='成就', cond='條件',
        at_level='{name}（羈遇等級 {lv}）',
        portable='便攜異象', battle='戰鬥道具', item='道具', use='用途', desc='說明', keys='遺失的儲物櫃鑰匙',
        block='區', codes='鑰匙編號', key_text='鑰匙', key_line='共 {n} 把鑰匙，分為 A 至 D 四區；每把鑰匙打開一個「一格」儲物櫃格口。',
        hunts='異象追獵', boss='首領', weakness='弱點', material='材料', chars='角色', pixels='本性像素',
        stats_line='每個首領有 {n} 個等級，從 {lo} 到 {hi}{exc}；表中數值為最高等級時的數值。', stats_exc='（{name}為 {lo} 到 {hi}）', hunt_stats='異象追獵首領數值', lvl='等級', hp='生命值', atk='攻擊力', dfn='防禦力', brk='傾陷值', res='抗性',
        res_cell='{weak}：{w}；其他屬性：{o}', pilg='異象巡禮', place='地點', none_line='沒有角色在突破或技能升級時使用{names}。',
        risk='危險委託', commission='委託', code='編號', enemy='敵人', hunter='獵人等級', rules_for='難度 {d}，{who}：', all='所有委託', rules='難度規則', diff='難度', rule='規則',
        and_='與', or_='或', sep='、', dash='—', pct='{x}%', num='{:,}'),
    'zh-cn': dict(
        levels='羁遇等级', level='羁遇等级', affection='该级所需好感度', stage='阶段道具', stages='阶段道具', character='角色', unlocks='解锁内容',
        by_district='各区的异象委托', district='区域', commissions='委托', collect='收集品', collect_ach='收集成就', ach='成就', cond='条件',
        at_level='{name}（羁遇等级 {lv}）',
        portable='便携异象', battle='战斗道具', item='道具', use='用途', desc='说明', keys='遗失的储物柜钥匙',
        block='区', codes='钥匙编号', key_text='钥匙', key_line='共 {n} 把钥匙，分为 A 至 D 四区；每把钥匙打开一个「一格」储物柜格口。',
        hunts='异象追猎', boss='首领', weakness='弱点', material='材料', chars='角色', pixels='本性像素',
        stats_line='每个首领有 {n} 个等级，从 {lo} 到 {hi}{exc}；表中数值为最高等级时的数值。', stats_exc='（{name}为 {lo} 到 {hi}）', hunt_stats='异象追猎首领数值', lvl='等级', hp='生命值', atk='攻击力', dfn='防御力', brk='倾陷值', res='抗性',
        res_cell='{weak}：{w}；其他属性：{o}', pilg='异象巡礼', place='地点', none_line='没有角色在突破或技能升级时使用{names}。',
        risk='高危委托', commission='委托', code='编号', enemy='敌人', hunter='猎人等级', rules_for='难度 {d}，{who}：', all='所有委托', rules='难度规则', diff='难度', rule='规则',
        and_='与', or_='或', sep='、', dash='—', pct='{x}%', num='{:,}'),
    'ja': dict(
        levels='絆レベル', level='絆レベル', affection='そのレベルに必要な好感度', stage='段階アイテム', stages='段階アイテム', character='キャラクター', unlocks='解放内容',
        by_district='地区別の異象依頼', district='地区', commissions='依頼', collect='収集品', collect_ach='収集の実績', ach='実績', cond='条件',
        at_level='{name}（絆レベル{lv}）',
        portable='携帯異象', battle='戦闘アイテム', item='アイテム', use='用途', desc='説明', keys='失くした収納ロッカーの鍵',
        block='ブロック', codes='鍵の番号', key_text='鍵', key_line='鍵は{n}本で、A～Dの4ブロックに分かれる。1本の鍵で「ひと枠」収納ロッカーを1つ開けられる。',
        hunts='異象狩り', boss='ボス', weakness='弱点', material='素材', chars='キャラクター', pixels='本性ピクセル',
        stats_line='各ボスには{lo}～{hi}の{n}段階のレベルがあり{exc}、表の値は最高レベルのものである。', stats_exc='（{name}は{lo}～{hi}）', hunt_stats='異象狩りボスのステータス', lvl='レベル', hp='HP', atk='攻撃力', dfn='防御力', brk='ブレイクゲージ', res='耐性',
        res_cell='{weak}：{w}、その他の属性：{o}', pilg='異象巡礼', place='場所', none_line='{names}を突破やスキル強化に使うキャラクターはいない。',
        risk='ハイリスク依頼', commission='依頼', code='コード', enemy='敵', hunter='ハンターレベル', rules_for='難易度{d}、{who}：', all='すべての依頼', rules='難易度ごとのルール', diff='難易度', rule='ルール',
        and_='と', or_='や', sep='、', dash='—', pct='{x}%', num='{:,}'),
    'ko': dict(
        levels='인연 레벨', level='인연 레벨', affection='해당 레벨에 필요한 호감도', stage='단계 아이템', stages='단계 아이템', character='캐릭터', unlocks='해제 내용',
        by_district='구역별 이상 의뢰', district='구역', commissions='의뢰', collect='수집품', collect_ach='수집 업적', ach='업적', cond='조건',
        at_level='{name}(인연 레벨 {lv})',
        portable='휴대용 이상', battle='전투 아이템', item='아이템', use='용도', desc='설명', keys='잃어버린 캐비닛 열쇠',
        block='구역', codes='열쇠 번호', key_text='열쇠', key_line='열쇠는 {n}개이며 A~D 네 구역으로 나뉜다. 열쇠 하나로 「1칸」 캐비닛 하나를 연다.',
        hunts='이상 추적', boss='보스', weakness='약점', material='재료', chars='캐릭터', pixels='본성 픽셀',
        stats_line='보스마다 {lo}–{hi}의 레벨 {n}단계가 있으며{exc}, 표의 값은 가장 높은 레벨의 값이다.', stats_exc='({name}: {lo}–{hi})', hunt_stats='이상 추적 보스 능력치', lvl='레벨', hp='HP', atk='공격력', dfn='방어력', brk='붕괴 게이지', res='저항',
        res_cell='{weak}: {w}, 그 밖의 속성: {o}', pilg='이상 순례', place='장소', none_line='다음 아이템은 어떤 캐릭터의 돌파나 스킬 강화에도 쓰이지 않는다: {names}.',
        risk='고위험 의뢰', commission='의뢰', code='코드', enemy='적', hunter='헌터 레벨', rules_for='난이도 {d}, {who}:', all='모든 의뢰', rules='난이도별 규칙', diff='난이도', rule='규칙',
        and_=', ', or_=', ', sep=', ', dash='—', pct='{x}%', num='{:,}'),
}

GAME_SRC = {
    'en': 'nanoka.cc game data {v}, {what} in {lang}', 'zh-tw': 'nanoka.cc 遊戲資料 {v}，{what}（{lang}）', 'zh-cn': 'nanoka.cc 游戏数据 {v}，{what}（{lang}）',
    'ja': 'nanoka.cc ゲームデータ{v}、{what}（{lang}）', 'ko': 'nanoka.cc 게임 데이터 {v}, {lang} {what}',
}


def cell(text):
    return md_escape(' '.join(clean(text).split())) if text else '—'


def link(c, lang):
    n = md_escape(c['names'][lang])
    return f"[{n}](/{PREFIX[lang]}characters/{c['slug']}/)" if c['slug'] else n


def put(md, heading, body):
    # Replace the section with this heading, or add it at the end.
    body = body.strip('\n') + '\n'
    s = section(md, heading)
    if s:
        nxt = md[s[1]:]
        return md[:s[0]] + '\n' + body + ('\n' + nxt if nxt else '')
    return md.rstrip('\n') + f'\n\n## {heading}\n\n' + body


def table(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '|' + ' --- |' * len(head)]
    out += ['| ' + ' | '.join(r) + ' |' for r in rows]
    return '\n'.join(out)


def affection_parts(rec, lang):
    b, lab = rec['bond'], LS[lang]
    sn = b['stage_names']
    rows = [[str(x['level']), lab['num'].format(x['affection']), md_escape(sn[x['stage']][lang]) if x['stage'] else lab['dash']] for x in b['levels']]
    levels = table([lab['level'], lab['affection'], lab['stage']], rows)
    st = []
    for s in STAGES:
        name = sn[s][lang]
        title = lab['at_level'].format(name=name, lv=STAGE_LEVEL[s]) if s in STAGE_LEVEL else name
        rr = [[link(c, lang), cell(c['stages'][s][lang]['use'])] for c in b['characters'] if s in c['stages']]
        st.append(f'### {md_escape(title)}\n\n' + table([lab['character'], lab['unlocks']], rr))
    return [(lab['levels'], levels), (lab['stages'], '\n\n'.join(st))]


def exploration_parts(rec, lang):
    e, lab = rec['exploration'], LS[lang]
    port = table([lab['item'], lab['use'], lab['desc']], [[cell(i[lang]['name']), cell(i[lang]['use']), cell(i[lang]['text'])] for i in e['portable']])
    bat = table([lab['item'], lab['use'], lab['desc']], [[cell(i[lang]['name']), cell(i[lang]['use']), cell(i[lang]['text'])] for i in e['battle']])
    k = e['keys']
    blocks = table([lab['block'], lab['codes']], [[b, lab['sep'].join(codes)] for b, codes in sorted(k['blocks'].items())])
    t = k['text'][lang]
    text = table([lab['item'], lab['use'], lab['desc']], [[cell(t['name']), cell(t['use']), cell(t['text'])]])
    keys = lab['key_line'].format(n=k['count']) + '\n\n' + blocks + '\n\n' + text
    p = PREFIX[lang]

    def commission(c):
        n = md_escape(c['names'][lang])
        n = f"[{n}](/{p}anomalies/{c['anomaly']}/)" if c['anomaly'] else n
        return n + (f'[^{NTS_NOTE}]' if c['one_source'] else '')
    rows = [[md_escape(e['districts'][d][lang]), lab['sep'].join(commission(c) for c in e['commissions'] if c['district'] == d)]
            for d in e['districts']]
    by_district = table([lab['district'], lab['commissions']], rows)
    coll = table([lab['item'], lab['use'], lab['desc']], [[cell(i[lang]['name']), cell(i[lang]['use']), cell(i[lang]['text'])] for i in e['collectibles']])
    ach = table([lab['ach'], lab['cond']], [[cell(a['names'][lang]['title']), cell(a['names'][lang]['desc'])] for a in e['collect_achievements']])
    return [(lab['portable'], port), (lab['battle'], bat), (lab['keys'], keys),
            (lab['by_district'], by_district), (lab['collect'], coll), (lab['collect_ach'], ach)]


def pct(x):
    return f'{round(x * 100)}%'


def bosses_parts(rec, lang):
    b, lab, v = rec['bosses'], LS[lang], rec['version']
    p = PREFIX[lang]
    mat = lambda m: f"[{md_escape(m['names'][lang])}](/{p}systems/progression/)"
    chs = lambda cs: lab['sep'].join(link(c, lang) for c in cs) or lab['dash']
    boss = lambda h: f"[{md_escape(h['names'][lang])}](/{p}anomalies/{h['anomaly']}/)" if h['anomaly'] else md_escape(h['names'][lang])
    hunts = table([lab['boss'], lab['place'], lab['weakness'], lab['material'], lab['chars']],
                  [[boss(h), md_escape(h['place'][lang]), ATTR[lang][h['weakness']], mat(h['material']), chs(h['characters'])] for h in b['hunts']])
    stats = table([lab['boss'], lab['lvl'], lab['hp'], lab['atk'], lab['dfn'], lab['brk'], lab['res']],
                  [[md_escape(h['names'][lang]), str(h['stats']['level']), lab['num'].format(round(h['stats']['hp'])), lab['num'].format(round(h['stats']['atk'])),
                    lab['num'].format(round(h['stats']['def'])), lab['num'].format(round(h['stats']['break'])) if h['stats']['break'] else lab['dash'],
                    lab['res_cell'].format(weak=ATTR[lang][h['weakness']], w=pct(h['stats']['res_weak']), o=lab['sep'].join(pct(x) for x in h['stats']['res_other']))]
                   for h in b['hunts']])
    # Each boss's levels: the common range, and the bosses whose range differs.
    ranges = [(len(h['levels']), h['levels'][0], h['levels'][-1]) for h in b['hunts']]
    n, lo, hi = max(set(ranges), key=ranges.count)
    exc = ''.join(lab['stats_exc'].format(name=md_escape(h['names'][lang]), lo=r[1], hi=r[2]) for h, r in zip(b['hunts'], ranges) if r != (n, lo, hi))
    stats = lab['stats_line'].format(n=n, lo=lo, hi=hi, exc=exc) + '\n\n' + stats
    rows, unused = [], []
    for g in b['pilgrimages']:
        used = [m for m in g['materials'] if m['characters']]
        unused += [m for m in g['materials'] if not m['characters']]
        for m in used:
            rows.append([md_escape(g['names'][lang]), md_escape(g['place'][lang]) if g['place'] else lab['dash'], mat(m), chs(m['characters'])])
    pilg = table([lab['boss'], lab['place'], lab['material'], lab['chars']], rows)
    if unused:
        names = [md_escape(m['names'][lang]) for m in unused]
        joined = lab['sep'].join(names[:-1]) + lab['or_'] + names[-1] if len(names) > 1 else names[0]
        pilg += '\n\n' + lab['none_line'].format(names=joined)
    risk = table([lab['commission'], lab['code'], lab['enemy'], lab['hunter']],
                 [[md_escape(r[lang]['name']), md_escape(r['code']), md_escape(r[lang]['enemy']), str(r['hunter']) if r['hunter'] else lab['dash']] for r in b['high_risk']])
    # The rules of each difficulty, grouped: commissions that share an English text are named
    # together, in every language, with the text of the first of them.
    groups, texts = {}, {}
    for r in b['high_risk']:
        for x, e in zip(r[lang]['rules'], r['en']['rules']):
            texts.setdefault(e['text'], x['text'])
            groups.setdefault(e['text'], {}).setdefault(x['difficulty'], []).append(r[lang]['name'])
    out = []
    for key, by_diff in groups.items():
        text = texts[key]
        diffs = sorted(by_diff)
        names = by_diff[diffs[0]]
        who = lab['all'] if len(names) == len(b['high_risk']) else lab['sep'].join(md_escape(n) for n in names)
        d = f'{diffs[0]}–{diffs[-1]}' if len(diffs) > 2 else lab['and_'].join(map(str, diffs))
        out.append(lab['rules_for'].format(d=d, who=who) + '\n\n' + '\n'.join('- ' + md_escape(' '.join(l.split())) for l in text.split('\n') if l.strip()))
    rules = '\n\n'.join(out)
    return [(lab['hunts'], hunts), (lab['hunt_stats'], stats), (lab['pilg'], pilg), (lab['risk'], risk), (lab['rules'], rules)]


PAGES = {'affection': affection_parts, 'exploration': exploration_parts, 'bosses': bosses_parts}


RECORD_OF = {'affection': 'bond', 'exploration': 'exploration', 'bosses': 'bosses'}


def build_systems():
    if not os.path.exists(OUT):
        print(OUT, 'missing: run pipeline/build_records.py --systems')
        return
    rec = load(OUT)
    for page, parts in PAGES.items():
        ev = rec['everness'][page]
        for lang in LANGS:
            path = f'{DOCS}/{PREFIX[lang]}systems/{page}.md'
            if not os.path.exists(path):
                sys.exit(f'{path}: the hand-written page must exist first')
            md = open(path, encoding='utf-8').read()
            for heading, body in parts(rec, lang):
                md = put(md, heading, body)
            if ev:
                # One Everness source per page, naming its first item page as the example.
                key = next(iter(ev))
                md = set_source(md, lang, 'item', {'name': example_name(key, lang), **ev[key]}, drop='items/')
            md = set_nte_source(md, lang, tw_origins(rec[RECORD_OF[page]])['nte'])
            open(path, 'w', encoding='utf-8').write(md)
    print('system pages written: affection, exploration, bosses')


def example_name(key, lang):
    # The example page named by the game's own name for the item in the page's language.
    if lang == 'zh-tw':
        return load(os.path.join(EVERNESS, key + '.json'))['name']
    data = load(os.path.join(CACHE, NANOKA[lang], 'item.json'))
    return clean(next(i['name'] for i in data.values() if i['id'] == key))


if __name__ == '__main__':
    if sys.argv[1:] == ['--fetch']:
        print(len(fetch()), 'High-Risk Commission files,', len(NLANGS), 'languages in', CACHE)
