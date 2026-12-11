def find_max(numbers):
    max_value=numbers[0]
    for number in numbers:
        if number>max_value:
            max_value=number
    return max_value
result=find_max([3,2,6,4,8,2,1])
print(result)
