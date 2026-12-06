
import threading

def Display(No1,No2,No3):           #def Display(*No)
    print(f"Inside display {No1,No2,No3}",threading.get_ident())
 

def main():
    print("Inside min......",threading.get_ident())
    
    tobj = threading.Thread(target=Display,args=(11,21,51,))

    tobj.start()    

if __name__ == "__main__":
    main()