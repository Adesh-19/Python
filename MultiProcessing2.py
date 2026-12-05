import time
import multiprocessing
import os

def SumEven(No):   
    print(f"PID of SumEven:{os.getpid()} PPID of SumEven: {os.getppid()}")  
    Sum = 0

    for i in range(2,No,2):
        Sum = Sum + i

    print("Summasion of even is:",Sum)


def SumOdd(No):      
    print(f"PID of SumOdd:{os.getpid()} PPID of SumOdd: {os.getppid()}")  

    Sum = 0

    for i in range(1,No,2):
        Sum = Sum + i

    print("Summasion of odd is:",Sum)
 

def main():
    print(f"PID of main:{os.getpid()} PPID of main: {os.getppid()}")  

    Start_Time = time.perf_counter()

    t1 = multiprocessing.Process(target=SumEven,args=(100000000,))
    t2 = multiprocessing.Process(target=SumOdd,args=(100000000,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    
    End_Time = time.perf_counter()

    print(f"Time Required is : { End_Time - Start_Time:.5f} in Seconds.")

if __name__ == "__main__":
    main()

    