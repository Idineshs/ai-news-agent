# © 2026 Dinesan Salimkumar. All rights reserved for original contributions.
from digest_agent import *
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import Mock


class Digest(unittest.TestCase):
    def setUp(self):
        d = TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.path = Path(d.name)/"seen.json"
        self.args = feedparser.parse("sample.xml").entries, datetime(2026,1,3,12,tzinfo=timezone.utc), self.path

    def test_preview(self):
        body = run(*self.args)
        self.assertEqual(body.count("https://"), 2)
        self.assertNotIn("archive", body)
        self.assertFalse(self.path.exists())

    def test_failure(self):
        with self.assertRaises(OSError):
            run(*self.args, deliver=Mock(side_effect=OSError))
        self.assertFalse(self.path.exists())

    def test_repeat(self):
        sender = Mock()
        run(*self.args, deliver=sender)
        run(*self.args, deliver=sender)
        sender.assert_called_once()

    def test_limit(self):
        entries, now, path = self.args
        rows = [dict(entries[0], link=f"https://example.org/{i}") for i in range(10)]
        run(rows, now, path, Mock())
        self.assertEqual(len(json.loads(path.read_text())), 8)
