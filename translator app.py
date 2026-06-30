from deep_translator import GoogleTranslator
from datetime import datetime

history = []


def translate_text():
    print("\n--- Translate Text ---")

    source = input("Source Language Code (en, hi, te, fr, es): ")
    target = input("Target Language Code (en, hi, te, fr, es): ")

    text = input("Enter Text: ")

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        print("\nOriginal Text:")
        print(text)

        print("\nTranslated Text:")
        print(translated)

        record = {
            "time": str(datetime.now()),
            "source": source,
            "target": target,
            "original": text,
            "translated": translated
        }

        history.append(record)

    except Exception as e:
        print("Error:", e)


def view_history():

    if len(history) == 0:
        print("\nNo history available.")
        return

    print("\n========== HISTORY ==========")

    for i, item in enumerate(history, start=1):

        print(f"\nTranslation #{i}")
        print("Time:", item["time"])
        print("From:", item["source"])
        print("To:", item["target"])
        print("Original:", item["original"])
        print("Translated:", item["translated"])

    print("\n=============================")


def save_history():

    if len(history) == 0:
        print("No history to save.")
        return

    filename = "translation_history.txt"

    with open(filename, "w", encoding="utf-8") as file:

        for i, item in enumerate(history, start=1):

            file.write("\n")
            file.write("=" * 50 + "\n")
            file.write(f"Translation #{i}\n")
            file.write(f"Time: {item['time']}\n")
            file.write(f"Source: {item['source']}\n")
            file.write(f"Target: {item['target']}\n")
            file.write(f"Original: {item['original']}\n")
            file.write(f"Translated: {item['translated']}\n")

    print("History saved to translation_history.txt")


def language_list():

    print("\nSupported Languages")

    print("-" * 30)

    print("en : English")
    print("hi : Hindi")
    print("te : Telugu")
    print("ta : Tamil")
    print("kn : Kannada")
    print("ml : Malayalam")
    print("fr : French")
    print("es : Spanish")
    print("de : German")
    print("it : Italian")
    print("ja : Japanese")
    print("ko : Korean")
    print("ru : Russian")
    print("ar : Arabic")
    print("zh-CN : Chinese")

    print("-" * 30)


def translate_file():

    filename = input("Enter text file name: ")

    try:

        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        source = input("Source Language: ")
        target = input("Target Language: ")

        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(content)

        output_file = "translated_output.txt"

        with open(output_file, "w", encoding="utf-8") as file:
            file.write(translated)

        print("\nTranslated file saved as:")
        print(output_file)

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)


def statistics():

    if len(history) == 0:
        print("No translations performed.")
        return

    total = len(history)

    print("\n===== STATISTICS =====")
    print("Total Translations:", total)

    chars = 0

    for item in history:
        chars += len(item["original"])

    print("Total Characters Translated:", chars)


def menu():

    while True:

        print("\n")
        print("=" * 50)
        print("      AI TRANSLATOR APPLICATION")
        print("=" * 50)

        print("1. Translate Text")
        print("2. View History")
        print("3. Save History")
        print("4. Supported Languages")
        print("5. Translate Text File")
        print("6. Statistics")
        print("7. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            translate_text()

        elif choice == "2":
            view_history()

        elif choice == "3":
            save_history()

        elif choice == "4":
            language_list()

        elif choice == "5":
            translate_file()

        elif choice == "6":
            statistics()

        elif choice == "7":
            print("\nThank You For Using Translator App")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()