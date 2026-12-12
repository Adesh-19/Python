
class Demo:
    # class variable

    Value1 = 10
    Value2 = 20

    def __init__(self):
        self.No1 = 11
        self.No2 = 21

    # Instance Method
    def fun(self):
        print("Inside the instance method named as fun.")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)
    

    @classmethod
    def gun(cls):
        print("Inside the class method named as fun.")
        #print(Demo.No1)    Not Allowed
        #print(Demo.No2)    Not Allowed
        print(cls.Value1)
        print(cls.Value2)

    @staticmethod
    def sun():
        print("Inside the static method")

        print(Demo.Value1)
        print(Demo.Value2)


#Call With Object
dobj = Demo()
dobj.gun()
Demo.sun()