
def Calculation(No1,No2):
    Multi = No1 * No2
    Div = No1 / No2

    return Multi,Div


def main():
    Value1 = int(input("Enter First Number:"))
    Value2 = int(input("Enter Second Number:"))
    
    Ret1,Ret2 = Calculation(Value1,Value2)

    print("Multiplication is:",Ret1)
    print("Multiplication is:",Ret2)


if __name__ == "__main__":
    main()