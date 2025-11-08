class A:
    def __init__(self,a):
        self.a = a
    def __lt__(self,other):
        if self.a < other.a:
            return "Ob1 is Less Than Ob2"
        else:
            return "Ob2 is less than Ob1"
    def __eq__(self,other):
        if self.a == other.a:
            return "Ob1 is equal to Ob2"
        else:
            return "Ob2 not equal to Ob1"
ob1 = A(99)
ob2 = A(87)
print("Passed values", ob1.a,ob2.a)
print(ob1 < ob2)
ob3 = A(45)
ob4 = A(4)
print("Passed values", ob3.a,ob4.a)
print(ob3==ob4)