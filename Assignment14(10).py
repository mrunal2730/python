count_even = lambda numbers: len(list(filter(lambda x: x % 2 == 0, numbers)))

nums = [1, 2, 3, 4, 5, 6, 8]
print(count_even(nums))