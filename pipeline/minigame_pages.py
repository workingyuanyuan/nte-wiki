# The items of the mini-games on systems/minigames: their names, uses and descriptions as the game
# writes them, one table per mini-game under the page's last section, in each language.
# English, Simplified Chinese, Japanese and Korean come from the nanoka.cc item files; Traditional
# Chinese from everness.info's item pages (pipeline/fetch_everness.mjs), else converted from the
# Simplified text as for the item lists (pipeline/build_records.py --lists).
#
#   python3 pipeline/minigame_pages.py --keys     # item ids, for fetch_everness.mjs --items
#   uv run --with opencc-python-reimplemented pipeline/minigame_pages.py --record   # records/minigames.json
#   python3 pipeline/build_pages.py               # calls build_minigames()
#
# Which items: those whose ids name a permanent mini-game, in item.json order. Left out: items
# whose English, Japanese or Korean text is still the Simplified original, and items that come from
# a time-limited event (Volley Star's "Summer Glow" frame, the Shadow-n-Seek "Gotcha!" frame, the
# Echo Bookmark scratchers, the Pukaland Travelogue album "Wonderlog") or whose source is unknown
# (the "Highest Bidder Wins" title, also a 1.2 event reward; the Pukaland title, frame and namecard),
# and the season rewards: the Going, Going, Gone! season quest and season ranking titles and the
# Volley Star rank titles (Title_bidking_, Title_VolleyballRank_), which no notice shows as
# obtainable outside their season.

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pages import DOCS, LANGS, PREFIX, example, md_escape, section, set_source  # noqa: E402

PAGE = 'systems/minigames.md'
RECORD = 'records/minigames.json'

# (group, id prefixes or ids), in the page's order.
GROUPS = [
    ('races', ['Title_RacingRank_']),
    ('heist', ['RobBankLvExp', 'steal_gold']),
    ('sparrow', ['DefaultBack_', 'DefaulTable_', 'DefaultCard_', 'DefaulTips_', 'DefaultEffect_', 'DefaultRiichiStick_', 'DefaultRiichiEffect_']),
    ('cafe', ['Store_dianzan', 'Store_Table']),
    ('volley', ['Volleyball_', 'MemoryBread']),
    ('auction', ['BidkingCoin_', 'bidding_cabinet_']),
    ('nights', ['Title_FinalTower_']),
    ('pukaland', ['PukalandDiscountCard', 'Pukaland_atmosphere_ticket_', 'Transformer_Pukaland_']),
    ('maze', ['Maze_magiclook', 'PukaPoker']),
    ('spooky', ['HauntedHouse_']),
]

# Labels: the section, the column heads, and each group's heading (the mini-game's name as the
# page's own text writes it).
LM = {
    'en': dict(h='Mini-game items', item='Item', use='Use', desc='Description', groups={
        'races': 'Races', 'heist': 'Pink Paws Heist', 'sparrow': 'Little Sparrow', 'cafe': 'The Cafe by Origen',
        'volley': 'Volley Star', 'auction': 'Going, Going, Gone!', 'nights': '999 Nights', 'pukaland': 'Pukaland',
        'maze': 'Flora Maze', 'spooky': 'Spooky Cookies'}),
    'zh-tw': dict(h='小遊戲道具', item='道具', use='用途', desc='說明', groups={
        'races': '車輛賽事', 'heist': '粉爪大劫案', 'sparrow': '小小麻雀', 'cafe': '一咖舍',
        'volley': '排球之星', 'auction': '即刻落槌', 'nights': '九百九十九夜', 'pukaland': '噗卡樂園',
        'maze': '花籬秘密園', 'spooky': '趣奇詭樂屋'}),
    'zh-cn': dict(h='小游戏道具', item='道具', use='用途', desc='说明', groups={
        'races': '车辆赛事', 'heist': '粉爪大劫案', 'sparrow': '小小麻雀', 'cafe': '一咖舍',
        'volley': '排球之星', 'auction': '即刻落槌', 'nights': '九百九十九夜', 'pukaland': '噗卡乐园',
        'maze': '花篱秘密园', 'spooky': '趣奇诡乐屋'}),
    'ja': dict(h='ミニゲームのアイテム', item='アイテム', use='用途', desc='説明', groups={
        'races': 'レーシング', 'heist': 'にくきゅう大強盗', 'sparrow': '雀荘ジャン', 'cafe': '壱のコーヒー',
        'volley': 'スターズ・バレー', 'auction': '一撃落札', 'nights': '九百九十九夜', 'pukaland': 'プカランド',
        'maze': 'フラワーメイズ', 'spooky': 'ホラー館'}),
    'ko': dict(h='미니게임 아이템', item='아이템', use='용도', desc='설명', groups={
        'races': '카레이싱', 'heist': '핑크퍼스를 털어라', 'sparrow': '마쨩', 'cafe': '별미 카페',
        'volley': '배구 스타', 'auction': '땅땅땅', 'nights': '999일 야화', 'pukaland': '푸카 파라다이스',
        'maze': '시크릿 플라워 가든', 'spooky': '스푸키 쿠키하우스'}),
}


def keys():
    # {group: [item id]} in item.json order, without untranslated items.
    from build_records import CACHE, NANOKA, chinese, load
    data = {lang: {i['id']: i for i in load(os.path.join(CACHE, src, 'item.json')).values()} for lang, src in NANOKA.items()}
    out = {g: [] for g, _ in GROUPS}
    for key, i in data['en'].items():
        if not i['name']:
            continue
        g = next((g for g, ps in GROUPS if any(key.startswith(p) for p in ps)), None)
        if not g:
            continue
        # A Japanese name in kanji alone is Japanese when it differs from the Simplified one.
        if re.search(r'[一-鿿]', i['name']) or any(
                chinese(data[lang][key][f] or '', lang) and (lang == 'en' or data[lang][key][f] == data['zh-cn'][key][f])
                for lang in ('en', 'ja', 'ko') for f in ('name', 'context', 'description')):
            continue
        out[g].append(key)
    return out


def record():
    from opencc import OpenCC
    from build_records import BASE, CACHE, EVERNESS, NANOKA, VERSION, clean, load, to_tw, tw_glossary
    cc, gloss = OpenCC('s2twp'), tw_glossary()
    data = {lang: {i['id']: i for i in load(os.path.join(CACHE, src, 'item.json')).values()} for lang, src in NANOKA.items()}
    groups, read = {}, {}
    for g, ks in keys().items():
        rows = []
        for key in ks:
            o = {'id': key}
            for lang in NANOKA:
                d = data[lang][key]
                o[lang] = {'name': clean(d['name']), 'use': clean(d['context'] or ''), 'text': clean(d['description'] or '')}
            z = o['zh-cn']
            tw = {f: to_tw(z[f], cc, gloss) for f in ('name', 'use', 'text')}
            ep = os.path.join(EVERNESS, key + '.json')
            if os.path.exists(ep):
                # As for the item lists: the page's first text line is the use when the item has one.
                e = load(ep)
                if e.get('noUse'):
                    tw.update(name=e['name'], text=e['description'] or tw['text'])
                else:
                    body = [x for x in [e['use'], *e['description'].split('\n')] if x]
                    use, text = (body[0], body[1:]) if z['use'] else ('', body)
                    tw.update(name=e['name'], use=use, text='\n'.join(text))
                tw.update(url=e['url'], read=e['read'])
                read[key] = {'url': e['url'], 'read': e['read']}
            o['zh-tw'] = tw
            rows.append(o)
        groups[g] = rows
    return {'version': VERSION, 'sources': {lang: f'{BASE}/{src}/item.json' for lang, src in NANOKA.items()},
            'everness': read, 'groups': groups,
            # the page's own name for each mini-game, which an item can share (the tile face "Little Sparrow")
            'labels': {lang: LM[lang]['groups'] for lang in LM}}


def cell(text):
    return md_escape(' '.join(text.split())) if text else '—'


def build_minigames():
    # The section with one table per mini-game, after the page's last section.
    if not os.path.exists(RECORD):
        return
    rec = json.load(open(RECORD, encoding='utf-8'))
    for lang in LANGS:
        path = f'{DOCS}/{PREFIX[lang]}{PAGE}'
        if not os.path.exists(path):
            continue
        lab = LM[lang]
        md = open(path, encoding='utf-8').read()
        s = section(md, lab['h'])
        if s:
            md = md[:s[0] - len(f"## {lab['h']}\n")].rstrip('\n') + '\n' + md[s[1]:]
        parts = []
        for g, rows in rec['groups'].items():
            if not rows:
                continue
            name = lab['groups'][g]
            if name not in md:  # the old section is already cut
                sys.exit(f'{path}: the page does not name {name}')
            t = [f"### {name}", '', f"| {lab['item']} | {lab['use']} | {lab['desc']} |", '| --- | --- | --- |']
            t += [f"| {cell(r[lang]['name'])} | {cell(r[lang]['use'])} | {cell(r[lang]['text'])} |" for r in rows]
            parts.append('\n'.join(t))
        md = md.rstrip('\n') + f"\n\n## {lab['h']}\n\n" + '\n\n'.join(parts) + '\n'
        ex = next((example(r, lang) for rows in rec['groups'].values() for r in rows if 'url' in r['zh-tw']), None)
        md = set_source(md, lang, 'item', ex, drop='items/')
        open(path, 'w', encoding='utf-8').write(md)
    print('mini-game items written,', sum(len(r) for r in rec['groups'].values()), 'per language')


if __name__ == '__main__':
    if sys.argv[1:] == ['--keys']:
        print(','.join(k for ks in keys().values() for k in ks))
    elif sys.argv[1:] == ['--record']:
        r = record()
        json.dump(r, open(RECORD, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(RECORD + ':', ', '.join(f'{len(v)} {k}' for k, v in r['groups'].items()), '|', len(r['everness']), 'with Traditional Chinese from everness.info')
    else:
        sys.exit('usage: minigame_pages.py --keys | --record')
