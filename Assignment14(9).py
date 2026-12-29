from functools import reduce

product_all = lambda numbers: reduce(lambda a, b: a * b, numbers)

nums = [1, 2, 3, 4, 5]
print(product_all(nums))