# Task 1B: Count and average numbers divisible by 3.
total = 0
count = 0
for i in range(5):
    while True:
            number = int(input(f"Enter positive integer {i + 1}: "))
            if number > 0:
                break

    if number % 3 == 0:
        total += number
        count += 1

print("Count divisible by 3:", count)
if count > 0:
    print("Average:", total / count)
else:
    print("No numbers are divisible by 3.")
