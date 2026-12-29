from functools import reduce

max_element = lambda numbers: reduce(lambda a, b: a if a > b else b, numbers)

nums = [10, 45, 3, 99, 24]
print(max_element(nums))