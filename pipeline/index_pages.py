# Writes the two section index pages that the home page links instead of every page in them
# (the home page's first 5,000 extracted characters cannot hold them all), called by build_pages.py:
#   - systems/index.md   the system pages, in the sidebar's order (SYSTEMS)
#   - items/index.md     the item and achievement lists, in their sidebar order
# Each row is a page's title linked, taken from that page in the same language, so the index
# never names a page differently from the page itself. Every language, zh-cn included, is written
# here from its own pages.

import json
import os
import re
from pathlib import Path

from build_pages import DOCS, LANGS, PREFIX, TODAY, write_archive, yaml_str

# The system pages in the order of the sidebar group "Systems and names" (astro.config.mjs).
SYSTEMS = ['controls', 'boards', 'esper-cycles', 'combat', 'arcs', 'consoles', 'progression', 'affection', 'exploration',
           'bosses', 'endgame', 'minigames', 'life-skills', 'vehicles', 'sea-angler-bagel', 'properties', 'platforms']

BASE = 'https://nte.perfectworld.com'
NOTE_LOCALES = ('en', 'jp', 'kr')
DATA = 'https://static.nanoka.cc/nte'

LL = {
    'en': dict(
        title={'systems': 'Systems', 'items': 'Items and achievements'},
        desc={'systems': "NTE's game systems in Version {v}, from Boards and combat to Bond, bosses, endgame modes and mini-games.",
              'items': "NTE's items by kind, from {g} glider skins to {f} pieces of furniture, and its {a} achievements."},
        applies={'systems': 'Version {v}', 'items': 'Game data {v}'},
        caveat={'systems': 'Dates and times follow the global official site in UTC+8; mainland China has its own schedule.',
                'items': "The game's language editions can differ in wording and detail."},
        site='NTE official site (global)', notes='Version {v} patch notes, {date}', lang={'en': '', 'jp': ' (Japanese)', 'kr': ' (Korean)'},
        data='nanoka.cc game data {v}, {f} in {l}', files={'item.json': 'item list', 'achievement.json': 'achievement list'},
        langs={'en': 'English', 'zh': 'Chinese', 'ja': 'Japanese', 'ko': 'Korean'}),
    'zh-tw': dict(
        title={'systems': '系統', 'items': '道具與成就'},
        desc={'systems': '《異環》{v} 版的遊戲系統，從棋盤、戰鬥數值到羈遇、首領、終局玩法與小遊戲。',
              'items': '《異環》依種類分的道具，從 {g} 款滑翔翼造型到 {f} 件家具，以及 {a} 項成就。'},
        applies={'systems': '{v} 版', 'items': '遊戲資料 {v}'},
        caveat={'systems': '日期與時間皆依國際版官網的 UTC+8 為準；中國大陸伺服器另有排程。',
                'items': '遊戲各語言版本的用字與細節可能不同。'},
        site='《異環》官方網站（國際版）', notes='{v} 版更新公告，{date}', lang={'en': '', 'jp': '（日文）', 'kr': '（韓文）'},
        data='nanoka.cc 遊戲資料 {v}，{f}（{l}）', files={'item.json': '道具列表', 'achievement.json': '成就列表'},
        langs={'en': '英文', 'zh': '中文', 'ja': '日文', 'ko': '韓文'}),
    'zh-cn': dict(
        title={'systems': '系统', 'items': '道具与成就'},
        desc={'systems': '《异环》{v} 版的游戏系统，从棋盘、战斗数值到羁遇、首领、终局玩法与小游戏。',
              'items': '《异环》按种类分的道具，从 {g} 款滑翔翼皮肤到 {f} 件家具，以及 {a} 项成就。'},
        applies={'systems': '{v} 版', 'items': '游戏数据 {v}'},
        caveat={'systems': '日期与时间均以国际版官网的 UTC+8 为准；中国大陆服务器另有排期。',
                'items': '游戏各语言版本的用字与细节可能不同。'},
        site='《异环》官方网站（国际版）', notes='{v} 版更新公告，{date}', lang={'en': '', 'jp': '（日文）', 'kr': '（韩文）'},
        data='nanoka.cc 游戏数据 {v}，{f}（{l}）', files={'item.json': '道具列表', 'achievement.json': '成就列表'},
        langs={'en': '英文', 'zh': '中文', 'ja': '日文', 'ko': '韩文'}),
    'ja': dict(
        title={'systems': 'システム', 'items': 'アイテムと実績'},
        desc={'systems': 'NTE（異環）のバージョン{v}のゲームシステム。ボードや戦闘の計算式から、絆、ボス、エンドコンテンツ、ミニゲームまで。',
              'items': 'NTE（異環）の種類別のアイテム（グライダースキン{g}種から家具{f}点まで）と実績{a}件。'},
        applies={'systems': 'バージョン{v}', 'items': 'ゲームデータ{v}'},
        caveat={'systems': '日時はグローバル版公式サイトのUTC+8に従う。中国本土のサーバーは別のスケジュールである。',
                'items': 'ゲームの言語版によって、用語や細部が異なることがある。'},
        site='NTE公式サイト（グローバル版）', notes='バージョン{v}アップデート情報、{date}', lang={'en': '（英語）', 'jp': '', 'kr': '（韓国語）'},
        data='nanoka.cc ゲームデータ{v}、{f}（{l}）', files={'item.json': 'アイテム一覧', 'achievement.json': '実績一覧'},
        langs={'en': '英語', 'zh': '中国語', 'ja': '日本語', 'ko': '韓国語'}),
    'ko': dict(
        title={'systems': '시스템', 'items': '아이템과 업적'},
        desc={'systems': '이환(NTE) {v} 버전의 게임 시스템으로, 보드와 전투 공식부터 인연, 보스, 엔드 콘텐츠, 미니게임까지.',
              'items': '이환(NTE)의 종류별 아이템(글라이더 스킨 {g}종부터 가구 {f}점까지)과 업적 {a}개.'},
        applies={'systems': '버전 {v}', 'items': '게임 데이터 {v}'},
        caveat={'systems': '날짜와 시간은 글로벌 공식 사이트의 UTC+8을 따른다. 중국 본토 서버는 일정이 따로 있다.',
                'items': '게임의 언어판마다 용어와 세부 내용이 다를 수 있다.'},
        site='NTE 공식 사이트(글로벌)', notes='버전 {v} 업데이트 안내, {date}', lang={'en': '(영어)', 'jp': '(일본어)', 'kr': ''},
        data='nanoka.cc 게임 데이터 {v}, {l} {f}', files={'item.json': '아이템 목록', 'achievement.json': '업적 목록'},
        langs={'en': '영어', 'zh': '중국어', 'ja': '일본어', 'ko': '한국어'}),
}


def front(path):
    text = Path(path).read_text(encoding='utf-8')
    fm = text.split('---', 2)[1]
    title = re.search(r'^title: (.+)$', fm, re.M).group(1).strip()
    if title[:1] in '\'"':
        title = title[1:-1].replace("''", "'")
    order = re.search(r'^  order: (\d+)$', fm, re.M)
    return title, int(order.group(1)) if order else 0


def pages(section, lang):
    d = f'{DOCS}/{PREFIX[lang]}{section}'
    if section == 'systems':
        slugs = SYSTEMS
    else:
        slugs = sorted((f[:-3] for f in os.listdir(d) if f.endswith('.md') and f != 'index.md'), key=lambda s: front(f'{d}/{s}.md')[1])
    return [(s, front(f'{d}/{s}.md')[0]) for s in slugs]


def version_notes():
    # Numbered English pages carry the patch notices and later maintenance notices.
    paths = [p for p in (Path(DOCS) / 'versions').glob('*.md') if re.fullmatch(r'[0-9]+-[0-9]+', p.stem)]
    path = max(paths, key=lambda p: tuple(map(int, p.stem.split('-'))))
    version = path.stem.replace('-', '.')
    fm = path.read_text(encoding='utf-8').split('---', 2)[1]
    patch_title = re.compile(
        rf'Version {re.escape(version)} (?:patch|update) notes, '
        r'(\d{4}-\d{2}-\d{2})(?: \((?:Japanese|Korean)\))?'
    )
    notes = {}
    for title, url in re.findall(r'^  - title: (.+)\n    url: (\S+)$', fm, re.M):
        date = patch_title.fullmatch(title.strip("'\""))
        source = re.fullmatch(rf'{re.escape(BASE)}/(en|jp|kr)/\S+', url)
        if date and source:
            locale = source.group(1)
            if locale in notes:
                raise ValueError(f'{path}: multiple {locale} patch-note citations for Version {version}')
            notes[locale] = (date.group(1), url)
    missing = [locale for locale in NOTE_LOCALES if locale not in notes]
    if missing:
        raise ValueError(f'{path}: missing patch-note citations for Version {version} ({", ".join(missing)})')
    return version, notes


def sources(section, lang, version, notes):
    lab = LL[lang]
    if section == 'systems':
        out = [(lab['site'], BASE + '/en/')]
        for locale in NOTE_LOCALES:
            date, url = notes[locale]
            out.append((lab['notes'].format(v=version, date=date) + lab['lang'][locale], url))
        return out
    return [(lab['data'].format(v=version, f=lab['files'][f], l=lab['langs'][k]), f'{DATA}/{version}/{k}/{f}')
            for f in ('item.json', 'achievement.json') for k in ('en', 'zh', 'ja', 'ko')]


def counts(lang):
    # The first number in the description of the glider, furniture and achievement lists.
    d = f'{DOCS}/{PREFIX[lang]}items'
    n = lambda s: re.search(r'^description: \D*?([\d,]+)', Path(d, f'{s}.md').read_text(encoding='utf-8'), re.M).group(1)
    return {'g': n('gliders'), 'f': n('furniture'), 'a': n('achievements')}


def page(section, lang, version, notes=None):
    lab = LL[lang]
    fields = counts(lang) if section == 'items' else {'v': version}
    desc = lab['desc'][section].format(**fields)
    fm = ['---', 'title: ' + yaml_str(lab['title'][section]), 'description: ' + yaml_str(desc), 'aliases:']
    seen = {lab['title'][section]}
    for k in LANGS:
        t = LL[k]['title'][section]
        if t not in seen:
            fm.append('  - ' + yaml_str(t))
            seen.add(t)
    fm += ['appliesTo: ' + yaml_str(lab['applies'][section].format(v=version)), 'caveat: ' + yaml_str(lab['caveat'][section]),
           f'lastVerified: {TODAY}', 'sidebar:', '  order: -1', 'sources:']
    for t, u in sources(section, lang, version, notes):
        fm += ['  - title: ' + yaml_str(t), '    url: ' + u]
    body = [f'- [{t}](/{PREFIX[lang]}{section}/{s}/)' for s, t in pages(section, lang)]
    return '\n'.join(fm + ['---', '']) + '\n' + '\n'.join(body) + '\n'


def build_indexes():
    system_version, notes = version_notes()
    with open('records/lists.json', encoding='utf-8') as f:
        item_version = json.load(f)['version']
    for lang in LANGS:
        d = f'{DOCS}/{PREFIX[lang]}'
        write_archive(f'{d}systems/index.md', page('systems', lang, system_version, notes))
        write_archive(f'{d}items/index.md', page('items', lang, item_version))
    print('section index pages written: systems, items')
