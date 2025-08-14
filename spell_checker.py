"""
spell_checker.py
Module for spell checking and suggestions.
"""
import difflib
from typing import List

def suggest_corrections(word: str, word_list: List[str], n: int = 3) -> List[str]:
    """Suggest possible correct words using difflib.get_close_matches."""
    return difflib.get_close_matches(word, word_list, n=n)

# Optionally, implement Levenshtein distance for advanced suggestions

def levenshtein_distance(a: str, b: str) -> int:
    """Compute the Levenshtein distance between two strings."""
    if len(a) < len(b):
        return levenshtein_distance(b, a)
    if len(b) == 0:
        return len(a)
    previous_row = range(len(b) + 1)
    for i, c1 in enumerate(a):
        current_row = [i + 1]
        for j, c2 in enumerate(b):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1] 