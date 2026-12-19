# Checks the skill text on the character pages against the sources it comes from, not against the
# records: for every character with skill text and every language, each name and Description cell of
# the Skills table, each row of its Terms table and each paragraph of full text in the skill details
# must be the source text after the markup rules of pipeline/skill_text.py (italics kept, other tags
# dropped, one line per <br> or paragraph). Sources: the nanoka.cc files (English, Simplified Chinese,
# Japanese, Korean); for Traditional Chinese the everness.info skill tab or the NTE_Assets zh-Hant
# string that the record's `tw_from` names. Also every row of systems/life-skills (character, Life
# Skill name, level and text). Prints PASS or each mismatch, then counts per character.
#
#   uv run --with opencc-python-reimplemented pipeline/check_skill_text.py

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pages import DOCS, LANGS, PREFIX, SK, cells, section  # noqa: E402
from build_records import EVERNESS, character_data, character_ids, everness_phases, load, nte  # noqa: E402
from skill_text import TYPES, clean, phase_name, shown  # noqa: E402



def norm_lines(text):
    # The lines of a shown text, with spaces at the ends of each line (inside or outside its italics)
    # removed and empty lines dropped.
    out = []
    for line in text.split('\n'):
        line = re.sub(r'^(<Italic>)?\s+', lambda m: m.group(1) or '', line.strip())
        line = re.sub(r'\s+(</>)?$', lambda m: m.group(1) or '', line)
        line = line.replace('<Italic></>', '')
        if line:
            out.append(line)
    return out


def from_page(md_text):
    # Page Markdown back to the shown form: <br> and paragraphs to lines, <em> to <Italic>, escapes undone.
    t = md_text.replace('<br>', '\n').replace('<em>', '<Italic>').replace('</em>', '</>')
    return re.sub(r'\\(.)', r'\1', t)


def skill_cards(cid, rec):
    # A new character can have all its Taiwan text in NTE_Assets before its
    # Everness tab is available. Always require the file when the record cites it.
    if not rec['skills']['sources'].get('zh-tw'):
        return []
    return load(os.path.join(EVERNESS, cid + '.skills.json'))['cards']


def sources(slug, cid, rec):
    # {lang: [ability: [phase: {name, brief, full}]]} and {lang: {noun id: (title, desc)}} from the sources.
    data = character_data(cid)
    out, terms = {}, {}
    for lang, d in data.items():
        ab = [a for a in d['abilities'] if a['type'] in TYPES]
        out[lang] = [[{'name': p['name'], 'brief': p['simple_desc'] if p['simple_desc'] is not None else p['desc'], 'full': p['desc']} for p in a['phases']] for a in ab]
        terms[lang] = {n['id']: (n['title'], n['desc']) for n in (d.get('nouns') or {}).values()}
    ev = skill_cards(cid, rec)
    allz = data['zh-cn']['abilities']
    cards = [everness_phases(slug, c, a) for c, a in zip(ev, allz) if a['type'] in TYPES]
    hant = nte().hant
    tw = []
    for i, a in enumerate(rec['skills']['abilities']):
        tw.append([])
        for j, ph in enumerate(a['phases']):
            x = {}
            for f in ('name', 'brief', 'full'):
                origin = ph['tw_from'][f]
                x[f] = cards[i][j][f] if origin == 'everness' else hant[origin.split(':', 2)[2]]
            tw[-1].append(x)
    out['zh-tw'] = tw
    terms['zh-tw'] = {}
    by = {clean(t['title']): t for c in ev for t in c['terms']}
    for n in rec['skills']['nouns']:
        o = n['tw_from']
        # everness.info's box for this term is the one under the title NTE_Assets gives the term.
        e = by.get(clean(nte().get(data['zh-cn']['nouns'][next(k for k, v in data['zh-cn']['nouns'].items() if v['id'] == n['id'])]['title'], 'check', [n['id']], ['{id}_name'])[0] or ''))
        title = e['title'] if o['title'] == 'everness' else hant[o['title'].split(':', 2)[2]]
        desc = e['text'] if o['desc'] == 'everness' else hant[o['desc'].split(':', 2)[2]]
        terms['zh-tw'][n['id']] = (title, desc)
    return out, terms


def check(slug, cid, rec, lang, src, terms, bad):
    md = open(f'{DOCS}/{PREFIX[lang]}characters/{slug}.md', encoding='utf-8').read()
    lab = SK[lang]
    n = 0
    s = section(md, lab['skills_h'])
    text = md[s[0]:s[1]]
    skill_part, _, term_part = text.partition(f"### {lab['terms_h']}\n")
    rows = [cells(l) for l in skill_part.split('\n') if l.startswith('|')][2:]
    want = [(a['type'], p) for a, ps in zip(rec['skills']['abilities'], src[lang]) for p in ps]
    if len(rows) != len(want):
        bad.append(f'{lang}/{slug}: Skills table has {len(rows)} rows, the sources {len(want)} phases')
        return n
    zh = [p for ps in src['zh-cn'] for p in ps]
    for r, (kind, p), z in zip(rows, want, zh):
        name = phase_name(p['name'], z['name'], kind)
        if from_page(r[1]) != name:
            bad.append(f'{lang}/{slug}: name {from_page(r[1])!r} != {name!r}')
        if norm_lines(from_page(r[2])) != norm_lines(shown(p['brief'])):
            bad.append(f'{lang}/{slug}: brief of {name}:\n  page:   {norm_lines(from_page(r[2]))}\n  source: {norm_lines(shown(p["brief"]))}')
        n += 2
    trows = [cells(l) for l in term_part.split('\n') if l.startswith('|')][2:]
    nouns = rec['skills']['nouns']
    if len(trows) != len(nouns):
        bad.append(f'{lang}/{slug}: Terms table has {len(trows)} rows, the record {len(nouns)} terms')
    for r, t in zip(trows, nouns):
        title, desc = terms[lang][t['id']]
        if from_page(r[0]) != clean(title):
            bad.append(f'{lang}/{slug}: term {from_page(r[0])!r} != {clean(title)!r}')
        if norm_lines(from_page(r[1])) != norm_lines(shown(desc)):
            bad.append(f'{lang}/{slug}: term text of {clean(title)}:\n  page:   {norm_lines(from_page(r[1]))}\n  source: {norm_lines(shown(desc))}')
        n += 2
    # Full text: the paragraphs between each skill heading and its value table, and the passive sections.
    s = section(md, lab['details_h'])
    parts = re.split(r'^### .*\n', md[s[0]:s[1]], flags=re.M)[1:]
    shown_ab = [(a, ps) for a, ps in zip(rec['skills']['abilities'], src[lang])]
    skills = [(a, ps) for a, ps in shown_ab if a['type'] not in ('passive', 'peculiarity')]
    passives = [(a, ps) for a, ps in shown_ab if a['type'] in ('passive', 'peculiarity') and shown(a['phases'][0]['full']['zh-cn']) != shown(a['phases'][0]['brief']['zh-cn'])]
    if len(parts) != len(skills) + len(passives):
        bad.append(f'{lang}/{slug}: {len(parts)} sections in the skill details, expected {len(skills) + len(passives)}')
        return n
    for part, (a, ps) in zip(parts, skills + passives):
        block = part.split('\n|')[0]
        paras = [p.strip() for p in block.split('\n\n') if p.strip()]
        expect = []
        for p, z in zip(ps, src['zh-cn'][[x[0] for x in shown_ab].index(a)]):
            if len(ps) > 1:
                expect.append(('name', phase_name(p['name'], z['name'], a['type'])))
            expect += [('text', line) for line in norm_lines(shown(p['full']))]
        got = []
        for para in paras:
            m = re.fullmatch(r'<strong>(.*)</strong>', para)
            got.append(('name', from_page(m.group(1))) if m else ('text', norm_lines(from_page(para))[0] if norm_lines(from_page(para)) else ''))
        if got != expect:
            for k, (g, e) in enumerate(zip(got + [None] * len(expect), expect + [None] * len(got))):
                if g != e:
                    bad.append(f'{lang}/{slug}: full text of {a["type"]}, paragraph {k + 1}:\n  page:   {g}\n  source: {e}')
                    break
        n += len(expect)
    return n


def check_life_skills(ids, bad):
    # systems/life-skills: every row's character, skill name, level and text against the nanoka.cc
    # files (city abilities, `desc` of each level) and, for Traditional Chinese, the everness.info card
    # or the NTE_Assets string that the record's `tw_from` names.
    from life_skills import PAGE, records
    hant = nte().hant
    recs = records()
    n = 0
    for lang in LANGS:
        md = open(f'{DOCS}/{PREFIX[lang]}{PAGE}', encoding='utf-8').read()
        rows = [cells(l) for l in md.split('\n---\n', 1)[1].split('\n') if l.startswith('|')][2:]
        want = []
        for slug, cid, rec in recs:
            data = character_data(cid)
            ev = skill_cards(cid, rec) if lang == 'zh-tw' else []
            allz = data['zh-cn']['abilities']
            for c in rec['skills']['city']:
                i = next(k for k, a in enumerate(allz) if a['id'] == c['id'])
                if lang == 'zh-tw':
                    lv_text = {}
                    if ev:
                        card = ev[i]
                        lv_text = dict((int(m.group(1)), m.group(2)) for m in (re.match(r'等級 (\d+): (.*)$', p, re.S) for p in re.split(r'(?<!\r)\n\n', card['full'])))
                    o = c['tw_from']['name']
                    name = ev[i]['name'] if o == 'everness' else hant[o.split(':', 2)[2]]
                else:
                    a = next(x for x in data[lang]['abilities'] if x['id'] == c['id'])
                    name = a['name']
                for x in c['levels']:
                    if lang == 'zh-tw':
                        o = x['tw_from']
                        text = lv_text[x['lv']] if o == 'everness' else hant[o.split(':', 2)[2]]
                    else:
                        ph = next(p for p in a['phases'] if int(re.sub(r'\D', '', p['name'])) == x['lv'])
                        text = ph['desc']
                    want.append((slug, clean(name), str(x['lv']), norm_lines(shown(text))))
        if len(rows) != len(want):
            bad.append(f'{lang}/life-skills: {len(rows)} rows, the sources {len(want)} levels')
            continue
        for r, (slug, name, lv, text) in zip(rows, want):
            got = (re.search(r'/characters/([a-z0-9-]+)/\)', r[0]).group(1), from_page(r[1]), r[2], norm_lines(from_page(r[3])))
            if got != (slug, name, lv, text):
                bad.append(f'{lang}/life-skills: row of {slug} {name} Lv.{lv}:\n  page:   {got}\n  source: {(slug, name, lv, text)}')
            n += 2
    return n


if __name__ == '__main__':
    ids = character_ids()
    bad, total = [], {}
    for slug, cid in ids.items():
        rec = load(f'records/characters/{slug}.json')
        if not rec.get('skills'):
            continue
        src, terms = sources(slug, cid, rec)
        total[slug] = sum(check(slug, cid, rec, lang, src, terms, bad) for lang in LANGS)
    life = check_life_skills(ids, bad)
    for b in bad:
        print(b)
    print(f"{len(total)} characters, {sum(total.values())} strings compared in five languages; systems/life-skills: {life} strings; " + ('PASS' if not bad else f'{len(bad)} mismatches'))
    for slug, n in total.items():
        print(f'  {slug}: {n}')
    sys.exit(1 if bad else 0)
