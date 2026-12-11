# Task 2: File processing, averages and percentages.
from pathlib import Path

FILENAME = Path(__file__).with_name("optometry.txt")

def process_records(filename):
    total_age = 0
    total_records = 0
    colour_counts = {}
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            fields = line.strip().split(",")
            if len(fields) != 2:
                continue
            colour, age_text = fields
            colour = colour.strip()
            try:
                age = int(age_text)
            except ValueError:
                continue
            if not colour or age < 0:
                continue
            # Only valid records contribute to the denominator.
            total_age += age
            total_records += 1
            colour_counts[colour] = colour_counts.get(colour, 0) + 1
    if total_records == 0:
        print("No valid records found.")
        return
    print(f"Average age: {total_age / total_records:.1f}")
    for colour, count in colour_counts.items():
        percentage = count / total_records * 100
        print(f"{colour}: {percentage:.1f}%")

if __name__ == "__main__":
    try:
        process_records(FILENAME)
    except FileNotFoundError:
        print("Optometry file not found.")
