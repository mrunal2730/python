def SumNatural(num):
    total = 0
    for i in range(1, num + 1):
        total += i
    return total


def main():
    num = int(input())
    print(SumNatural(num))


if __name__ == "__main__":
    main()