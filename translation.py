"""
translation.py
Module for translation between supported language pairs.
"""
import csv
import os
from typing import Dict, Tuple, Optional

class TranslationTable:
    """Handles translation lookups between language pairs."""
    def __init__(self):
        self.translations: Dict[Tuple[str, str], Dict[str, str]] = {}

    def load_from_csv(self, filepath: str, source_lang: str, target_lang: str, bidirectional: bool = True):
        """Load translation pairs from a CSV file with columns: source, target. Optionally load both directions."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"CSV file not found: {filepath}")
        with open(filepath, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                self.translations.setdefault((source_lang, target_lang), {})[row['source']] = row['target']
                if bidirectional:
                    self.translations.setdefault((target_lang, source_lang), {})[row['target']] = row['source']

    def translate(self, word: str, source_lang: str, target_lang: str) -> Optional[str]:
        """Translate a word from source_lang to target_lang."""
        return self.translations.get((source_lang, target_lang), {}).get(word) 