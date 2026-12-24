def PrintTable(num):
    for i in range(1, 11):
        print(num * i, end=" ")
    print()


def main():
    num = int(input())
    PrintTable(num)


if __name__ == "__main__":
    main()