import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch
from yama.app import App
from yama import macros


class SelectionTests(unittest.TestCase):
    def test_missing_selection(self):
        obj = SimpleNamespace(macro_list=Mock(), macros=[])
        obj.macro_list.curselection.return_value = ()
        self.assertEqual(App._current_macro(obj), (None, None))

    def test_stale_selection(self):
        obj = SimpleNamespace(macro_list=Mock(), macros=[])
        obj.macro_list.curselection.return_value = (1,)
        self.assertEqual(App._current_macro(obj), (None, None))

    def test_valid_selection(self):
        macro = macros.Macro('Example')
        obj = SimpleNamespace(macro_list=Mock(), macros=[macro])
        obj.macro_list.curselection.return_value = (0,)
        self.assertEqual(App._current_macro(obj), (0, macro))

    def test_read_failure_does_not_unpack(self):
        for result in (None, True):
            obj = SimpleNamespace(recording=False, with_keyboard=Mock(return_value=result))
            App.load_all(obj)

    def test_text_creation_without_selection(self):
        obj = SimpleNamespace(recording=False, _current_macro=Mock(return_value=(None, None)), _new_macro=Mock())
        with patch('yama.app.simpledialog.askstring') as dialog:
            App._from_text(obj)
            dialog.assert_not_called()

    def test_record_creation_without_selection(self):
        obj = SimpleNamespace(_current_macro=Mock(return_value=(None, None)), _new_macro=Mock(), recording=False)
        App._toggle_record(obj)
        self.assertFalse(obj.recording)
