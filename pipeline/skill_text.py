# The game's skill text as the character pages show it (../AGENTS.md, Decisions: skill text).
#
# The game data marks up its skill text: colours (<Guang>, <NumGreen>, <TextHLT> ...), a term the
# player can open (<hot textstyle="TextEXPL" param="nouns&KEY">term</>), titles (<Title>) and italics
# (<Italic>); every tag is closed by </>. The pages keep the italics as <em> and drop every other tag,
# keeping its text; a line break becomes <br> in a table cell and a new paragraph in the full text.
# Every other character is shown as the game writes it, typos included.
#
# Used by build_records.py (records/characters/<slug>.json, `skills`), build_pages.py (the Skills
# section, its Terms and the full text under each skill of the details section) and
# check_skill_text.py.

import re

# The ability types the character pages show, in the game data's order: the four skills, the two
# passives and the Character Trait of those who have one. `city` (Life Skills) is on systems/life-skills.
TYPES = ('melee', 'skill', 'ultraskill', 'qte', 'passive', 'peculiarity')

# The key of each type's slot label in the game's UI text (NTE_Assets ST_Ui, nte_assets.ui_labels).
SLOT_KEY = {
    'melee': 'WB_CharacterAbility_FlateA',
    'skill': 'WB_CharacterAbility_ESkill',
    'ultraskill': 'WB_CharacterAbility_QSkill',
    'qte': 'WB_CharacterAbility_EntrySkill',
    'passive': 'WB_CharacterAbility_CharacterSpecialPassive',
    'peculiarity': 'WB_CharacterAbility_Juesetexiang',
}
CITY_KEY = 'WB_CharacterAbility_CityAbility'

# A tag: </> closes the innermost open tag; <Name> or <Name attr=...> opens one.
TAG = re.compile(r'</>|<([A-Za-z][A-Za-z0-9]*)(?:\s[^<>]*)?>')
NOUN = re.compile(r'param="nouns&([^"]+)"')

# Slot prefixes the game writes before a phase name ("Basic Attack: Deliverance"). Removed when the
# Simplified name carries its slot's prefix (AGENTS.md: Chinese Skills tables name each skill without
# its slot prefix, except Critical Ripostes); kept otherwise ("Ultimate: Super Claws", 奥义·超级连风爪).
PREFIX = {
    'melee': ('Basic Attack', '普通攻击', '普通攻擊', '通常攻撃', '일반 공격'),
    'skill': ('Redirect Skill', 'Skill', '变轨技能', '變軌技能', 'バイレールスキル', '바이레일 스킬'),
    'ultraskill': ('Ultimate', '极轨终结', '極軌終結', 'EXレール終結', '울티메이트'),
}


def clean(s):
    return (s or '').replace('\r\n', '\n').replace('\r', '\n').strip()


def segments(text):
    # [(text, italic)] with every tag removed; adjacent runs of the same kind merged.
    out, stack, pos = [], [], 0
    for m in TAG.finditer(text):
        if m.start() > pos:
            out.append([text[pos:m.start()], 'Italic' in stack])
        if m.group(0) == '</>':
            if stack:
                stack.pop()
        else:
            stack.append(m.group(1))
        pos = m.end()
    if pos < len(text):
        out.append([text[pos:], 'Italic' in stack])
    merged = []
    for s, it in out:
        if merged and merged[-1][1] == it:
            merged[-1][0] += s
        elif s:
            merged.append([s, it])
    return [(s, it) for s, it in merged]


def tags(text):
    return {m.group(1) for m in TAG.finditer(text) if m.group(1)}


def plain(text):
    # The text without any markup.
    return ''.join(s for s, _ in segments(text))


def shown(text):
    # The text with only its italics marked, as <Italic>…</> per line: what the pages show of it.
    lines = [[]]
    for s, it in segments(clean(text)):
        for i, part in enumerate(s.split('\n')):
            if i:
                lines.append([])
            if part:
                lines[-1].append((part, it))
    return '\n'.join(''.join(f'<Italic>{p}</>' if it else p for p, it in line) for line in lines)


def nouns(text):
    return NOUN.findall(text)


def phase_name(name, zh, kind):
    # The name a Skills table shows: no tags, no slot prefix (when the Simplified name has one), and
    # no 「」 around a whole name (「业」 is 业 in the table).
    name, zh = plain(clean(name)).strip(), plain(clean(zh)).strip()
    if any(re.match(re.escape(p) + r'\s*[:：]', zh) for p in PREFIX.get(kind, ())):
        for p in PREFIX[kind]:
            m = re.match(re.escape(p) + r'\s*[:：]\s*', name)
            if m:
                name = name[m.end():]
                break
    m = re.fullmatch(r'「([^「」]+)」', name)
    return m.group(1) if m else name


def md_line(parts, escape):
    out = ''
    for p, it in parts:
        e = escape(p)
        out += f'<em>{e}</em>' if it else e
    return out


def md_lines(text, escape):
    # [Markdown line] for each line of the text (empty lines kept as '').
    lines = [[]]
    for s, it in segments(clean(text)):
        for i, part in enumerate(s.split('\n')):
            if i:
                lines.append([])
            if part:
                lines[-1].append((part, it))
    out = []
    for line in lines:
        # Spaces at the ends of a line are not shown.
        if line:
            line[0] = (line[0][0].lstrip(), line[0][1])
            line[-1] = (line[-1][0].rstrip(), line[-1][1])
        out.append(md_line([x for x in line if x[0]], escape))
    return out


def md_cell(text, escape):
    # One table cell: lines joined with <br>.
    return '<br>'.join(md_lines(text, escape))


def md_paragraphs(text, escape):
    # One paragraph per non-empty line.
    return [l for l in md_lines(text, escape) if l]
