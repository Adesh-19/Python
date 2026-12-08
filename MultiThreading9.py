import time
import threading

def SumEven(No):    
    print("TID of SumEven thread is :",threading.get_ident()) 
    


def SumOdd(No):      
    print("TID of SumOdd thread is :",threading.get_ident()) 

    
 

def main():
    print("TID of main thread is :",threading.get_ident()) 

    Start_Time = time.perf_counter()

    t1 = threading.Thread(target=SumEven,args=(100000000,))
    t2 = threading.Thread(target=SumOdd,args=(100000000,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    
    End_Time = time.perf_counter()

    print(f"Time Required is : { End_Time - Start_Time:.5f} in Seconds.")

if __name__ == "__main__":
    main()