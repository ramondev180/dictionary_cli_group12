# Command-Line Dictionary Application

## Project Overview & Goals
A CLI-based multilingual dictionary and vocabulary learning tool. Simulates a language learning assistant, providing definitions, translations, pronunciations, and spaced repetition-based learning progress tracking.

## Requirements Specification
- Load word databases from CSV files (word, definition, pronunciation, language)
- Multi-language support (English, Spanish, French)
- Definition, pronunciation, and translation lookup
- Spell checking and suggestions
- Track learned words and review schedule (spaced repetition)
- CLI progress reports (words learned, due, accuracy, recommendations)
- Robust input validation and error handling
- Modular OOP design, Python 3.8+, standard library only
- Unit tests for all core modules

## User Guide
### How to Run
1. Place word and translation CSVs in the `data/` directory (see below for format).
2. Run the app:
   ```
   python main.py
   ```
3. Follow CLI prompts to look up words, translate, mark as learned, review, and view progress.

### CSV Format
- Word CSV: `word,definition,pronunciation,language`
- Translation CSV: `source,target`

### CLI Commands
- Lookup word definition
- Translate word
- Show pronunciation
- Mark word as learned
- Review due words
- Show progress report
- Exit

## Technical Documentation
### File Structure
- `main.py`: CLI entry point
- `dictionary.py`: Word database, lookup, pronunciation
- `spell_checker.py`: Spell checking and suggestions
- `translation.py`: Translation table logic
- `user_progress.py`: User progress and spaced repetition
- `spaced_repetition.py`: Scheduling logic
- `tests/`: Unit tests for all modules
- `README.md`: Documentation

### Class Structure
- `Word`: Represents a word entry
- `Dictionary`: Manages word database
- `TranslationTable`: Handles translation lookups
- `UserProgress`: Tracks learning and review

### Data Persistence
- User progress is stored in `user_progress.json` (auto-created)

## Development & Testing
- All modules use standard library only
- Run tests:
  ```
  python -m unittest discover tests
  ```

## Notes
- Add your own CSVs in the `data/` directory for more words/languages.
- The app is fully CLI-based; no GUI or web required. 