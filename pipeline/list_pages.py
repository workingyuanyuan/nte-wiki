# Writes the item and achievement lists from records/lists.json (pipeline/build_records.py --lists),
# called by build_pages.py:
#   - items/gliders.md        glider skins: name and description
#   - items/mod-parts.md      vehicle mod parts: name, use (the vehicle and part) and description
#   - items/figurines.md      figurines: name, where they come from and description
#   - items/gifts.md          gifts: name, the characters who prefer them, the affection they gain and
#                             description; then the prices that guide videos show (records/gift-prices.json),
#                             each with a footnote to its video
#   - items/achievements.md   achievements by category: name, condition and whether hidden
#   - items/profile.md        titles, namecards, frames, avatars and accessories: name, how they are
#                             obtained (the sources and the use line, unless it only names the item) and description
#   - items/furniture.md      furniture in sections read from the item ids: name, source and description
#   - items/food.md           ingredients (name, where they are bought, description), recipes (name,
#                             what they unlock) and the décor the café uses (name, use): the items tagged
#                             for it or whose use line names it. Such furniture also stays on the
#                             furniture page, in the section of what it is (café seats: Café seating).
# English, Simplified Chinese, Japanese and Korean are the game's own editions. Traditional Chinese
# is everness.info's Taiwan text where it has the entry, else the game's zh-Hant text from NTE_Assets,
# else the record's conversion of the Simplified text (build_records.tw_text); a page that shows text
# from NTE_Assets cites it in every language.

import json
import os

from build_pages import DOCS, LANGS, PREFIX, TODAY, L, align_dates, characters, md_escape, nte_source, taiwan_share, tw_origins, write_archive, yaml_str

LL = {
    'en': dict(
        groups={'furniture': 'Furniture', 'figurines': 'Figurines', 'flowers': 'Flowers', 'music': 'Music', 'other': 'Other gifts'},
        colon=': ',
        titles={'gliders': 'Glider skins', 'mod-parts': 'Mod parts', 'figurines': 'Figurines', 'gifts': 'Gifts', 'achievements': 'Achievements'},
        desc={'gliders': '{n} glider skins in NTE.', 'mod-parts': '{n} vehicle mod parts in NTE.',
              'figurines': '{n} figurines in NTE, shown in the home figurine cabinet.', 'gifts': '{n} gifts in NTE; {p} of them are preferred by at least one character.',
              'achievements': '{n} achievements in NTE in {c} categories; {h} of them are hidden.'},
        name={'gliders': 'Glider skin', 'mod-parts': 'Mod part', 'figurines': 'Figurine', 'gifts': 'Gift', 'achievements': 'Achievement'},
        favor='Affection when preferred', prices='Prices', price='Price (Fons)', vid='叫我棉被 and 零号攻略组, {name} guide video, Bilibili, in Simplified Chinese ({date})', at='{t}, {ts}', use='Use', source='Source', fans='Preferred by', cond='Condition', hidden='Hidden', yes='Yes',
        src_items='nanoka.cc game data {v}, item list in {lang}', src_ach='nanoka.cc game data {v}, achievement list in {lang}',
        src_char='nanoka.cc game data {v}, character files in {lang} (example: {name})',
        src_evach='Everness, achievements page in Traditional Chinese (read {read})'),
    'zh-tw': dict(
        groups={'furniture': '家具', 'figurines': '手辦', 'flowers': '花', 'music': '音樂', 'other': '其他禮物'},
        colon='：',
        titles={'gliders': '滑翔翼造型', 'mod-parts': '改裝件', 'figurines': '手辦', 'gifts': '禮物', 'achievements': '成就'},
        desc={'gliders': '《異環》的 {n} 款滑翔翼造型。', 'mod-parts': '《異環》的 {n} 個載具改裝件。',
              'figurines': '《異環》的 {n} 個手辦，可擺放在住處的手辦櫃。', 'gifts': '《異環》的 {n} 件禮物，其中 {p} 件有角色偏好。',
              'achievements': '《異環》的 {n} 項成就，分為 {c} 類，其中 {h} 項為隱藏成就。'},
        name={'gliders': '滑翔翼造型', 'mod-parts': '改裝件', 'figurines': '手辦', 'gifts': '禮物', 'achievements': '成就'},
        favor='偏好時好感度', prices='售價', price='售價（方斯）', vid='叫我棉被、零號攻略組，{name}攻略影片，Bilibili（簡體中文，{date}）', at='{t}，{ts}', use='用途', source='來源', fans='偏好的角色', cond='條件', hidden='隱藏', yes='是',
        src_items='nanoka.cc 遊戲資料 {v}，道具列表（{lang}）', src_ach='nanoka.cc 遊戲資料 {v}，成就列表（{lang}）',
        src_char='nanoka.cc 遊戲資料 {v}，角色檔案（{lang}，例：{name}）',
        src_evach='Everness，成就頁面（繁體中文，{read} 讀取）',
        # The caveat names the edition most of the page's text comes from.
        caveat_tw='多數文字出自遊戲台港澳版；其餘出自簡體中文版，以繁體字和台灣用詞寫出，用詞可能與台港澳版不同。',
        caveat_cn='多數文字出自遊戲簡體中文版，以繁體字和台灣用詞寫出；台港澳版的用詞可能不同。'),
    'zh-cn': dict(
        groups={'furniture': '家具', 'figurines': '手办', 'flowers': '花', 'music': '音乐', 'other': '其他礼物'},
        colon='：',
        titles={'gliders': '滑翔翼皮肤', 'mod-parts': '改装件', 'figurines': '手办', 'gifts': '礼物', 'achievements': '成就'},
        desc={'gliders': '《异环》的 {n} 款滑翔翼皮肤。', 'mod-parts': '《异环》的 {n} 个载具改装件。',
              'figurines': '《异环》的 {n} 个手办，可摆放在住处的手办柜。', 'gifts': '《异环》的 {n} 件礼物，其中 {p} 件有角色偏好。',
              'achievements': '《异环》的 {n} 项成就，分为 {c} 类，其中 {h} 项为隐藏成就。'},
        name={'gliders': '滑翔翼皮肤', 'mod-parts': '改装件', 'figurines': '手办', 'gifts': '礼物', 'achievements': '成就'},
        favor='偏好时好感度', prices='售价', price='售价（方斯）', vid='叫我棉被、零号攻略组，{name}攻略视频，Bilibili（简体中文，{date}）', at='{t}，{ts}', use='用途', source='来源', fans='偏好的角色', cond='条件', hidden='隐藏', yes='是',
        src_items='nanoka.cc 游戏数据 {v}，道具列表（{lang}）', src_ach='nanoka.cc 游戏数据 {v}，成就列表（{lang}）',
        src_char='nanoka.cc 游戏数据 {v}，角色档案（{lang}，例：{name}）',
        src_evach='Everness，成就页面（繁体中文，{read} 读取）'),
    'ja': dict(
        groups={'furniture': '家具', 'figurines': 'フィギュア', 'flowers': '花', 'music': '音楽', 'other': 'その他のプレゼント'},
        colon='：',
        titles={'gliders': 'グライダースキン', 'mod-parts': '改造パーツ', 'figurines': 'フィギュア', 'gifts': 'プレゼント', 'achievements': '実績'},
        desc={'gliders': 'NTE（異環）のグライダースキン{n}種。', 'mod-parts': 'NTE（異環）の乗り物の改造パーツ{n}種。',
              'figurines': 'NTE（異環）のフィギュア{n}種。住居のフィギュア棚に飾れる。', 'gifts': 'NTE（異環）のプレゼント{n}種。そのうち{p}種を好むキャラクターがいる。',
              'achievements': 'NTE（異環）の実績{n}件で、{c}つのカテゴリに分かれ、そのうち{h}件は隠し実績である。'},
        name={'gliders': 'グライダースキン', 'mod-parts': '改造パーツ', 'figurines': 'フィギュア', 'gifts': 'プレゼント', 'achievements': '実績'},
        favor='好む場合の好感度', prices='価格', price='価格（ファンス）', vid='叫我棉被・零号攻略组、{name}攻略動画、Bilibili、簡体字中国語（{date}）', at='{t}、{ts}', use='用途', source='入手方法', fans='好むキャラクター', cond='条件', hidden='隠し', yes='はい',
        src_items='nanoka.cc ゲームデータ{v}、アイテム一覧（{lang}）', src_ach='nanoka.cc ゲームデータ{v}、実績一覧（{lang}）',
        src_char='nanoka.cc ゲームデータ{v}、キャラクターファイル（{lang}、例：{name}）',
        src_evach='Everness、実績のページ（繁体字中国語、{read}取得）'),
    'ko': dict(
        groups={'furniture': '가구', 'figurines': '피규어', 'flowers': '꽃', 'music': '음악', 'other': '기타 선물'},
        colon=': ',
        titles={'gliders': '글라이더 스킨', 'mod-parts': '튜닝 부품', 'figurines': '피규어', 'gifts': '선물', 'achievements': '업적'},
        desc={'gliders': '이환(NTE)의 글라이더 스킨 {n}종.', 'mod-parts': '이환(NTE)의 탈것 튜닝 부품 {n}종.',
              'figurines': '이환(NTE)의 피규어 {n}종으로, 집의 피규어 진열장에 놓을 수 있다.', 'gifts': '이환(NTE)의 선물 {n}종으로, 그중 {p}종은 선호하는 캐릭터가 있다.',
              'achievements': '이환(NTE)의 업적 {n}개로, {c}개 분류로 나뉘며 그중 {h}개는 숨겨진 업적이다.'},
        name={'gliders': '글라이더 스킨', 'mod-parts': '튜닝 부품', 'figurines': '피규어', 'gifts': '선물', 'achievements': '업적'},
        favor='선호 시 호감도', prices='가격', price='가격(폰즈)', vid='叫我棉被·零号攻略组, {name} 공략 영상, Bilibili, 중국어 간체({date})', at='{t}, {ts}', use='용도', source='획득처', fans='선호 캐릭터', cond='조건', hidden='숨김', yes='예',
        src_items='nanoka.cc 게임 데이터 {v}, {lang} 아이템 목록', src_ach='nanoka.cc 게임 데이터 {v}, {lang} 업적 목록',
        src_char='nanoka.cc 게임 데이터 {v}, {lang} 캐릭터 파일 (예: {name})',
        src_evach='Everness, 업적 페이지(번체 중국어, {read} 확인)'),
}
ORDER = ['gliders', 'mod-parts', 'figurines', 'gifts', 'achievements', 'profile', 'furniture', 'food']
SRC = {'en': 'en', 'zh-cn': 'zh', 'ja': 'ja', 'ko': 'ko'}
NONE = '—'


def cell(text):
    return md_escape(' '.join(text.split())) if text else NONE


def frontmatter(lang, kind, desc, rec, src, taiwan):
    fm = ['---', 'title: ' + yaml_str(LL[lang]['titles'][kind]), 'description: ' + yaml_str(desc), 'aliases:']
    seen = {LL[lang]['titles'][kind]}
    for k in LANGS:
        t = LL[k]['titles'][kind]
        if t not in seen:
            fm.append('  - ' + yaml_str(t))
            seen.add(t)
    fm += ['appliesTo: ' + yaml_str(L[lang]['applies'].format(v=rec['version'])),
           'caveat: ' + yaml_str(L[lang]['caveat'] if lang != 'zh-tw' or taiwan == 1 else LL['zh-tw']['caveat_tw' if taiwan >= 0.5 else 'caveat_cn']),
           f'lastVerified: {TODAY}', 'sidebar:', f'  order: {ORDER.index(kind)}', 'sources:']
    for t, u in src:
        fm += ['  - title: ' + yaml_str(t), '    url: ' + u]
    return '\n'.join(fm + ['---'])


def sources(lang, rec, kind, rows, extra=()):
    lab, base = LL[lang], 'https://static.nanoka.cc/nte/' + rec['version']
    v, langs = rec['version'], L[lang]['langs']
    if kind == 'achievements':
        out = [(lab['src_ach'].format(v=v, lang=langs[k]), f'{base}/{SRC[k]}/achievement.json') for k in SRC]
        page = rec['achievements_page']
        if page and page['matched']:
            out.append((lab['src_evach'].format(read=page['read']), page['url']))
        if tw_origins(rec['achievements'])['nte']:
            out.append(nte_source(lang))
        return out
    out = [(lab['src_items'].format(v=v, lang=langs[k]), f'{base}/{SRC[k]}/item.json') for k in SRC]
    if kind == 'gifts':
        chars = characters()
        slug = next(s for r in rows for s in r['fans'])
        cid = character_id(slug)
        out += [(lab['src_char'].format(v=v, lang=langs[k], name=chars[slug][lang]), f'{base}/{SRC[k]}/character/{cid}.json') for k in SRC]
        out += [(video_title(lang, lab, x, chars), x['url']) for x in videos()[1]]
    # The Traditional Chinese text's source, in every language, as on the progression page.
    ex = next((r for r in rows if r['id'] in rec['everness']), None)
    if ex:
        e = rec['everness'][ex['id']]
        out.append((L[lang]['evx'].format(kind=L[lang]['kinds']['item'], name=ex[lang]['name'], read=e['read']), e['url']))
    if tw_origins(rows, *extra)['nte']:
        out.append(nte_source(lang))
    return out


def character_id(slug):
    from fetch_nanoka import character_ids
    return character_ids()[slug]


def item_page(rec, kind, lang):
    lab, p = LL[lang], PREFIX[lang]
    rows = rec[kind]
    if kind == 'gifts':
        chars = characters()
        desc = lab['desc'][kind].format(n=len(rows), p=sum(1 for r in rows if r['fans']))
    else:
        desc = lab['desc'][kind].format(n=len(rows))
    # Share of the Traditional Chinese strings that are the game's Taiwan text, for the caveat.
    taiwan = taiwan_share(rows)
    fm = frontmatter(lang, kind, desc, rec, sources(lang, rec, kind, rows), taiwan)
    # Columns: the name, then what the list is looked up by, then the game's description.
    cols = {'gliders': [], 'mod-parts': ['use'], 'figurines': ['sources'], 'gifts': ['fans', 'favor']}[kind]
    head = [lab['name'][kind]] + [{'use': lab['use'], 'sources': lab['source'], 'fans': lab['fans'], 'favor': lab['favor']}[c] for c in cols] + [L[lang]['desc']]
    # Gifts come in sections by item type: one table of 175 rows was all that a readability-style
    # extractor kept of the page.
    parts = [(None, rows)] if kind != 'gifts' else [(lab['groups'][g], [r for r in rows if GROUP.get(r['type'], 'other') == g]) for g in GROUPS]
    out = []
    for title, part in parts:
        if not part:
            continue
        if title:
            out += [('\n' if out else '') + '## ' + title, '']
        out += table(lang, kind, lab, cols, head, part, chars if kind == 'gifts' else None)
    if kind == 'gifts':
        out += prices(lang, lab, rows, chars)
    return fm + '\n\n' + '\n'.join(out) + '\n'


def videos():
    """The guide videos that give gift prices, in the order of records/gift-prices.json."""
    if not os.path.exists('records/gift-prices.json'):
        return [], []
    prices = json.load(open('records/gift-prices.json', encoding='utf-8'))['prices']
    srcs = {s['id']: s for s in json.load(open('records/community/sources.json', encoding='utf-8'))['sources']}
    return prices, [srcs[i] for i in dict.fromkeys(p['source'] for p in prices)]


def video_title(lang, lab, src, chars):
    return lab['vid'].format(name=chars[src['subject']][lang], date=src['published'])


def prices(lang, lab, rows, chars):
    # Prices rest on one guide video each, so each row carries a footnote to that video at its gift table
    # (../AGENTS.md, Visible page); the section comes after the game data's tables.
    ps, vids = videos()
    if not ps:
        return []
    name = {r['id']: r[lang]['name'] for r in rows}
    num = {v['id']: i + 1 for i, v in enumerate(vids)}
    out = ['', '## ' + lab['prices'], '', f"| {lab['name']['gifts']} | {lab['price']} |", '| --- | --- |']
    for p in ps:
        out.append(f"| {md_escape(name[p['id']])} | {p['price']:,}[^{num[p['source']]}] |")
    out.append('')
    for v in vids:
        at = next(p['at'] for p in ps if p['source'] == v['id'])
        ts = f"{at // 60}:{at % 60:02d}"
        out.append(f"[^{num[v['id']]}]: [{lab['at'].format(t=video_title(lang, lab, v, chars), ts=ts)}]({v['url']}?t={at})")
    return out


GROUP = {'ITEM_TYPE_FURNITURE': 'furniture', 'ITEM_TYPE_FIGURES': 'figurines', 'ITEM_TYPE_SHOWCASE': 'figurines',
         'ITEM_TYPE_FLOWER': 'flowers', 'ITEM_TYPE_MUSIC': 'music'}
GROUPS = ['furniture', 'figurines', 'flowers', 'music', 'other']


def table(lang, kind, lab, cols, head, rows, chars):
    out = ['| ' + ' | '.join(head) + ' |', '|' + ' --- |' * len(head)]
    for r in rows:
        t = r[lang]
        cs = [md_escape(t['name'])]
        for c in cols:
            if c == 'use':
                cs.append(cell(t['use']))
            elif c == 'sources':
                cs.append(cell(L[lang]['sep'].join(t['sources'])))
            elif c == 'favor':
                cs.append(str(r['favor']) if 'favor' in r else NONE)
            else:
                # Plain names: a link per name made the table so link-dense that a readability-style
                # extractor dropped the page's answer and notes.
                cs.append(L[lang]['sep'].join(md_escape(chars[s][lang]) for s in r['fans']) or NONE)
        cs.append(cell(t['text']))
        out.append('| ' + ' | '.join(cs) + ' |')
    return out


def achievements_page(rec, lang):
    lab = LL[lang]
    cats = rec['achievements']
    n = sum(len(c['achievements']) for c in cats)
    h = sum(1 for c in cats for a in c['achievements'] if a['hidden'])
    desc = lab['desc']['achievements'].format(n=n, c=len(cats), h=h)
    taiwan = taiwan_share(cats)
    fm = frontmatter(lang, 'achievements', desc, rec, sources(lang, rec, 'achievements', None), taiwan)
    body = []
    for c in cats:
        body += [f"## {md_escape(c[lang]['label'])}{lab['colon']}{md_escape(c[lang]['name'])}", '']
        body += [f"| {lab['name']['achievements']} | {lab['cond']} | {lab['hidden']} |", '| --- | --- | --- |']
        for a in c['achievements']:
            body.append(f"| {md_escape(a[lang]['title'])} | {cell(a[lang]['desc'])} | {lab['yes'] if a['hidden'] else NONE} |")
        body.append('')
    return fm + '\n\n' + '\n'.join(body)


def build_lists():
    path = 'records/lists.json'
    if not os.path.exists(path):
        return
    rec = json.load(open(path, encoding='utf-8'))
    for lang in LANGS:
        d = f'{DOCS}/{PREFIX[lang]}items'
        os.makedirs(d, exist_ok=True)
        for kind in ORDER[:4]:
            write_archive(f'{d}/{kind}.md', item_page(rec, kind, lang))
        write_archive(f'{d}/achievements.md', achievements_page(rec, lang))
        for kind in SECTIONED:
            if all(k in rec for k, _ in SECTIONED[kind]):
                write_archive(f'{d}/{kind}.md', sectioned_page(rec, kind, lang))
    for kind in [*ORDER[:4], 'achievements', *SECTIONED]:
        align_dates(f'items/{kind}.md')
    print(len(ORDER), 'item and achievement lists written per language')


# The lists with one section per kind of item (2026-12-09): {page: [(record list, columns)]}.
# Columns: 'obtain' (sources, then the use line unless it only names the item), 'sources', 'use'.
SECTIONED = {
    'profile': [('titles', ['obtain', 'text']), ('namecards', ['obtain', 'text']), ('frames', ['obtain', 'text']),
                ('avatars', ['obtain', 'text']), ('accessories', ['obtain', 'text'])],
    'furniture': [('furniture', ['sources', 'text'])],
    'food': [('ingredients', ['sources', 'text']), ('recipes', ['use']), ('cafe', ['use'])],
}
# Furniture sections in page order; the group of each row is in the record (build_records.FURNITURE).
FURNITURE = ['seating', 'tables', 'storage', 'beds', 'lighting', 'rugs', 'paintings', 'posters', 'screens', 'books', 'vases',
             'other', 'plants', 'aquarium', 'music', 'figures', 'collectibles', 'cafe']
LN = {
    'en': dict(
        titles={'profile': 'Profile items', 'furniture': 'Furniture', 'food': 'Ingredients and recipes'},
        desc={'profile': '{titles} titles, {namecards} namecards, {frames} frames, {avatars} avatars and {accessories} accessories in NTE.',
              'furniture': '{furniture} pieces of furniture and home decor in NTE.',
              'food': '{ingredients} ingredients, {recipes} recipes and {cafe} café decorations in NTE.'},
        heads={'titles': 'Titles', 'namecards': 'Namecards', 'frames': 'Frames', 'avatars': 'Avatars', 'accessories': 'Accessories',
               'ingredients': 'Ingredients', 'recipes': 'Recipes', 'cafe': 'Decorations for {cafe}'},
        row={'titles': 'Title', 'namecards': 'Namecard', 'frames': 'Frame', 'avatars': 'Avatar', 'accessories': 'Accessory',
             'furniture': 'Furniture', 'ingredients': 'Ingredient', 'recipes': 'Recipe', 'cafe': 'Item'},
        obtain='How to obtain', buy='Where to buy',
        groups={'seating': 'Seating', 'tables': 'Tables', 'storage': 'Cabinets and shelves', 'beds': 'Beds', 'lighting': 'Lighting',
                'rugs': 'Rugs', 'paintings': 'Paintings', 'posters': 'Posters', 'screens': 'Screens and dividers', 'books': 'Books',
                'vases': 'Vases and crafts', 'other': 'Other decorations', 'plants': 'Plants and flowerpots',
                'aquarium': 'Fish tanks and aquascapes', 'music': 'Music', 'figures': 'Large figurines',
                'collectibles': 'Auction collectibles', 'cafe': 'Café seating'}),
    'zh-tw': dict(
        titles={'profile': '個人資料外觀', 'furniture': '家具', 'food': '食材與配方'},
        desc={'profile': '《異環》的 {titles} 個稱號、{namecards} 張名片、{frames} 個頭像框、{avatars} 個頭像和 {accessories} 個配飾。',
              'furniture': '《異環》的 {furniture} 件家具與擺設。',
              'food': '《異環》的 {ingredients} 種食材、{recipes} 份配方和 {cafe} 件咖啡廳擺設。'},
        heads={'titles': '稱號', 'namecards': '名片', 'frames': '頭像框', 'avatars': '頭像', 'accessories': '配飾',
               'ingredients': '食材', 'recipes': '配方', 'cafe': '{cafe}擺設'},
        row={'titles': '稱號', 'namecards': '名片', 'frames': '頭像框', 'avatars': '頭像', 'accessories': '配飾',
             'furniture': '家具', 'ingredients': '食材', 'recipes': '配方', 'cafe': '道具'},
        obtain='獲得方式', buy='購買地點',
        groups={'seating': '座椅', 'tables': '桌子', 'storage': '櫃子與架子', 'beds': '床', 'lighting': '燈具', 'rugs': '地毯',
                'paintings': '畫作', 'posters': '海報', 'screens': '屏風與隔板', 'books': '書', 'vases': '花瓶與擺件',
                'other': '其他擺設', 'plants': '盆栽與花盆', 'aquarium': '魚缸與造景', 'music': '音樂', 'figures': '大型手辦',
                'collectibles': '拍賣收藏品', 'cafe': '咖啡廳座位'}),
    'zh-cn': dict(
        titles={'profile': '个人资料外观', 'furniture': '家具', 'food': '食材与配方'},
        desc={'profile': '《异环》的 {titles} 个称号、{namecards} 张名片、{frames} 个头像框、{avatars} 个头像和 {accessories} 个配饰。',
              'furniture': '《异环》的 {furniture} 件家具与摆设。',
              'food': '《异环》的 {ingredients} 种食材、{recipes} 份配方和 {cafe} 件咖啡厅摆设。'},
        heads={'titles': '称号', 'namecards': '名片', 'frames': '头像框', 'avatars': '头像', 'accessories': '配饰',
               'ingredients': '食材', 'recipes': '配方', 'cafe': '{cafe}摆设'},
        row={'titles': '称号', 'namecards': '名片', 'frames': '头像框', 'avatars': '头像', 'accessories': '配饰',
             'furniture': '家具', 'ingredients': '食材', 'recipes': '配方', 'cafe': '道具'},
        obtain='获得方式', buy='购买地点',
        groups={'seating': '座椅', 'tables': '桌子', 'storage': '柜子与架子', 'beds': '床', 'lighting': '灯具', 'rugs': '地毯',
                'paintings': '画作', 'posters': '海报', 'screens': '屏风与隔板', 'books': '书', 'vases': '花瓶与摆件',
                'other': '其他摆设', 'plants': '盆栽与花盆', 'aquarium': '鱼缸与造景', 'music': '音乐', 'figures': '大型手办',
                'collectibles': '拍卖收藏品', 'cafe': '咖啡厅座位'}),
    'ja': dict(
        titles={'profile': 'プロフィール装飾', 'furniture': '家具', 'food': '食材とレシピ'},
        desc={'profile': 'NTE（異環）の称号{titles}種、名刺{namecards}種、アイコンフレーム{frames}種、アイコン{avatars}種、デコパーツ{accessories}種。',
              'furniture': 'NTE（異環）の家具とインテリア{furniture}種。',
              'food': 'NTE（異環）の食材{ingredients}種、レシピ{recipes}種、カフェの装飾{cafe}種。'},
        heads={'titles': '称号', 'namecards': '名刺', 'frames': 'アイコンフレーム', 'avatars': 'アイコン', 'accessories': 'デコパーツ',
               'ingredients': '食材', 'recipes': 'レシピ', 'cafe': '{cafe}の装飾'},
        row={'titles': '称号', 'namecards': '名刺', 'frames': 'アイコンフレーム', 'avatars': 'アイコン', 'accessories': 'デコパーツ',
             'furniture': '家具', 'ingredients': '食材', 'recipes': 'レシピ', 'cafe': 'アイテム'},
        obtain='入手方法', buy='購入場所',
        groups={'seating': '椅子・ソファ', 'tables': 'テーブル', 'storage': '棚・キャビネット', 'beds': 'ベッド', 'lighting': '照明',
                'rugs': 'ラグ', 'paintings': '絵画', 'posters': 'ポスター', 'screens': '屏風・パーティション', 'books': '本',
                'vases': '花瓶・工芸品', 'other': 'その他の装飾', 'plants': '鉢植え・植木鉢', 'aquarium': '水槽・ジオラマ', 'music': '音楽',
                'figures': '大型フィギュア', 'collectibles': 'オークションの収蔵品', 'cafe': 'カフェの席'}),
    'ko': dict(
        titles={'profile': '프로필 꾸미기', 'furniture': '가구', 'food': '식재료와 레시피'},
        desc={'profile': '이환(NTE)의 칭호 {titles}종, 명함 {namecards}종, 프로필 테두리 {frames}종, 프로필 {avatars}종, 액세서리 {accessories}종.',
              'furniture': '이환(NTE)의 가구와 인테리어 {furniture}종.',
              'food': '이환(NTE)의 식재료 {ingredients}종, 레시피 {recipes}종, 카페 장식 {cafe}종.'},
        heads={'titles': '칭호', 'namecards': '명함', 'frames': '프로필 테두리', 'avatars': '프로필', 'accessories': '액세서리',
               'ingredients': '식재료', 'recipes': '레시피', 'cafe': '{cafe} 장식'},
        row={'titles': '칭호', 'namecards': '명함', 'frames': '프로필 테두리', 'avatars': '프로필', 'accessories': '액세서리',
             'furniture': '가구', 'ingredients': '식재료', 'recipes': '레시피', 'cafe': '아이템'},
        obtain='획득 방법', buy='구매처',
        groups={'seating': '의자·소파', 'tables': '테이블', 'storage': '수납장·선반', 'beds': '침대', 'lighting': '조명', 'rugs': '러그',
                'paintings': '그림', 'posters': '포스터', 'screens': '병풍·파티션', 'books': '책', 'vases': '꽃병·공예품',
                'other': '기타 장식', 'plants': '화분', 'aquarium': '어항·조경', 'music': '음악', 'figures': '대형 피규어',
                'collectibles': '경매 소장품', 'cafe': '카페 좌석'}),
}
for _k, _v in LN.items():
    LL[_k]['titles'].update(_v['titles'])
    LL[_k]['desc'].update(_v['desc'])


def obtain(lang, r):
    t = r[lang]
    return [*t['sources'], *([t['use']] if t['use'] and not r.get('label') else [])]


def sectioned_page(rec, kind, lang):
    lab, ln = LL[lang], LN[lang]
    lists = SECTIONED[kind]
    rows = [r for k, _ in lists for r in rec[k]]
    desc = lab['desc'][kind].format(**{k: len(rec[k]) for k, _ in lists})
    # Share of the Traditional Chinese strings that are the game's Taiwan text, for the caveat; the
    # food page heads a section with the café's name.
    extra = [{'tw_from': rec['cafe_from']}] if kind == 'food' else []
    taiwan = taiwan_share(rows, *extra)
    fm = frontmatter(lang, kind, desc, rec, sources(lang, rec, kind, rows, extra), taiwan)
    parts = []
    for k, cols in lists:
        if k == 'furniture':
            parts += [(ln['groups'][g], k, cols, [r for r in rec[k] if r['group'] == g]) for g in FURNITURE]
        else:
            parts.append((ln['heads'][k].format(cafe=rec['cafe_name'][lang]), k, cols, rec[k]))
    out = []
    for title, k, cols, part in parts:
        if not part:
            continue
        # A column that is empty on every row of a section is left out (namecards name no source).
        cols = [c for c in cols if c == 'text' or any(cell_text(lang, c, r) for r in part)]
        head = [ln['row'][k]] + [{'obtain': ln['obtain'], 'sources': ln['buy'] if k == 'ingredients' else lab['source'],
                                  'use': lab['use'], 'text': L[lang]['desc']}[c] for c in cols]
        out += [('\n' if out else '') + '## ' + md_escape(title), '', '| ' + ' | '.join(head) + ' |', '|' + ' --- |' * len(head)]
        for r in part:
            out.append('| ' + ' | '.join([md_escape(r[lang]['name'])] + [cell(cell_text(lang, c, r)) for c in cols]) + ' |')
    return fm + '\n\n' + '\n'.join(out) + '\n'


def cell_text(lang, col, r):
    t = r[lang]
    if col == 'obtain':
        return L[lang]['sep'].join(obtain(lang, r))
    if col == 'sources':
        return L[lang]['sep'].join(t['sources'])
    return t[col]
