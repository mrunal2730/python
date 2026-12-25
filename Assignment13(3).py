def is_perfect_number(num):
    if num <= 1:
        return False

    divisor_sum = 1
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            divisor_sum += i
            paired = num // i
            if paired != i:
                divisor_sum += paired

    return divisor_sum == num


def main():
    num = int(input())
    if is_perfect_number(num):
        print("Perfect Number")
    else:
        print("Not Perfect Number")


if __name__ == "__main__":
    main()