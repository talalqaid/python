# Task 4B: Linear searches without list.index() or list.count().
def contains_value(values, target):
    for value in values:
        if value == target:
            return True
    return False

def appears_more_than_once(values, target):
    count = 0
    for value in values:
        if value == target:
            count += 1
            if count == 2:
                return True
    return False

def find_index(values, target):
    for i in range(len(values)):
        if values[i] == target:
            return i
    return -1

def is_first_element(values, target):
    if len(values) == 0:
        return False
    return values[0] == target

if __name__ == "__main__":
    values = [7, 2, 9, 2, 5]
    for target in [7, 9, 5, 2, 99]:
        print(f"Target: {target}")
        print("Contains:", contains_value(values, target))
        print("Repeated:", appears_more_than_once(values, target))
        print("First index:", find_index(values, target))
        print("First element:", is_first_element(values, target))
    print("Empty list:", contains_value([], 2), appears_more_than_once([], 2),
          find_index([], 2), is_first_element([], 2))
