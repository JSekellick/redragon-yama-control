
"""Tests for English and Spanish localization."""

import unittest

from yama.i18n import (
    TRANSLATIONS,
    get_language,
    set_language,
    tr,
)
from yama.macros import Event


class InternationalizationTest(unittest.TestCase):

    def setUp(self):
        self.original_language = get_language()

    def tearDown(self):
        set_language(self.original_language)

    def test_translation_keys_match(self):
        self.assertEqual(
            set(TRANSLATIONS["en"]),
            set(TRANSLATIONS["es"])
        )

    def test_english_translation(self):
        set_language("en")
        self.assertEqual(tr("tab.lighting"), "Lighting")

    def test_spanish_translation(self):
        set_language("es")
        self.assertEqual(tr("tab.lighting"), "Iluminación")

    def test_invalid_language(self):
        with self.assertRaises(ValueError):
            set_language("invalid")

    def test_english_space_key(self):
        set_language("en")
        event = Event(False, 0x2C, True)
        self.assertEqual(event.label(), "Space")

    def test_spanish_space_key(self):
        set_language("es")
        event = Event(False, 0x2C, True)
        self.assertEqual(event.label(), "Espacio")

    def test_english_backspace(self):
        set_language("en")
        event = Event(False, 0x2A, True)
        self.assertEqual(event.label(), "Backspace")

    def test_language_preserves_hid_code(self):
        event = Event(False, 0x2C, True)

        set_language("en")
        english_label = event.label()

        set_language("es")
        spanish_label = event.label()

        self.assertNotEqual(english_label, spanish_label)
        self.assertEqual(event.code, 0x2C)

    def test_formatted_translation(self):
        set_language("en")
        result = tr("macro.profile_keys", profile=2)

        self.assertEqual(result, "G Keys for Profile P2")


if __name__ == "__main__":
    unittest.main()
