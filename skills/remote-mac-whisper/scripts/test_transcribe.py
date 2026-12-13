"""Offline tests: python3 -B -m unittest discover -s scripts -p 'test_*.py'."""
import argparse
import hashlib
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import transcribe as cli

SRT = b'1\n00:00:01,000 --> 00:00:02,000\nHello!\n\n2\n00:00:01,900 --> 00:00:03,000\nGoodbye!\n'
JOB = '/mock-home/.cache/remote-mac-whisper/job.a1b2c3d4e5'


class TestTranscribe(unittest.TestCase):
    def test_safe_url(self):
        self.assertEqual(cli.youtube_url('https://youtu.be/Example_123?t=5&si=xyz'),
                         'https://www.youtube.com/watch?v=Example_123')
        for url in ('https://www.youtube.com/playlist?list=a', 'https://youtu.be@other.invalid/Example_123',
                    'https://youtu.be/foo/Example_123', 'https://www.youtube.com/watch?v=Example_123&v=Example_456'):
            with self.subTest(url=url), self.assertRaises(argparse.ArgumentTypeError):
                cli.youtube_url(url)

    def test_resolvable_names_only(self):
        self.assertEqual(cli.hostname('macstudio'), 'macstudio')
        for value in ('.'.join(('192', '0', '2', '1')), 'me@macstudio', '-option', 'macstudio;exit', 'mac..studio'):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                cli.hostname(value)

    def test_srt_cues_allow_overlap(self):
        self.assertEqual(cli.validate_srt(SRT), (2, '00:00:01,000', '00:00:03,000'))
        self.assertEqual(cli.validate_srt(SRT.replace(b'\n', b'\r\n'))[0], 2)

    def test_srt_rejects_empty_or_bad_times(self):
        for data in (b'', b'\xff', SRT.replace(b'00:00:03,000', b'00:00:00,000'),
                     SRT.replace(b'00:00:01,900', b'00:00:00,900'),
                     SRT.replace(b'00:00:03,000', b'00:00:61,000')):
            with self.subTest(data=data), self.assertRaises(ValueError):
                cli.validate_srt(data)

    def run_local(self, digest, data, *, existing=False, racing=False):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'test.srt'
            args = SimpleNamespace(output=output, host='macstudio', device='mps', model='small',
                                   language='en', file=None, url='https://www.youtube.com/watch?v=Example_123')
            if existing:
                output.write_bytes(b'original')

            def mocked_copy(_args, _source, destination):
                Path(destination).write_bytes(data)
                if racing:
                    output.write_bytes(b'original')

            with patch.object(cli, 'remote', side_effect=[JOB, digest, None]) as remote, \
                 patch.object(cli, 'copy', side_effect=mocked_copy):
                if existing or racing:
                    with self.assertRaises(FileExistsError):
                        cli.transcribe(args)
                    self.assertEqual(output.read_bytes(), b'original')
                    if existing:
                        remote.assert_not_called()
                elif digest != hashlib.sha256(data).hexdigest():
                    with self.assertRaisesRegex(ValueError, 'SHA-256'):
                        cli.transcribe(args)
                    self.assertFalse(output.exists())
                else:
                    cli.transcribe(args)
                    self.assertEqual(output.read_bytes(), data)
                if not existing:
                    remote.assert_called_with(args, 'clean', JOB)

    def test_output_verification_and_cleanup(self):
        self.run_local(hashlib.sha256(SRT).hexdigest(), SRT)
        self.run_local('0' * 64, SRT)

    def test_never_overwrite(self):
        self.run_local(hashlib.sha256(SRT).hexdigest(), SRT, existing=True)
        self.run_local(hashlib.sha256(SRT).hexdigest(), SRT, racing=True)


if __name__ == '__main__':
    unittest.main()
