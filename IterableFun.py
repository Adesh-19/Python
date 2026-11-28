
def Summation():
    Sum = 0
    for no in Marks:
        Sum = Sum + no
    
    return Sum
def main():
    Marks = [78,90,56,98,77] 
    
    Summation(Marks)
if __name__ == "__main__":
    main()
               