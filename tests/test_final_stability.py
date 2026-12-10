import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import Mock, patch
from yama import device, macros, lighting
from yama.app import App


def design():
    return {'Example': {'effect': dict(mode=20, brightness=4, speed=3,
             direction=0, random=0, color=[255, 0, 0]),
             'colors': [[0, 0, 0] for _ in range(device.LED_COUNT)]}}


class FinalStabilityTests(unittest.TestCase):
    def test_design_round_trip(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'designs.json'
            self.assertEqual(lighting.read_designs(path), {})
            lighting.write_designs(path, design())
            self.assertEqual(lighting.read_designs(path), design())

    def test_bad_color_count(self):
        data = design(); data['Example']['colors'].pop()
        with self.assertRaises(ValueError):
            lighting.validate_designs(data)

    def test_bad_effect(self):
        data = design(); data['Example']['effect']['brightness'] = 9
        with self.assertRaises(ValueError):
            lighting.validate_designs(data)

    def test_corrupt_design_read(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'designs.json'; path.write_text('{broken')
            with self.assertRaises(ValueError):
                lighting.read_designs(path)
            self.assertEqual(path.read_text(), '{broken')

    def test_failed_save_preserves_design(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'designs.json'; path.write_text('{}')
            with patch.object(lighting.os, 'replace', side_effect=OSError('failure')):
                with self.assertRaises(OSError):
                    lighting.write_designs(path, design())
            self.assertEqual(path.read_text(), '{}')
            self.assertEqual(list(Path(folder).iterdir()), [path])

    def test_session_preserves_original_error(self):
        kb = Mock(); kb._xfer.side_effect = [None, OSError('disconnected')]
        with self.assertRaisesRegex(ValueError, 'original'):
            with device.Yama.session(kb):
                raise ValueError('original')

    def test_session_end_failure_reported(self):
        kb = Mock(); kb._xfer.side_effect = [None, OSError('disconnected')]
        with self.assertRaises(OSError):
            with device.Yama.session(kb):
                pass

    def test_stop_releases_held_key_in_original_macro(self):
        macro = macros.Macro('Example', events=[macros.Event(False, 4, True)])
        obj = SimpleNamespace(recording=True, _record_macro=macro, _pressed={(False, 4)},
                              _insert_at=1, _last_event_time=1, rec_button=Mock(),
                              rec_hint=Mock(), _show_macro=Mock())
        App._stop_recording(obj)
        self.assertFalse(obj.recording)
        self.assertFalse(macro.events[1].down)
        self.assertEqual(macro.events[1].code, 4)
        self.assertFalse(obj._pressed)
