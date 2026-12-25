def count_digits(num):
    num = abs(num)
    if num == 0:
        return 1

    count = 0
    while num > 0:
        count += 1
        num //= 10
    return count


def main():
    num = int(input())
    print(count_digits(num))


if __name__ == "__main__":
    main()