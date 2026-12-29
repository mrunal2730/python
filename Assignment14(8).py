divisible_by_3_and_5 = lambda numbers: list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))

nums = [10, 15, 20, 30, 45, 50, 60]
print(divisible_by_3_and_5(nums))