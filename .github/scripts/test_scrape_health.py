import unittest

from check_scrape_health import check

BASELINE = {'MLH': 48, 'Devfolio': 22}


class CheckTest(unittest.TestCase):
    def test_healthy(self):
        log = 'MLH: 50 raw events\nDevfolio: 20 raw events\n'
        self.assertEqual(check(log, BASELINE), [])

    def test_zero_events(self):
        log = 'MLH: 0 raw events\nDevfolio: 20 raw events\n'
        self.assertEqual(len(check(log, BASELINE)), 1)

    def test_big_drop(self):
        log = 'MLH: 50 raw events\nDevfolio: 2 raw events\n'
        self.assertEqual(len(check(log, BASELINE)), 1)

    def test_missing_source(self):
        log = 'Devfolio: fetch error — 404\nMLH: 50 raw events\n'
        self.assertEqual(check(log, BASELINE), ['Devfolio: no result in log'])


if __name__ == '__main__':
    unittest.main()
