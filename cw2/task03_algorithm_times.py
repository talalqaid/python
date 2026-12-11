# Task 3: Find the first positive integer where A2 is faster.
def T1(n):
    return 0.0045 * n ** 3

def T2(n):
    return 0.36 * n ** 2 + 0.15 * n

def find_crossover():
    n = 1
    # Keep searching while A2 is slower or equally fast.
    while T2(n) >= T1(n):
        n += 1
    return n

if __name__ == "__main__":
    n = find_crossover()
    print("Smallest n:", n)
    print(f"T1: {T1(n):.4f} seconds")
    print(f"T2: {T2(n):.4f} seconds")
