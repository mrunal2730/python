from functools import reduce

min_element = lambda numbers: reduce(lambda a, b: a if a < b else b, numbers)

nums = [10, 45, 3, 99, 24]
print(min_element(nums))
