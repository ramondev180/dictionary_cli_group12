"""
spaced_repetition.py
Module for spaced repetition scheduling logic.
"""
from datetime import datetime, timedelta
from typing import Dict

def next_review_date(last_reviewed: str, interval: int) -> datetime:
    """Calculate the next review date based on last reviewed date and interval (in days)."""
    last = datetime.fromisoformat(last_reviewed)
    return last + timedelta(days=interval)

# This module can be expanded for more advanced algorithms. 