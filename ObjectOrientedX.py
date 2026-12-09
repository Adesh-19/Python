
class Arithmetic:

    def Add(self,No1,No2):
        Ans = No1 + No2
        return Ans

    def Sub(self,No1,No2):
        Ans = No1 - No2 
        return Ans
    
Aobj = Arithmetic()


print("Enter the first number:")
Value1 = int(input())

print("Enter the second number:")
Value2 = int(input())

# Ret = Add(Aobj,Value1,Value2)
Ret = Aobj.Add(Value1,Value2)   
print("addition is:",Ret)

Ret = Aobj.Sub(Value1,Value2)   
print("substraction is:",Ret)