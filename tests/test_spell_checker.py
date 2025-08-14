import unittest
from spell_checker import suggest_corrections, levenshtein_distance

class TestSpellChecker(unittest.TestCase):
    def test_suggest_corrections(self):
        words = ['hello', 'world', 'help']
        suggestions = suggest_corrections('helo', words)
        self.assertIn('hello', suggestions)

    def test_levenshtein_distance(self):
        self.assertEqual(levenshtein_distance('kitten', 'sitting'), 3)
        self.assertEqual(levenshtein_distance('flaw', 'lawn'), 2)

if __name__ == '__main__':
    unittest.main() 