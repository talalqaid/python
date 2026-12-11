import urllib.request
import collections
import matplotlib.pyplot as plt
import string
from bs4 import BeautifulSoup


def main():
    getWords(scrapeWeb())
    #totalWords()
    #commonWords()
    countLetters()


def scrapeWeb():
    urllib.request.urlretrieve("https://learn.microsoft.com/en-us/dotnet/csharp/methods",
                               "text_file.txt")

    file = open("text_file.txt", "r")
    contents = file.read()
    soup = BeautifulSoup(contents, 'html.parser')
    file.close()

    return soup


def totalWords():
    file = open("text_file.txt", "r")
    text = file.read()
    file.close()

    # Remove punctuation from the text
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split the text into words using whitespace as a separator
    words = text.split()

    # Count the number of words in the list
    word_count = len(words)

    # Print the result
    print(f"The text file has {word_count} words.")


def getWords(soup):
    f = open("text_file.txt", "w")

    for data in soup.find_all("p"):
        allText = data.get_text(separator=" ", strip=True)
        f.write(allText + "\n")
    f.close()


def commonWords():
    with open("text_file.txt", 'r') as file:
        # file content read in as a string, string split
        # into a list of words
        words = file.read().lower().split()
        # Create a Counter object from the list of words
        word_count = collections.Counter(words)
        # Get the five most common words and their counts as a list of tuples
        most_common_words = word_count.most_common(5)

        # Extract the words and counts from the list of tuples
        labels, values = zip(*most_common_words)
        print(most_common_words)
        plt.title("Five most common words in the text file", fontweight='bold')
        plt.xlabel("Most Common Words", fontweight='bold')
        plt.ylabel("No Of occurrences", fontweight='bold')
        plt.bar(labels, values)
        plt.show()


def countLetters():
    letter_counts = {}

    with open("text_file.txt", "r") as file:

        for line in file:

            line = line.lower()

            for letter in line:

                if letter in string.ascii_lowercase:
                    letter_counts[letter] = letter_counts.get(letter, 0) + 1

    for letter, count in letter_counts.items():
        print(f"{letter}: {count}")


main()
