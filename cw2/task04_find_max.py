# Task 4: Find a maximum without using max().
def find_max(values):
    # The task assumes a non-empty list.
    if not values:
        raise ValueError("The list must not be empty.")
    max_value = values[0]
    for value in values:
        if value > max_value:
            max_value = value
    return max_value

if __name__ == "__main__":
    result = find_max([7, 2, 9, 4, 5])
    print(result)
    print(find_max([-7, -2, -9]))
    print(find_max([4]))
    try:
        find_max([])
    except ValueError as error:
        print(error)
