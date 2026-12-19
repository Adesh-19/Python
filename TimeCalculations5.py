

import time

def Factorial(No):
    fact = 1

    for i in range(1,No+1):
        fact = fact * i

    return fact 

def main():
    Val = int(input("Enter the Number:"))
    
    Start_Time = time.perf_counter()
    Ret = Factorial(Val)
    End_Time = time.perf_counter()

    print(f"Factorial of {Val} is : {Ret}")
    print(f"Time required is {End_Time - Start_Time:.5f} in seconds.")
    
if __name__ == "__main__":
    main()