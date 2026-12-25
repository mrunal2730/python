def print_numbers_descending(num):
    if num <= 0:
        return

    print(" ".join(str(i) for i in range(num, 0, -1)))


def main():
    num = int(input())
    print_numbers_descending(num)


if __name__ == "__main__":
    main()