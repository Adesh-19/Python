import time
import threading

def SumEven(No):     #2+4+6+8
    Sum = 0

    for i in range(2,No,2):
        Sum = Sum + i

    print("Summasion of even is:",Sum)


def SumOdd(No):      #1+3+5+7+9
    Sum = 0

    for i in range(1,No,2):
        Sum = Sum + i

    print("Summasion of odd is:",Sum)
 

def main():
    Start_Time = time.perf_counter()
    SumEven(1000000)
    SumOdd(1000000)
    End_Time = time.perf_counter()

    print(f"Time Required is : { End_Time - Start_Time:.5f} in Seconds.")

if __name__ == "__main__":
    main()