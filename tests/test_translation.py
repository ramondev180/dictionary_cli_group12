import unittest
from translation import TranslationTable
import os
import csv

class TestTranslationTable(unittest.TestCase):
    def setUp(self):
        self.test_csv = 'test_translation.csv'
        with open(self.test_csv, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['source', 'target'])
            writer.writeheader()
            writer.writerow({'source': 'hello', 'target': 'hola'})
        self.table = TranslationTable()
        self.table.load_from_csv(self.test_csv, 'English', 'Spanish')

    def tearDown(self):
        os.remove(self.test_csv)

    def test_translate(self):
        result = self.table.translate('hello', 'English', 'Spanish')
        self.assertEqual(result, 'hola')

if __name__ == '__main__':
    unittest.main() 