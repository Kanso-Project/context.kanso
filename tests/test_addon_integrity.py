"""Manifest and acyclic dependency tests for context.kanso."""
import os
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


class TestAddonIntegrity(unittest.TestCase):
    def test_addon_xml_acyclic_and_kanso_branded(self):
        root = ET.parse(os.path.join(REPO_ROOT, 'addon.xml')).getroot()
        self.assertEqual(root.attrib.get('id'), 'context.kanso')
        self.assertEqual(root.attrib.get('version'), '1.0.0')
        self.assertIsNotNone(root.find("./extension[@point='kodi.context.item']"))
        imports = {el.attrib.get('addon') for el in root.findall('./requires/import')}
        self.assertNotIn('plugin.video.kanso', imports)
