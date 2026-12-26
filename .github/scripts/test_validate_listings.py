import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from validate_listings import VALID_OPEN_TO, validate_duplicate_names, validate_duplicate_urls, validate_entry


def listing(name, url, start=''):
    return {
        'name': name,
        'organizer': 'Org',
        'location': 'Virtual',
        'mode': 'Virtual',
        'start_date': start,
        'end_date': start,
        'open_to': 'All',
        'prize_pool': 'Unknown',
        'url': url,
        'date_added': '2026-01-01',
    }


class OpenToTest(unittest.TestCase):
    def test_open_to_values(self):
        for value in VALID_OPEN_TO:
            row = dict(listing('Hack', ''), open_to=value)
            self.assertFalse(any('open_to' in str(v) for v in validate_entry(row)), value)

    def test_unknown_open_to_is_rejected(self):
        row = dict(listing('Hack', ''), open_to='Adults')
        self.assertTrue(any('invalid open_to' in str(v) for v in validate_entry(row)))


class DuplicateListingsTest(unittest.TestCase):
    def test_prize_currencies(self):
        def prize_errors(prize):
            row = dict(listing('Hack', ''), prize_pool=prize)
            return [v for v in validate_entry(row) if 'prize_pool' in str(v)]

        for prize in ('$1,000', '€5,000', '£500', '¥100,000', '₹50,000', 'Unknown'):
            self.assertEqual(prize_errors(prize), [], prize)
        self.assertTrue(prize_errors('1000 EUR'))
        self.assertTrue(prize_errors('€,,,'))

    def test_duplicate_name_same_start(self):
        rows = [
            listing('Spring Hack', 'https://example.com/a', '2027-03-01'),
            listing('spring hack', 'https://example.com/b', '2027-03-01'),
        ]
        found = validate_duplicate_names(rows)
        self.assertEqual(len(found), 1)
        self.assertIn('duplicate name', found[0][1])

    def test_duplicate_name_missing_start(self):
        rows = [
            listing('Spring Hack', 'https://example.com/a', ''),
            listing('Spring Hack', 'https://example.com/b', '2027-03-01'),
        ]
        self.assertEqual(len(validate_duplicate_names(rows)), 1)

    def test_same_name_different_year(self):
        rows = [
            listing('Spring Hack', 'https://example.com/a', '2026-03-01'),
            listing('Spring Hack', 'https://example.com/b', '2027-03-01'),
        ]
        self.assertEqual(validate_duplicate_names(rows), [])

    def test_duplicate_url(self):
        rows = [
            listing('One', 'https://example.com/hack', '2027-03-01'),
            listing('Two', 'https://example.com/hack/', '2027-04-01'),
        ]
        found = validate_duplicate_urls(rows)
        self.assertEqual(len(found), 1)

    def test_script_exits_nonzero_for_duplicate_names(self):
        rows = [
            listing('Spring Hack', 'https://example.com/a', '2027-03-01'),
            listing('Spring Hack', 'https://example.com/b', '2027-03-01'),
        ]
        script = Path(__file__).with_name('validate_listings.py')
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, 'listings.json').write_text(json.dumps(rows))
            result = subprocess.run(
                [sys.executable, str(script)],
                cwd=tmp,
                capture_output=True,
                text=True,
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('duplicate name', result.stdout)


if __name__ == '__main__':
    unittest.main()
