import unittest
from analyzer.core import analyze_text, extract_contacts


class CoreTests(unittest.TestCase):
    def test_analyze_text_with_defaults(self):
        text = 'Experienced Python developer with SQL and AWS experience.'
        res = analyze_text(text)
        self.assertIn('python', res['matches'])
        self.assertIn('sql', res['matches'])
        self.assertIn('aws', res['matches'])
        self.assertIsInstance(res['score'], int)

    def test_extract_contacts(self):
        text = 'Contact: alice@example.com, +1 (555) 123-4567'
        c = extract_contacts(text)
        self.assertIn('alice@example.com', c['emails'])
        self.assertTrue(any('555' in p for p in c['phones']))


if __name__ == '__main__':
    unittest.main()
