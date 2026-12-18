

def Factorial(No):
    fact = 1

    for i in range(1,No+1):
        fact = fact * i

    return fact 

def main():
    Val = int(input("Enter the Number:"))

    Ret = Factorial(Val)

    print(f"Factorial of {Val} is : {Ret}")


if __name__ == "__main__":
    main()