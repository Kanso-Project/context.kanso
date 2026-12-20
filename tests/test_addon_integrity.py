"""Manifest, acyclic dependency, and icon-theme deduplication tests for context.kanso."""
import hashlib
import os
import unittest
import xml.etree.ElementTree as ET
from collections import defaultdict

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CANONICAL_ALIAS_TARGETS = (
    'current.png',
    'on_hold.png',
    'sort_select.png',
    'onas.png',
    'latest.png',
    'airing_anime.png',
)


class TestAddonIntegrity(unittest.TestCase):
    def test_addon_xml_acyclic_and_kanso_branded(self):
        root = ET.parse(os.path.join(REPO_ROOT, 'addon.xml')).getroot()
        self.assertEqual(root.attrib.get('id'), 'context.kanso')
        self.assertRegex(
            root.attrib.get('version') or '',
            r'^\d+\.\d+\.\d+(?:\.(?:omega|piers)\.\d+)?$',
        )
        self.assertIsNotNone(root.find("./extension[@point='kodi.context.item']"))
        imports = {el.attrib.get('addon') for el in root.findall('./requires/import')}
        self.assertNotIn('plugin.video.kanso', imports)

    def test_icon_themes_have_zero_byte_identical_png_duplicates(self):
        icons_root = os.path.join(REPO_ROOT, 'resources', 'images', 'icons')
        themes = sorted(
            d for d in os.listdir(icons_root) if os.path.isdir(os.path.join(icons_root, d))
        )
        self.assertEqual(len(themes), 8)
        for theme in themes:
            tdir = os.path.join(icons_root, theme)
            for target in CANONICAL_ALIAS_TARGETS:
                self.assertTrue(
                    os.path.isfile(os.path.join(tdir, target)),
                    f'Missing canonical icon {theme}/{target}',
                )
            by_sha = defaultdict(list)
            for fn in sorted(os.listdir(tdir)):
                if fn.endswith('.png'):
                    with open(os.path.join(tdir, fn), 'rb') as fh:
                        by_sha[hashlib.sha256(fh.read()).hexdigest()].append(fn)
            dups = [names for names in by_sha.values() if len(names) > 1]
            self.assertEqual(dups, [], f'Duplicate icon PNGs in {theme}: {dups}')
