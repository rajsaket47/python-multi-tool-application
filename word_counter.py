import re
from collections import Counter
from pathlib import Path
from datetime import datetime


# Report file
REPORT_FILE = Path(__file__).with_name("word_counter_report.txt")


# Analyze text
def analyze_text(text):

    words = re.findall(r"\b[\w']+\b", text)
    sentences = re.findall(r"[.!?]+", text)

    characters = len(text)
    characters_without_spaces = len(
        text.replace(" ", "").replace("\n", "").replace("\t", "")
    )

    vowels = sum(1 for char in text.lower() if char in "aeiou")

    consonants = sum(
        1 for char in text.lower()
        if char.isalpha() and char not in "aeiou"
    )

    word_count = len(words)

    if word_count > 0:
        longest_word = max(words, key=len)
        shortest_word = min(words, key=len)

        frequency = Counter(word.lower() for word in words)
        most_common = frequency.most_common(1)[0]
    else:
        longest_word = "N/A"
        shortest_word = "N/A"
        frequency = Counter()
        most_common = ("N/A", 0)

    return {
        "words": word_count,
        "characters": characters,
        "characters_without_spaces": characters_without_spaces,
        "sentences": len(sentences),
        "vowels": vowels,
        "consonants": consonants,
        "longest_word": longest_word,
        "shortest_word": shortest_word,
        "frequency": frequency,
        "most_common": most_common
    }


# Display analysis
def display_result(result):

    print("\n" + "=" * 45)
    print("           TEXT ANALYSIS REPORT")
    print("=" * 45)

    print("Total Words:", result["words"])
    print("Total Characters:", result["characters"])
    print("Characters Without Spaces:",
          result["characters_without_spaces"])
    print("Total Sentences:", result["sentences"])
    print("Total Vowels:", result["vowels"])
    print("Total Consonants:", result["consonants"])
    print("Longest Word:", result["longest_word"])
    print("Shortest Word:", result["shortest_word"])

    print("Most Repeated Word:",
          result["most_common"][0],
          "-", result["most_common"][1], "times")

    print("\nWORD FREQUENCY")
    print("-" * 30)

    if result["frequency"]:
        for word, count in result["frequency"].most_common():
            print(f"{word}: {count}")
    else:
        print("No words found.")

    print("=" * 45)


# Save report
def save_report(text, result):

    with open(REPORT_FILE, "a", encoding="utf-8") as file:

        file.write("\n" + "=" * 45 + "\n")
        file.write("WORD COUNTER REPORT\n")
        file.write("Date: " + datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S") + "\n")
        file.write("=" * 45 + "\n")

        file.write("\nOriginal Text:\n")
        file.write(text + "\n")

        file.write("\nTotal Words: " + str(result["words"]))
        file.write("\nTotal Characters: " + str(result["characters"]))
        file.write("\nCharacters Without Spaces: " +
                   str(result["characters_without_spaces"]))
        file.write("\nTotal Sentences: " + str(result["sentences"]))
        file.write("\nTotal Vowels: " + str(result["vowels"]))
        file.write("\nTotal Consonants: " + str(result["consonants"]))
        file.write("\nLongest Word: " + result["longest_word"])
        file.write("\nShortest Word: " + result["shortest_word"])

        file.write("\n\nWord Frequency:\n")

        for word, count in result["frequency"].most_common():
            file.write(f"{word}: {count}\n")

        file.write("\n")


# Main menu
def main():

    while True:

        print("\n" + "=" * 45)
        print("             WORD COUNTER")
        print("=" * 45)

        print("1. Analyze Text")
        print("2. Exit")

        choice = input("\nEnter your choice (1-2): ").strip()

        if choice == "1":

            print("\nEnter your text below.")
            print("Press ENTER on an empty line to finish:\n")

            lines = []

            while True:
                line = input()

                if line == "":
                    break

                lines.append(line)

            text = "\n".join(lines)

            if not text.strip():
                print("\nError: Please enter some text.")
                continue

            result = analyze_text(text)

            display_result(result)

            save_choice = input(
                "\nDo you want to save this report? (yes/no): "
            ).strip().lower()

            if save_choice in ("yes", "y"):
                save_report(text, result)
                print("\nReport saved successfully!")

        elif choice == "2":

            print("\nThank you for using Word Counter!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter 1 or 2.")


# Program starts here
if __name__ == "__main__":
    main()