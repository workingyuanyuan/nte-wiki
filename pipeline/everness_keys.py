# Prints the arguments for pipeline/fetch_everness.mjs: the character ids (archive, then voice lines), then the keys of
# the outfits, Arcs and items whose descriptions the pages show (the progression page, the item
# lists, system pages, endgame and mini-game items), the achievements page, then the English or Japanese
# pages for text that the nanoka.cc files leave untranslated. The keys come from the
# English rows of the pages and the cached nanoka.cc files, so run pipeline/fetch_nanoka.py first.
#
#   CHROMIUM=... node pipeline/fetch_everness.mjs $(python3 pipeline/everness_keys.py)

import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_records import EDITION, arc_keys, character_ids, item_keys, list_keys, outfit_keys, untranslated_parts  # noqa: E402
from minigame_pages import keys as minigame_keys  # noqa: E402
from endgame_pages import ITEMS as ENDGAME  # noqa: E402
from system_pages import BATTLE, COLLECT, NO_EVERNESS, PORTABLE, STAGES, items  # noqa: E402


def system_keys():
    # Use the new build's item ids. The exploration page shows only the first
    # locker key's description, and the others as codes.
    en = items()['en']
    yield from PORTABLE
    yield from BATTLE
    yield from (k for k in COLLECT if k not in NO_EVERNESS)
    yield min((k for k in en if k.startswith('CabinetKey_')), key=lambda k: int(k.split('_')[1]))
    for key in en:
        stage = re.fullmatch(r'Friendship_(\w+?)_(\w+)', key)
        if (stage and stage[1] in STAGES) or re.fullmatch(r'weeklycloneboss_a\d+_\d+|Worldboss_material_0\d+', key):
            yield key


def item_pages():
    keys = [*item_keys().values(), *ENDGAME, *system_keys()]
    for group in (list_keys(), minigame_keys()):
        for ids in group.values():
            keys.extend(ids)
    return list(dict.fromkeys(keys))


if __name__ == '__main__':
    ids = character_ids()
    print(' '.join(ids.values()),
          '--voices', ','.join(ids.values()),
          '--outfits', ','.join(k for slug in ids for k in outfit_keys(slug, ids[slug])),
          '--arcs', ','.join(arc_keys().values()),
          '--items', ','.join(item_pages()),
          '--achievements', end='')
    # English or Japanese text that the nanoka.cc files leave untranslated.
    fixes = [f for cid in ids.values() for f in untranslated_parts(cid)]
    for ed in sorted({EDITION[lang] for lang, _, _ in fixes}):
        esp = [k for lang, p, k in fixes if EDITION[lang] == ed and p == 'espers']
        cos = [k for lang, p, k in fixes if EDITION[lang] == ed and p == 'cosmetics']
        print('', '--edition', ed, *esp, *(['--outfits', ','.join(cos)] if cos else []), end='')
    print()
