from functools import reduce

total_sum = lambda numbers: reduce(lambda a, b: a + b, numbers)

nums = [1, 2, 3, 4, 5]
print(total_sum(nums))