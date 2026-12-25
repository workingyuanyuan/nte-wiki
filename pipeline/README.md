# The pipeline: game text from records, and writers' references

Read this before running a script in this folder, translating a page into Japanese or Korean, adding a portrait, or changing the skin. `../AGENTS.md` holds the rules and the commands every change needs; `../SOURCES.md` the sources; each script's header says what it reads and writes.

## Commands

```
# community section (../COMMUNITY.md): find and read guides; nothing they fetch is committed
pnpm scout watch   # new guides in the places of records/community/watch.json, not yet a source or declined (../COMMUNITY.md, Unattended runs)
pnpm scout seen <id> --published <date> --reason "<why>"   # record a declined candidate in records/community/seen.json
pnpm scout hold <id> --published <date> --reason "<what it waits on>"   # one waiting on a decision or a script change; `release <id>` lists it again
pnpm scout search 异环 强度榜 --since 2026-11-25   # newest guide videos on Bilibili; * = already a source
pnpm scout read <BV id>   # a guide's description, tags, pinned comment with its pictures, the creator's replies (BILIBILI_COOKIES = cookie file)

# game text from records (after any zh-tw change, in this order; no slug = everything)
python3 pipeline/fetch_nanoka.py                                              # nanoka.cc files to pipeline/cache/
CHROMIUM=<chrome-headless-shell> node pipeline/fetch_everness.mjs $(python3 pipeline/everness_keys.py)   # Traditional Chinese
CHROMIUM=<chrome-headless-shell> node pipeline/fetch_everness.mjs --skills <id ...>   # the skill tab of released characters' pages, one at a time
python3 pipeline/nte_assets.py                                                # NTE_Assets game.json (zh-Hant, zh-Hans; en, ja, ko for UI labels) at the pinned commit, once
uv run --with opencc-python-reimplemented pipeline/build_records.py [slug ...]   # records/ (skill text needs NTE_Assets, hence OpenCC)
uv run --with opencc-python-reimplemented pipeline/build_records.py --skills [slug ...]   # only the `skills` of existing character records at the same version
python3 pipeline/build_records.py --voices [slug ...]                         # records/voices/
uv run --with opencc-python-reimplemented pipeline/build_records.py --monsters   # records/anomalies.json (after fetch_nanoka.py --monsters)
uv run --with opencc-python-reimplemented pipeline/build_records.py --lists      # records/lists.json (after fetch_nanoka.py --lists and fetch_everness.mjs)
uv run --with opencc-python-reimplemented scripts/to-zh-cn.py
python3 pipeline/system_pages.py --fetch                                       # DT_AdvVision files for High-Risk Commissions
uv run --with opencc-python-reimplemented pipeline/build_records.py --systems    # records/systems.json
uv run --with opencc-python-reimplemented pipeline/minigame_pages.py --record   # records/minigames.json (--keys: its item keys, already in everness_keys.py)
python3 pipeline/endgame_pages.py --records                                    # records/endgame.json
python3 pipeline/build_pages.py [slug ...]
uv run --with opencc-python-reimplemented pipeline/build_community.py         # records/community/ -> community/ in every language (after to-zh-cn.py)
uv run --with opencc-python-reimplemented pipeline/check_nte_hant.py          # every zh-tw string from NTE_Assets against the mapping rule; counts per kind
uv run --with opencc-python-reimplemented pipeline/check_skill_text.py        # skill text of the character pages and systems/life-skills against the source files; PASS or each mismatch
```

## Traditional Chinese game text

- Each string comes from the first of: everness.info's page (`fetch_everness.mjs`), the `zh-Hant` text of NTE_Assets at the commit in `nte_assets.py` (`COMMIT`, whose message is the game data version), the Simplified text converted with OpenCC `s2twp` and the Taiwan names of the pages (`build_records.to_tw`). `build_records.tw_text` picks it and writes where from in the record's `tw_from` (`everness`, `nte:<id|text>:<key>`, `page`, `opencc`); each run prints the strings NTE_Assets refused and why. A page that shows NTE_Assets text cites the file in every language, and the zh-tw caveat names converted text only where some is.
- Arc and material names on the hand-written pages are the game's own in each language, in `zh-tw` the Taiwan text (agent, 2026-12-12): `build_pages.py` stops when a name in the Arcs or progression tables differs from the record's, and each Taiwan name that differs in wording from the Simplified game name has a pair in `VOC` of `scripts/to-zh-cn.py`, so that `zh-cn` keeps the Simplified game name. Change the name on every page that uses it (character Growth rows, the Arc series table).
- A new game data version: move `COMMIT` and `VERSION` in `nte_assets.py` to the NTE_Assets commit whose message is that version, if there is one; otherwise strings whose Simplified text changed fall back to conversion.

## Hand-written sections inside script pages

- `systems/exploration`: `system_pages.py` writes the commissions by district (from `achievement.json`; `DISTRICT_OF` gives each one's district and an assertion fails for a commission without one), the collectibles (`COLLECT`) and the collectible achievements (`COLLECT_ACH`). The hand-written section on finding and completing commissions sits between the district table and the collectibles and defines the notes the table cites (`NTS_NOTE`), so those notes stay defined. `Lost_wallet` is in `NO_EVERNESS`: everness.info's page under that key holds a later item, so its Traditional Chinese is taken as for an item without an everness.info page.
- `systems/progression`: the Hunter Level section (label `hunter_h`) is hand-written; `set_desc_section` keeps it after the item-description table and `item_names` skips it.
- `everness_keys.py` needs `pipeline/cache/<version>/weapon.json`. Run `fetch_nanoka.py` without slug arguments to fetch it.

- `community/<character>`: a rotation claim is written as a table, a row per step: whom to switch to, the default PC keys (`press`), and when (the step's note). All teams of the page stand in one section right after the keys, those with a key order first; an order the guide calls advanced (swap combos) comes after the plain ones.
- `community/<character>`: every guide page opens with the default keys (`KEYS`, `key_section` in `build_community.py`), so that one page is enough to go from a rotation to the keys; they repeat `systems/controls`, which holds the sources. Change both together. `checkCommunity` takes that section as game facts because it links the controls page.

## Fixed renderings

- Attributes in Chinese: 光 Cosmos, 靈 Anima, 咒 Incantation, 魂 Psyche, 暗 Chaos, 相 Lakshana. Arc types in Chinese are followed by the English in parentheses, 固態 (Solid); 聚合 (Condensate) replaced the earlier 凝聚態.
- Core terms: Arc 弧盤 / 아크, Board ボード / 보드, Esper Cycle 異能連環 / 에스퍼 사이클, Console ギア / 콘솔, Cartridge 駆動コア / 카트리지, Awakening 覚醒 / 각성; skill slots 通常攻撃, バイレールスキル, EXレール終結, サポートスキル / 일반 공격, 바이레일 스킬, 울티메이트, 서포트 스킬.

## Portraits

- Portraits go in `public/art/characters/<slug>.webp`, cropped from the official site's mobile poster (left 95, top 150, width 560, height 686 of the 750×836 image). Characters without a profile on the official site have no portrait.

## Folders

| Path | Role |
| --- | --- |
| `pipeline/`, `records/` | Game text: fetch (`pipeline/cache/`, not committed), records, and the scripts that write it into the pages |
| `assets/fonts/`, `scripts/subset-font.mjs`, `pipeline/display_fonts.py` | Display font sources with their licences, the subsetter, and the script that makes the Han sources |

## The skin

- The skin is `src/styles/nte.css`. Text drawn with CSS `content` (section names, counters, footnote marks) needs a pattern in `DECORATION` in `scripts/check-page.mjs`.
- Display type is Barlow Condensed and Noto Sans Black, cut before every build by `scripts/subset-font.mjs`, which names any heading character the sources lack; `pipeline/display_fonts.py` makes the sources. Body font stacks per script: Fonts, below.
- Images sit on a rounded card. Screenshots need a wait of about half a second for the entrances, or reduced motion.
- Overrides: `SiteTitle`, `MarkdownContent`, `ThemeSelect`. The header links the six sections in the sidebar's order, community guides last.

## Fonts

- Display type (titles, headings, the header) is Barlow Condensed ExtraBold Italic for Latin and numerals and Noto Sans Black for Han, kana and Hangul: TC for English and Traditional Chinese pages, SC, JP and KR for the others (SIL OFL, licences in `assets/fonts/`). `pipeline/display_fonts.py` makes the Noto sources from google/fonts at a pinned revision; `scripts/subset-font.mjs` cuts every source to the characters of titles and headings before every build and writes `public/fonts/display-*.woff2`, which are not committed.
- `:root[lang]` swaps in the body fonts of each script, so punctuation and kana sit right; every stack also names fonts of the other scripts, because the names page mixes all five in one table.

## Japanese and Korean

- On character pages the Skills table (slot labels included), its Terms table, the slot part of the skill details headings and the full skill text are game text written by `build_pages.py` (`set_skills`), and `systems/life-skills` is written whole by `life_skills.py`: a translator leaves them as they are and translates only the rest.
- Japanese and Korean pages: translated from the English page with the same facts, headings, tables and links; Japanese である調, Korean 한다체. Names come from the Japanese and Korean game data for in-game text and from the official `/jp/` and `/kr/` notices for versions, events, Boards and outfits; a name with neither stays in English. Those notices write UTC+9; the pages keep the UTC+8 times of the English pages. Every page lists the Japanese and Korean counterparts of the notices and data files it cites.

## What the list scripts leave out

- Agent's choices on the lists (2026-11-26): mod parts whose English, Japanese or Korean text is still the Simplified original are left out; dishes that characters prefer and achievement rewards are left out.
- Profile, furniture and food lists (agent, 2026-12-09): a use line that only names what the item grants ("Namecard: X") is not shown as how it is obtained; rows identical in every edition are merged; furniture sections come from the item ids, with per-id overrides where the id misleads (`FURNITURE` in `build_records.py`).
