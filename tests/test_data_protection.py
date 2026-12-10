import unittest
import tempfile
from pathlib import Path
from unittest.mock import Mock, patch
from yama import device, macros, settings


def backup():
    return dict(format='yama-control/1', config=bytes(device.CONFIG_STRIDE * device.PROFILES).hex(),
                keymaps=[bytes(device.KEYMAP_SIZE).hex()] * device.PROFILES,
                colors=[bytes(device.COLORS_SIZE).hex()] * device.PROFILES,
                macros=macros.encode_blob([macros.Macro('Example')]).hex())


class ProtectionTests(unittest.TestCase):
    def test_valid_backup(self):
        self.assertEqual(len(device.validate_backup(backup())[1]), 3)

    def test_invalid_backups_no_writes(self):
        for key, value in [('colors', ['00']), ('config', 'zz'), ('macros', 'aa55'), ('keymaps', None)]:
            with self.subTest(key=key):
                data = backup(); data[key] = value
                kb = Mock()
                with self.assertRaises(ValueError):
                    device.Yama.restore(kb, data)
                kb._write.assert_not_called()

    def test_oversized_backup_no_writes(self):
        kb = Mock(); kb.read_macro_limit.return_value = 16
        with self.assertRaises(ValueError):
            device.Yama.restore(kb, backup())
        kb._write.assert_not_called()

    def test_short_usb_read(self):
        kb = Mock(); kb._xfer.return_value = bytes(9)
        with self.assertRaises(device.ProtocolError):
            device.Yama._read(kb, device.CMD_READ_CONFIG, 20)

    def test_short_capabilities(self):
        kb = Mock(); kb._xfer.return_value = bytes(10)
        with self.assertRaises(device.ProtocolError):
            device.Yama.read_macro_limit(kb)

    def test_truncated_macro(self):
        blob = macros.encode_blob([macros.Macro('Example')])
        with self.assertRaises(ValueError):
            macros.decode_blob(blob[:-1])

    def test_invalid_macro_offset(self):
        blob = bytearray(macros.encode_blob([macros.Macro('Example')]))
        blob[16:18] = b'\x00\x00'
        with self.assertRaises(ValueError):
            macros.decode_blob(bytes(blob))

    def test_empty_macro_blob(self):
        self.assertEqual(macros.decode_blob(b''), [])

    def test_settings_replace_failure_preserves_original(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'settings.json'; path.write_text('{"language":"es"}')
            with patch.object(settings, 'APP_DIR', Path(folder)), patch.object(settings, 'SETTINGS_FILE', path), patch.object(settings.os, 'replace', side_effect=OSError('failure')):
                with self.assertRaises(OSError):
                    settings.save_settings({'language':'en'})
                self.assertEqual(path.read_text(), '{"language":"es"}')
                self.assertEqual(list(Path(folder).iterdir()), [path])
