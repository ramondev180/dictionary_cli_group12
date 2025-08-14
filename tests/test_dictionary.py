import unittest
from dictionary import Dictionary, Word
import os
import csv

class TestDictionary(unittest.TestCase):
    def setUp(self):
        self.test_csv = 'test_words.csv'
        with open(self.test_csv, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['word', 'definition', 'pronunciation', 'language'])
            writer.writeheader()
            writer.writerow({'word': 'hello', 'definition': 'A greeting', 'pronunciation': 'həˈloʊ', 'language': 'English'})
        self.dictionary = Dictionary()
        self.dictionary.load_from_csv(self.test_csv)

    def tearDown(self):
        os.remove(self.test_csv)

    def test_lookup(self):
        word = self.dictionary.lookup('hello', 'English')
        self.assertIsNotNone(word)
        self.assertEqual(word.definition, 'A greeting')

    def test_pronunciation(self):
        pron = self.dictionary.get_pronunciation('hello', 'English')
        self.assertEqual(pron, 'həˈloʊ')

if __name__ == '__main__':
    unittest.main() 