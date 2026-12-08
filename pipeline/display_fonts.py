"""Make the Han display fonts in assets/fonts/ from Noto Sans TC, SC, JP and KR.

Each variable font from google/fonts (pinned below) is fixed at weight 900 (Black) and cut
to the common characters of its script (Big5 for TC, GB2312 for SC, JIS X 0208 for JP, the
Hangul of KS X 1001 for KR) plus every character the site's sources hold now.
scripts/subset-font.mjs cuts these again, before every build, to the characters of titles
and headings.

Run again when the subsetter warns that a heading uses a character a source lacks:
    uv run --with fonttools --with brotli python pipeline/display_fonts.py
"""

import os
import tempfile
import urllib.request

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# google/fonts revision of each file, read 2026-12-08.
SOURCES = {
    'tc': '3be1884c48c3e45b52ecc725676a08f87776373e',
    'sc': 'a85815a42757630ce188fdad368c2dfc444d4773',
    'jp': '66a36c8c94b1a5d992ee4e7f392fccfe4945767c',
    'kr': 'b38c5c93af322c45f633e17ac440ec1e6c94d489',
}


def codepage(codec, leads, trails):
    out = set()
    for a in leads:
        for b in trails:
            try:
                out.add(bytes([a, b]).decode(codec))
            except UnicodeDecodeError:
                pass
    return out


COMMON = {
    'tc': codepage('big5', range(0xA1, 0xFA), [*range(0x40, 0x7F), *range(0xA1, 0xFF)]),
    'sc': codepage('gb2312', range(0xA1, 0xF8), range(0xA1, 0xFF)),
    'jp': codepage('euc_jp', range(0xA1, 0xF5), range(0xA1, 0xFF)),
    'kr': codepage('euc_kr', range(0xA1, 0xC9), range(0xA1, 0xFF)),  # symbols and Hangul, no hanja
}
BASE = {chr(c) for c in [*range(0x20, 0x7F), *range(0x3000, 0x3040), *range(0xFF01, 0xFF5F)]} | set('—–…‘’“”・·')


def site_chars():
    chars = set()
    paths = [os.path.join(ROOT, 'astro.config.mjs')]
    for top, _, files in os.walk(os.path.join(ROOT, 'src')):
        paths += [os.path.join(top, f) for f in files if f.endswith(('.md', '.mjs', '.ts', '.astro', '.css'))]
    for path in paths:
        with open(path, encoding='utf-8') as f:
            chars |= {c for c in f.read() if ord(c) > 0x2E80}
    return chars


def main():
    site = site_chars()
    with tempfile.TemporaryDirectory() as tmp:
        for lang, rev in SOURCES.items():
            name = f'NotoSans{lang.upper()}[wght].ttf'
            url = f'https://github.com/google/fonts/raw/{rev}/ofl/notosans{lang}/{name.replace("[", "%5B").replace("]", "%5D")}'
            path = os.path.join(tmp, name)
            urllib.request.urlretrieve(url, path)
            font = instantiateVariableFont(TTFont(path), {'wght': 900})
            options = subset.Options()
            options.layout_features = ['*']
            options.name_IDs = ['*']
            options.notdef_outline = True
            options.ignore_missing_unicodes = True
            subsetter = subset.Subsetter(options)
            subsetter.populate(unicodes=[ord(c) for c in COMMON[lang] | BASE | site])
            subsetter.subset(font)
            font.flavor = 'woff2'
            out = os.path.join(ROOT, 'assets/fonts', f'noto-sans-{lang}-black.woff2')
            font.save(out)
            print(f'{out}: {len(font.getBestCmap())} characters, {os.path.getsize(out) // 1024} KB')


if __name__ == '__main__':
    main()
