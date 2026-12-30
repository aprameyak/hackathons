import unittest
from unittest.mock import patch

import scrape_hackathons as s


CARD_HTML = '''
<a href="/hackathons/test-hack">
  <h3>Test Hack 2027</h3>
  <div>
    <span itemProp="startDate" content="2027-02-01T05:00:00.000Z">2027-02-01T05:00:00.000Z</span>
    <span itemProp="endDate" content="2027-02-03T22:00:00.000Z">2027-02-03T22:00:00.000Z</span>
  </div>
</a>
'''

CARD_HTML_NO_DATES = '''
<a href="/hackathons/no-dates-hack">
  <h3>No Dates Hack</h3>
</a>
'''


class FakeResponse:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        pass


class HackClubDateExtractionTest(unittest.TestCase):
    def test_extracts_schema_org_dates_from_card(self):
        with patch.object(s.requests, 'get', return_value=FakeResponse(CARD_HTML)):
            results = s.scrape_hackclub()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['start_date'], '2027-02-01')
        self.assertEqual(results[0]['end_date'], '2027-02-03')

    def test_missing_dates_fall_back_to_empty_strings(self):
        with patch.object(s.requests, 'get', return_value=FakeResponse(CARD_HTML_NO_DATES)):
            results = s.scrape_hackclub()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['start_date'], '')
        self.assertEqual(results[0]['end_date'], '')


if __name__ == '__main__':
    unittest.main()
