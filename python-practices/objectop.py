# class Cars:
#     def __init__(self,name,price,colour):
#         self.name=name
#         self.price=price
#         self.colour=colour

#     def start(self):
#         print(self.name + " Engine started")

# car1=Cars("Swift",10000,"Red")
# car2=Cars("Innova",100034,"Grey")

# # del car1.colour

# print(car1.name,car1.price,car1.colour)
# # print(car2.name,car2.price,car2.colour)

# car1.start()
# car2.start()

# Inheritance
class person:   # parentclass
    def __init__(self,name,contact):
        self.name=name
        self.contact=contact
    def address(self):
        print(self.name,self.contact)

class Docter(person):
    pass

class Patient(person):
    pass

Docter1=Docter("john",12345)
Patient1 =Patient("Arun",34567)

Docter1.address()
Patient1.address()
