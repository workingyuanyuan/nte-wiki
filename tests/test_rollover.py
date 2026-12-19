"""Offline checks for a game data update. Run from the site root with python3 -B tests/test_rollover.py."""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, 'pipeline')
import build_pages
import build_records
import everness_keys
import index_pages
import life_skills
import nte_assets


class Rollover(unittest.TestCase):
    def test_fresh_item_cache(self):
        items = {'en': dict.fromkeys(['Friendship_1_1003', 'CabinetKey_200', 'CabinetKey_102', 'weeklycloneboss_a01_02'])}
        with patch.object(everness_keys, 'items', return_value=items), \
             patch.object(everness_keys, 'list_keys', return_value={}), \
             patch.object(everness_keys, 'minigame_keys', return_value={}), \
             patch.object(everness_keys, 'item_keys', return_value={'duplicate': everness_keys.ENDGAME[0]}):
            keys = everness_keys.item_pages()
        self.assertTrue(set(everness_keys.ENDGAME) <= set(keys))
        self.assertTrue({'Friendship_1_1003', 'CabinetKey_102', 'weeklycloneboss_a01_02'} <= set(keys))
        self.assertNotIn('CabinetKey_200', keys)
        self.assertFalse(everness_keys.NO_EVERNESS.intersection(keys))
        self.assertEqual(len(keys), len(set(keys)))

    def test_character_citations_replace_the_old_commit(self):
        for lang in build_pages.LANGS:
            page = Path(build_pages.DOCS, build_pages.PREFIX[lang], 'characters/adler.md').read_text(encoding='utf-8')
            old = page.replace(nte_assets.COMMIT, 'a' * 40).replace(nte_assets.COMMIT[:7], 'aaaaaaa')
            updated = build_pages.set_ui_sources(old, lang, True)
            self.assertEqual(updated.count(nte_assets.COMMIT), 5)
            self.assertNotIn('aaaaaaa', updated)
            self.assertEqual(build_pages.set_ui_sources(updated, lang, True), updated)

    def test_release_and_data_can_arrive_separately(self):
        notes = {k: ('2099-01-01', f'https://nte.perfectworld.com/{k}/fixture') for k in index_pages.NOTE_LOCALES}
        records = life_skills.records()
        chars = build_pages.characters()
        for _, _, rec in records:
            rec['version'] = '9.10.4'
        with patch.object(life_skills, 'ui_label', return_value='City'):
            for lang in build_pages.LANGS:
                systems = index_pages.page('systems', lang, '9.11', notes)
                self.assertIn('9.11', systems)
                self.assertIn('2099-01-01', systems)
                self.assertIn('/9.10.4/en/achievement.json', index_pages.page('items', lang, '9.10.4'))
                self.assertIn('/9.10.4/en/character/', life_skills.page(lang, records, chars))
            records[0][2]['version'] = '9.9.4'
            with self.assertRaises(ValueError):
                life_skills.page('en', records, chars)

    def test_incomplete_character_data(self):
        self.assertTrue(build_records.placeholder_skills({'abilities': []}))
        phase = {'desc': '測試'}
        data = {'abilities': [{'type': 'melee', 'phases': [phase]}]}
        self.assertTrue(build_records.placeholder_skills(data))
        phase['desc'] = 'Attack'
        self.assertFalse(build_records.placeholder_skills(data))


if __name__ == '__main__':
    unittest.main()
