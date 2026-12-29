long_strings = lambda strings: list(filter(lambda s: len(s) > 5, strings))

words = ["cat", "elephant", "dog", "python", "hi", "programming"]
print(long_strings(words))