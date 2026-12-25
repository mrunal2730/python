def check_prime(No):
    if No <= 1 :
        print("Not Prime Number")
        return
    for i in range(2, int(No**0.5)+1):
        if No % i == 0 :
            print("Not Prime Number")
            return

    print("Prime Number")

def main():
    No = int (input())
    check_prime(No)


if __name__ == "__main__":
    main()