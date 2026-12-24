def Factorial(num):
    if num < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result


def main():
    num = int(input())
    print(Factorial(num))


if __name__ == "__main__":
    main()