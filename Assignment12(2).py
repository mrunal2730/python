def print_factors(num):
    num = abs(num)
    if num == 0:
        print("Undefined (infinite factors)")
        return

    factors = [str(i) for i in range(1, num + 1) if num % i == 0]
    print(" ".join(factors))


def main():
    num = int(input())
    print_factors(num)


if __name__ == "__main__":
    main()