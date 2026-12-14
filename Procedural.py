
def Add(No1,No2):
    Ans = No1 + No2
    return Ans

def Sub(No1,No2):
    Ans = No1 - No2 
    return Ans

print("Enter the first number:")
Value1 = int(input())

print("Enter the second number:")
Value2 = int(input())

Ret = Add(Value1,Value2)
print("addition is:",Ret)

Ret = Sub(Value1,Value2)
print("substraction is:",Ret)

