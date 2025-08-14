"""
user_progress.py
Module for tracking user vocabulary learning and review scheduling.
"""
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class UserProgress:
    """Tracks user progress, learned words, and review scheduling."""
    def __init__(self, progress_file: str = 'user_progress.json'):
        self.progress_file = progress_file
        self.progress: Dict[str, Dict] = {}
        self.load_progress()

    def load_progress(self):
        if os.path.exists(self.progress_file):
            with open(self.progress_file, 'r', encoding='utf-8') as f:
                self.progress = json.load(f)
        else:
            self.progress = {}

    def save_progress(self):
        with open(self.progress_file, 'w', encoding='utf-8') as f:
            json.dump(self.progress, f, indent=2)

    def mark_learned(self, word: str, language: str):
        now = datetime.now().isoformat()
        self.progress.setdefault(language, {})[word] = {
            'last_reviewed': now,
            'interval': 1,
            'correct': 0,
            'incorrect': 0
        }
        self.save_progress()

    def update_review(self, word: str, language: str, correct: bool):
        entry = self.progress.setdefault(language, {}).setdefault(word, {
            'last_reviewed': datetime.now().isoformat(),
            'interval': 1,
            'correct': 0,
            'incorrect': 0
        })
        if correct:
            entry['correct'] += 1
            entry['interval'] = min(entry['interval'] * 2, 30)  # max 30 days
        else:
            entry['incorrect'] += 1
            entry['interval'] = 1
        entry['last_reviewed'] = datetime.now().isoformat()
        self.save_progress()

    def get_due_words(self, language: str) -> List[str]:
        due = []
        now = datetime.now()
        for word, entry in self.progress.get(language, {}).items():
            last = datetime.fromisoformat(entry['last_reviewed'])
            interval = timedelta(days=entry['interval'])
            if now - last >= interval:
                due.append(word)
        return due

    def get_stats(self, language: str) -> Dict[str, int]:
        total = len(self.progress.get(language, {}))
        due = len(self.get_due_words(language))
        correct = sum(e['correct'] for e in self.progress.get(language, {}).values())
        incorrect = sum(e['incorrect'] for e in self.progress.get(language, {}).values())
        accuracy = int(100 * correct / (correct + incorrect)) if (correct + incorrect) > 0 else 0
        return {
            'total_learned': total,
            'due_for_review': due,
            'accuracy': accuracy
        } 