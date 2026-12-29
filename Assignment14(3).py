odd_numbers = lambda numbers: list(filter(lambda x: x % 2 != 0, numbers))

nums = [1, 2, 3, 4, 5, 6]
print(odd_numbers(nums))