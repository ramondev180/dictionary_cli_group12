"""
main.py
Main CLI entry point for the dictionary application.
"""
import sys
import os
from dictionary import Dictionary
from spell_checker import suggest_corrections
from translation import TranslationTable
from user_progress import UserProgress

SUPPORTED_LANGUAGES = ['English', 'Spanish', 'French']

def print_menu():
    print("\nDictionary CLI - Menu:")
    print("1. Lookup word definition")
    print("2. Translate word")
    print("3. Show pronunciation")
    print("4. Mark word as learned")
    print("5. Review due words")
    print("6. Show progress report")
    print("7. Exit")

def main():
    dictionary = Dictionary()
    translation = TranslationTable()
    progress = UserProgress()
    # Load word and translation data (example CSVs)
    for lang in SUPPORTED_LANGUAGES:
        csv_path = f"data/{lang.lower()}_words.csv"
        if os.path.exists(csv_path):
            dictionary.load_from_csv(csv_path)
    # Example translation table loading
    translation_csv = "data/english_spanish.csv"
    if os.path.exists(translation_csv):
        translation.load_from_csv(translation_csv, 'English', 'Spanish', bidirectional=True)
    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()
        if choice == '1':
            lang = input(f"Language ({', '.join(SUPPORTED_LANGUAGES)}): ").strip()
            word = input("Word to look up: ").strip()
            w = dictionary.lookup(word, lang)
            if w:
                print(f"Definition: {w.definition}\nPronunciation: {w.pronunciation}")
            else:
                print("Word not found.")
                suggestions = suggest_corrections(word, [w.word for w in dictionary.words.get(lang, [])])
                if suggestions:
                    print("Did you mean:", ', '.join(suggestions))
        elif choice == '2':
            src = input("Source language: ").strip()
            tgt = input("Target language: ").strip()
            word = input("Word to translate: ").strip()
            result = translation.translate(word, src, tgt)
            if result:
                print(f"Translation: {result}")
            else:
                print("Translation not found.")
        elif choice == '3':
            lang = input(f"Language ({', '.join(SUPPORTED_LANGUAGES)}): ").strip()
            word = input("Word: ").strip()
            pron = dictionary.get_pronunciation(word, lang)
            if pron:
                print(f"Pronunciation: {pron}")
            else:
                print("Word not found.")
        elif choice == '4':
            lang = input(f"Language ({', '.join(SUPPORTED_LANGUAGES)}): ").strip()
            word = input("Word to mark as learned: ").strip()
            progress.mark_learned(word, lang)
            print(f"Marked '{word}' as learned in {lang}.")
        elif choice == '5':
            lang = input(f"Language ({', '.join(SUPPORTED_LANGUAGES)}): ").strip()
            due = progress.get_due_words(lang)
            if due:
                print("Words due for review:", ', '.join(due))
            else:
                print("No words due for review.")
        elif choice == '6':
            lang = input(f"Language ({', '.join(SUPPORTED_LANGUAGES)}): ").strip()
            stats = progress.get_stats(lang)
            print(f"Total learned: {stats['total_learned']}")
            print(f"Due for review: {stats['due_for_review']}")
            print(f"Accuracy: {stats['accuracy']}%")
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main() 