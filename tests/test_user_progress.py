import unittest
import os
from user_progress import UserProgress
from datetime import datetime, timedelta
import json

class TestUserProgress(unittest.TestCase):
    def setUp(self):
        self.progress_file = 'test_user_progress.json'
        self.progress = UserProgress(self.progress_file)
        self.language = 'English'
        self.word = 'hello'
        self.progress.mark_learned(self.word, self.language)

    def tearDown(self):
        if os.path.exists(self.progress_file):
            os.remove(self.progress_file)

    def test_mark_learned(self):
        self.assertIn(self.word, self.progress.progress[self.language])

    def test_update_review(self):
        self.progress.update_review(self.word, self.language, True)
        entry = self.progress.progress[self.language][self.word]
        self.assertEqual(entry['correct'], 1)
        self.progress.update_review(self.word, self.language, False)
        entry = self.progress.progress[self.language][self.word]
        self.assertEqual(entry['incorrect'], 1)

    def test_due_words(self):
        # Set last reviewed to 2 days ago, interval 1
        self.progress.progress[self.language][self.word]['last_reviewed'] = (datetime.now() - timedelta(days=2)).isoformat()
        self.progress.progress[self.language][self.word]['interval'] = 1
        self.progress.save_progress()
        due = self.progress.get_due_words(self.language)
        self.assertIn(self.word, due)

    def test_stats(self):
        stats = self.progress.get_stats(self.language)
        self.assertEqual(stats['total_learned'], 1)

if __name__ == '__main__':
    unittest.main() 