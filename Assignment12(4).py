def print_numbers_ascending(num):
    if num <= 0:
        return

    print(" ".join(str(i) for i in range(1, num + 1)))


def main():
    num = int(input())
    print_numbers_ascending(num)


if __name__ == "__main__":
    main()