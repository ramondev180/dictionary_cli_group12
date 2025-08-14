"""
dictionary.py
Module for word database, definition lookup, and pronunciation.
"""
import csv
import os
from typing import List, Dict, Optional

class Word:
    """Represents a word entry in the dictionary."""
    def __init__(self, word: str, definition: str, pronunciation: str, language: str):
        self.word = word
        self.definition = definition
        self.pronunciation = pronunciation
        self.language = language

class Dictionary:
    """Manages a collection of words and provides lookup functionality."""
    def __init__(self):
        self.words: Dict[str, List[Word]] = {}

    def load_from_csv(self, filepath: str):
        """Load words from a CSV file. CSV must have: word, definition, pronunciation, language."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"CSV file not found: {filepath}")
        with open(filepath, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Skip rows with missing, None, or whitespace-only fields
                if (not row['word'] or not row['definition'] or not row['pronunciation'] or not row['language'] or
                    row['word'].strip() == '' or row['definition'].strip() == '' or row['pronunciation'].strip() == '' or row['language'].strip() == ''):
                    continue
                word = Word(
                    word=row['word'].strip(),
                    definition=row['definition'].strip(),
                    pronunciation=row['pronunciation'].strip(),
                    language=row['language'].strip()
                )
                self.words.setdefault(word.language, []).append(word)

    def lookup(self, word: str, language: str) -> Optional[Word]:
        """Find a word in the dictionary for a given language."""
        for w in self.words.get(language, []):
            if w.word.lower() == word.lower():
                return w
        return None

    def get_pronunciation(self, word: str, language: str) -> Optional[str]:
        """Get pronunciation for a word in a given language."""
        w = self.lookup(word, language)
        return w.pronunciation if w else None 