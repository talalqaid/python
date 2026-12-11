# Task 1A: Sum of even numbers
while True:
        n = int(input("Enter a positive even integer: "))
        if n > 0 and n % 2 == 0:
            break
total = 0
# n + 1 makes the upper value inclusive.
for number in range(2, n + 1, 2):
    total += number
print("Sum of even numbers:", total)
