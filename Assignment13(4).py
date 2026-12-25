def to_binary(num):
    if num == 0:
        return "0"

    sign = "-" if num < 0 else ""
    num = abs(num)
    bits = []

    while num > 0:
        bits.append(str(num % 2))
        num //= 2

    return sign + "".join(reversed(bits))


def main():
    num = int(input())
    print(to_binary(num))


if __name__ == "__main__":
    main()