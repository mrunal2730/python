def is_palindrome(num):
    if num < 0:
        return False

    original = num
    reversed_num = 0

    while num > 0:
        reversed_num = reversed_num * 10 + (num % 10)
        num //= 10

    return original == reversed_num


def main():
    num = int(input())
    if is_palindrome(num):
        print("Palindrome")
    else:
        print("Not Palindrome")


if __name__ == "__main__":
    main()