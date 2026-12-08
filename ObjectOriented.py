
class Arithmetic:

    def Add(No1,No2):
        Ans = No1 + No2
        return Ans

    def Sub(No1,No2):
        Ans = No1 - No2 
        return Ans
    
Aobj = Arithmetic()


print("Enter the first number:")
Value1 = int(input())

print("Enter the second number:")
Value2 = int(input())

#Ret = Add(Aobj,Value1,Value2)
Ret = Aobj.Add(Value1,Value2)    #Error / Issue
print("addition is:",Ret)

Ret = Aobj.Sub(Value1,Value2)    #Error / Issue
print("substraction is:",Ret)