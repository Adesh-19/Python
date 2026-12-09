
class Arithmetic:

    
    def __init__(self,A,B):
        self.No1 = A
        self.No2 = B
 
    def Add(self):
        Ans = self.No1 + self.No2
        return Ans

    def Sub(self):
        Ans = self.No1 - self.No2 
        return Ans
    



print("Enter the first number:")
Value1 = int(input())

print("Enter the second number:")
Value2 = int(input())

Aobj = Arithmetic(Value1,Value2)

Ret = Aobj.Add()   
print("addition is:",Ret)

Ret = Aobj.Sub()   
print("substraction is:",Ret)