def arithmetic_operations(a, b):
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    if b == 0:
        print("Division: Undefined (division by zero)")
    else:
        print("Division:", a / b)


def main():
    a = float(input())
    b = float(input())
    arithmetic_operations(a, b)


if __name__ == "__main__":
    main()