class Student:
    def __init__(self,roll,name,course):
        self.roll=roll
        self.name=name
        self.course=course
class Students(Student):
    def __init__(self,roll,name,course,age,grade):
        super().__init__(roll,name,course)
        self.age=age
        self.grade=grade

    def display(self):
        print(f"Name:{self.name}")
        print(f"Roll:{self.roll}")
        print(f"Course:{self.course}")
        print(f"Age:{self.age}")


s1=Students(1,"Afnan","CS",20,"A")

s1.display()


# class Bankaccount:
#     def __init__(self,name,balance):
#         self.name=name
#         self.balance=balance
#     def deposit(self,amt):
#         self.balance+=amt
#     def withdraw(self,amt)