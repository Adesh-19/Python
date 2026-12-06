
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
    SumEven(1000000)
    SumOdd(1000000)


if __name__ == "__main__":
    main()