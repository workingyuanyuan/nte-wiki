# Traditional Chinese game text from the game's own Taiwan localisation, as the repository
# github.com/Waifus-Grace/NTE_Assets holds it (Localization/<lang>/game.json: {namespace: {key: text}},
# the same keys in every language), pinned to the commit whose message is the game data version the
# pages cite (1.5.4). Used for the zh-tw text that everness.info lacks (../SOURCES.md, Game text);
# only what neither source has is converted from the Simplified text (build_records.to_tw).
#
#   python3 pipeline/nte_assets.py     # fetch the files below into pipeline/cache/nte-assets/<commit>/
#
# Only these files are fetched, once: Localization/<lang>/game.json for zh-Hant and zh-Hans (game text)
# and for en, ja and ko (only the UI labels of the skill slots, `ui_labels`), at COMMIT. Nothing else of
# the repository is read.
#
# Mapping (every rule must hold, else the string is not taken from here):
#   - a key derived from the record's id first (ST_Achievement/<id>_Title, ST_Manual/ManualVision_<id>_des,
#     ST_MonsterManual/<id>_Found, <item id>_name ...); among several such keys, all must give one text;
#   - else the keys whose zh-Hans text equals the Simplified text, when every one of them has the same
#     zh-Hant text;
#   - the zh-Hans text under the chosen key equals the nanoka.cc Simplified text the page uses (line
#     endings normalised, stripped): a key whose text differs is another version's text;
#   - the zh-Hant text is not empty, not a placeholder (1, <!>, 暂无) and not still the Simplified text.
# NO_NTE=1 in the environment turns the lookup off (to count what the other sources give alone).

import json
import os
import re
import sys
import urllib.request

COMMIT = 'c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e'
VERSION = '1.5.4'  # the commit's message
REPO = 'https://github.com/Waifus-Grace/NTE_Assets'
SOURCE_URL = f'{REPO}/blob/{COMMIT}/Localization/zh-Hant/game.json'
RAW = 'https://raw.githubusercontent.com/Waifus-Grace/NTE_Assets/{commit}/Localization/{lang}/game.json'
DIR = os.path.join(os.path.dirname(__file__), 'cache', 'nte-assets', COMMIT)
LANGS = ('zh-Hans', 'zh-Hant')
UI_LANGS = ('en', 'ja', 'ko')
# The repository's file for each page language.
UI_FILE = {'en': 'en', 'zh-tw': 'zh-Hant', 'zh-cn': 'zh-Hans', 'ja': 'ja', 'ko': 'ko'}

# Source titles in each page language, for the pages whose Traditional Chinese text comes from here.
TITLE = {
    'en': 'NTE_Assets, game text in Traditional Chinese (Localization/zh-Hant, commit {c}, game version {v})',
    'zh-tw': 'NTE_Assets，遊戲文字（繁體中文，Localization/zh-Hant，commit {c}，遊戲版本 {v}）',
    'zh-cn': 'NTE_Assets，游戏文字（繁体中文，Localization/zh-Hant，commit {c}，游戏版本 {v}）',
    'ja': 'NTE_Assets、ゲームテキスト（繁体字中国語、Localization/zh-Hant、commit {c}、ゲームバージョン{v}）',
    'ko': 'NTE_Assets, 게임 텍스트(번체 중국어, Localization/zh-Hant, commit {c}, 게임 버전 {v})',
}


# Source titles of the UI text files (the slot labels), in each page language.
UI_TITLE = {
    'en': 'NTE_Assets, game UI text (Localization/{f}, commit {c}, game version {v})',
    'zh-tw': 'NTE_Assets，遊戲介面文字（Localization/{f}，commit {c}，遊戲版本 {v}）',
    'zh-cn': 'NTE_Assets，游戏界面文字（Localization/{f}，commit {c}，游戏版本 {v}）',
    'ja': 'NTE_Assets、ゲームUIテキスト（Localization/{f}、commit {c}、ゲームバージョン{v}）',
    'ko': 'NTE_Assets, 게임 UI 텍스트(Localization/{f}, commit {c}, 게임 버전 {v})',
}


def ui_sources(lang):
    # [(title, url)] of the five UI text files, in the page language; the zh-Hant file is SOURCE_URL.
    return [(UI_TITLE[lang].format(f=f, c=COMMIT[:7], v=VERSION), ui_url(k)) for k, f in UI_FILE.items()]


def source_title(lang):
    return TITLE[lang].format(c=COMMIT[:7], v=VERSION)


def path(lang):
    return os.path.join(DIR, lang, 'game.json')


def fetch():
    for lang in LANGS + UI_LANGS:
        dst = path(lang)
        if os.path.exists(dst):
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        url = RAW.format(commit=COMMIT, lang=lang)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        json.loads(data)  # a whole JSON file, not an error page
        open(dst + '.part', 'wb').write(data)
        os.replace(dst + '.part', dst)
        print('fetched', url)


def ui_url(lang):
    # The file the UI labels of one page language come from, at the pinned commit.
    return f'{REPO}/blob/{COMMIT}/Localization/{UI_FILE[lang]}/game.json'


def ui_labels(keys):
    # {key: {page language: text}} from the namespace ST_Ui; stops on a missing, empty or placeholder label.
    files = {lang: json.load(open(path(f), encoding='utf-8'))['ST_Ui'] for lang, f in UI_FILE.items()}
    out = {}
    for k in keys:
        out[k] = {}
        for lang, ui in files.items():
            t = norm(ui.get(k))
            if PLACEHOLDER.search(t):
                sys.exit(f'NTE_Assets {UI_FILE[lang]} ST_Ui/{k}: no label ({t!r})')
            out[k][lang] = t
    return out


def norm(s):
    return (s or '').replace('\r\n', '\n').replace('\r', '\n').strip()


PLACEHOLDER = re.compile(r'^(?:\d|暂无|暫無)?$|<!>')


def simplified_only(hans, hant):
    # Characters that only Simplified Chinese writes: OpenCC's Simplified-to-Traditional table does not
    # keep them (双 -> 雙; 了 -> 了 or 瞭 keeps it), and where a zh-Hant text differs from its zh-Hans text
    # the localisation keeps fewer than half of their uses. That lets through the characters the Taiwan
    # localisation writes although OpenCC's standard form differs (秘, 雇, 床, 群).
    import opencc
    from collections import Counter
    table = os.path.join(os.path.dirname(opencc.__file__), 'dictionary', 'STCharacters.txt')
    rows = [line.rstrip('\n').split('\t') for line in open(table, encoding='utf-8')]
    cand = {c for c, alts in rows if c not in alts.split()}
    kept, had = Counter(), Counter()
    for k, t in hant.items():
        if t != hans[k]:
            kept.update(c for c in t if c in cand)
            had.update(c for c in hans[k] if c in cand)
    return {c for c in cand if not (kept[c] and kept[c] >= had[c] / 2)}


class Hant:
    """Lookup of the zh-Hant text for a nanoka.cc Simplified string; records what it took and refused."""

    def __init__(self):
        self.off = os.environ.get('NO_NTE') == '1'
        self.refused = []  # (kind, reason, Simplified text, keys)
        if self.off:
            return
        for lang in LANGS:
            if not os.path.exists(path(lang)):
                sys.exit(f'{path(lang)} missing: run python3 pipeline/nte_assets.py')
        hans, hant = (json.load(open(path(lang), encoding='utf-8')) for lang in LANGS)
        self.hans, self.hant, self.by_text, self.by_key = {}, {}, {}, {}
        for ns, d in hans.items():
            for k, v in d.items():
                key = f'{ns}/{k}'
                self.hans[key] = norm(v)
                self.hant[key] = norm(hant.get(ns, {}).get(k))
                self.by_text.setdefault(self.hans[key], []).append(key)
                self.by_key.setdefault(k.lower(), []).append(key)
                self.by_key.setdefault(key.lower(), []).append(key)
        self.simplified = simplified_only(self.hans, self.hant)

    def usable(self, hant, hans):
        # Not empty, not a placeholder, not the Simplified text left untranslated (a Simplified-only character).
        if PLACEHOLDER.search(hant):
            return 'placeholder'
        if any(c in self.simplified for c in hant):
            return 'still Simplified'
        return None

    def derived(self, ids, patterns):
        # Keys named by the patterns ('ST_Achievement/{id}_Title', '{id}_name': any namespace), case ignored.
        out = []
        for i in ids:
            for p in patterns:
                out += self.by_key.get(p.format(id=i).lower(), [])
        return list(dict.fromkeys(out))

    def get(self, simplified, kind, ids=(), patterns=()):
        """(zh-Hant text, {'key', 'by'}) or (None, None)."""
        s = norm(simplified)
        if self.off or not s:
            return None, None
        keys = [k for k in self.derived(ids, patterns) if self.hans[k] == s]
        by = 'id'
        if not keys:
            keys, by = self.by_text.get(s, []), 'text'
        if not keys:
            # A key derived from the id whose Simplified text differs is another version's text.
            self.refused.append((kind, 'id key, other Simplified text' if self.derived(ids, patterns) else 'not in NTE_Assets', s, self.derived(ids, patterns)[:3]))
            return None, None
        texts = {self.hant[k] for k in keys}
        if len(texts) != 1:
            self.refused.append((kind, f'{len(texts)} zh-Hant texts under the keys ({by})', s, keys[:3]))
            return None, None
        (t,) = texts
        why = self.usable(t, s)
        if why:
            self.refused.append((kind, why, s, keys[:3]))
            return None, None
        return t, {'key': keys[0], 'by': by}

    def summary(self):
        # One line for the pipeline's output: strings refused, by kind and reason.
        if self.off:
            return 'NTE_Assets: not used (NO_NTE=1)'
        from collections import Counter
        c = Counter((k, r) for k, r, _, _ in self.refused)
        return 'NTE_Assets, refused: ' + (', '.join(f'{k} {r} {n}' for (k, r), n in sorted(c.items())) or 'none')


if __name__ == '__main__':
    fetch()
