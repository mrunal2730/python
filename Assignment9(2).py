def ChkGreater(num1,num2):
    if num1>num2:
        print ("No1 is Greater.")
    elif num2>num1:
        print ("No2 is Greater.")
    else:
        print("Both numbers are Equal")

def main():
    num1 , num2 = map(int, input().split())
    ChkGreater(No1,No2)

if __name__ == "__main__":
    main()