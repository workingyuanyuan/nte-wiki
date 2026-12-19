# Writes systems/life-skills.md in every language: the Life Skills (都市特技, abilities of type `city` in
# the nanoka.cc character files) of the released characters, one table row per level: character
# (linked), skill, level and the level's text as the game writes it (markup rules of skill_text.py).
# A row per level, not a row per skill, so that a level's effect is read off one row without
# splitting a cell. The record is `skills.city` of records/characters/<slug>.json (build_records.py
# --skills), which leaves out levels whose text is empty or a placeholder and so every character whose
# game data is a placeholder (Exe in 1.5.4). Traditional Chinese: everness.info's 都市特技 cards, else
# NTE_Assets zh-Hant; the record's `tw_from` says which. The title is the game's UI label
# (NTE_Assets ST_Ui, WB_CharacterAbility_CityAbility).
#
#   python3 pipeline/build_pages.py    # calls build_life_skills()

import glob
import json
import os

from build_pages import DOCS, LANGS, PREFIX, SK, TODAY, L, characters, md_escape, nte_source, ui_label, write_archive, yaml_str

PAGE = 'systems/life-skills.md'
DATA = 'https://static.nanoka.cc/nte/{v}/{l}/character/{cid}.json'
SRC = {'en': 'en', 'zh-cn': 'zh', 'ja': 'ja', 'ko': 'ko'}
# Other names people search the page by, the same set in every language (with the titles).
ALIASES = ['City Skills']

LL = {
    'en': dict(desc="Life Skills are NTE characters' non-combat skills; the {c} released characters have {n}, each with 1–5 levels.",
               char='Character', lv='Lv.', effect='Effect',
               src='nanoka.cc game data {v}, character files in {lang} (example: {name})',
               ev='Everness, character pages in Traditional Chinese (example: {name}, read {read})'),
    'zh-tw': dict(desc='都市特技是《異環》角色的非戰鬥技能；{c} 名已推出的角色共有 {n} 個，各有 1 至 5 級。',
                  char='角色', lv='Lv.', effect='效果',
                  src='nanoka.cc 遊戲資料 {v}，角色檔案（{lang}，例：{name}）',
                  ev='Everness，角色頁面（繁體中文，例：{name}，{read} 讀取）'),
    'zh-cn': dict(desc='都市特技是《异环》角色的非战斗技能；{c} 名已推出的角色共有 {n} 个，各有 1 至 5 级。',
                  char='角色', lv='Lv.', effect='效果',
                  src='nanoka.cc 游戏数据 {v}，角色档案（{lang}，例：{name}）',
                  ev='Everness，角色页面（繁体中文，例：{name}，{read} 读取）'),
    'ja': dict(desc='シティスキルはNTE（異環）のキャラクターの非戦闘スキルで、実装済みの{c}人が計{n}個を持ち、各1～5レベルある。',
               char='キャラクター', lv='Lv.', effect='効果',
               src='nanoka.cc ゲームデータ{v}、キャラクターファイル（{lang}、例：{name}）',
               ev='Everness、キャラクターのページ（繁体字中国語、例：{name}、{read}取得）'),
    'ko': dict(desc='도시 스킬은 이환(NTE) 캐릭터의 비전투 스킬로, 출시된 캐릭터 {c}명이 모두 {n}개를 가지며 각각 1~5레벨이다.',
               char='캐릭터', lv='Lv.', effect='효과',
               src='nanoka.cc 게임 데이터 {v}, {lang} 캐릭터 파일 (예: {name})',
               ev='Everness, 캐릭터 페이지(번체 중국어, 예: {name}, {read} 확인)'),
}


def records():
    # [(slug, character id, record)] of the characters with Life Skills, in slug order.
    out = []
    for f in sorted(glob.glob('records/characters/*.json')):
        slug = os.path.basename(f)[:-5]
        with open(f, encoding='utf-8') as source:
            rec = json.load(source)
        if (rec.get('skills') or {}).get('city'):
            out.append((slug, rec['id'], rec))
    return out


def page(lang, recs, chars):
    from nte_assets import ui_sources
    from skill_text import CITY_KEY, md_cell
    versions = {rec['version'] for _, _, rec in recs}
    if len(versions) != 1:
        raise ValueError(f'Life Skills require records from one game data version, found {sorted(versions)}')
    version, = versions
    lab, ll = L[lang], LL[lang]
    n = sum(len(r['skills']['city']) for _, _, r in recs)
    title = ui_label(CITY_KEY, lang)
    names = [ui_label(CITY_KEY, k) for k in LANGS] + ALIASES
    slug0, cid0, _ = recs[0]
    src = [(ll['src'].format(v=version, lang=lab['langs'][k], name=chars[slug0][lang]),
            DATA.format(v=version, l=SRC[k], cid=cid0)) for k in SRC]
    for slug, _, rec in recs:
        url = rec['skills']['sources'].get('zh-tw')
        read = rec['skills']['reads'].get('zh-tw')
        if url and read:
            src.append((ll['ev'].format(name=chars[slug][lang], read=read), url))
            break
    if any(not o.startswith('everness') for _, _, r in recs for c in r['skills']['city'] for o in [c['tw_from']['name']] + [x['tw_from'] for x in c['levels']]):
        src.append(nte_source(lang))
    have = {u for _, u in src}
    src += [s for s in ui_sources(lang) if s[1] not in have]
    fm = ['---', 'title: ' + yaml_str(title), 'description: ' + yaml_str(ll['desc'].format(c=len(recs), n=n)), 'aliases:']
    fm += ['  - ' + yaml_str(a) for a in dict.fromkeys(names) if a != title]
    fm += ['appliesTo: ' + yaml_str(lab['applies'].format(v=version)), 'caveat: ' + yaml_str(lab['caveat']),
           f'lastVerified: {TODAY}', 'sources:']
    for t, u in src:
        fm += ['  - title: ' + yaml_str(t), '    url: ' + u]
    fm.append('---')
    rows = [f"| {ll['char']} | {SK[lang]['skill']} | {ll['lv']} | {ll['effect']} |", '| --- | --- | --- | --- |']
    for slug, _, rec in recs:
        link = f"[{md_escape(chars[slug][lang])}](/{PREFIX[lang]}characters/{slug}/)"
        for c in rec['skills']['city']:
            for x in c['levels']:
                rows.append(f"| {link} | {md_escape(c['name'][lang])} | {x['lv']} | {md_cell(x['text'][lang], md_escape)} |")
    return '\n'.join(fm) + '\n\n' + '\n'.join(rows) + '\n'


def build_life_skills():
    recs = records()
    chars = characters()
    for lang in LANGS:
        dst = f'{DOCS}/{PREFIX[lang]}{PAGE}'
        write_archive(dst, page(lang, recs, chars))
    print('Life Skills:', sum(len(r['skills']['city']) for _, _, r in recs), 'skills of', len(recs), 'characters written')
