# Task 5B: Unique words and letter tally.
from pathlib import Path

FILENAME = Path(__file__).with_name("words.txt")

def unique_word_finder(filename):
    # A set removes duplicates; normalise case first.
    words = set()
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            word = line.strip().lower()
            if word:
                words.add(word)
    return words

def letter_tally(words, letter):
    letter = letter.lower()
    if len(letter) != 1:
        raise ValueError("Enter exactly one letter.")
    count = 0
    for word in words:
        for character in word.lower():
            if character == letter:
                count += 1
    return count

if __name__ == "__main__":
    words = unique_word_finder(FILENAME)
    print("Unique words:", sorted(words))
    print("Number of unique words:", len(words))
    while True:
        letter = input("Enter a letter to count: ").strip()
        if len(letter) == 1 and letter.isalpha():
            break
        print("Enter exactly one letter.")
    print(f"Occurrences of {letter}: {letter_tally(words, letter)}")
