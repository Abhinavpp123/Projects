# r="50"
# v=int(r)
# print(v)
# t=68.90
# p=int(t)
# print(p)
# name="Alice"
# age=34
# score=79
# message1="MY NAME IS "+ name+" , I am "+ str(age)+ " years old , and my score is "+ str(score)
# print(message1)
# name="Alice"
# age=34
# score=79
# message1=f"My name is {name}, I am {age} years old , and my score is {score}"
# print(message1)
# name="Ram"
# age=24
# print("My name is {}, I am {} years old .".format(name,age))
# student_name="Arjun"
# age=56
# message_template="Hello, I am {s_name}.I am {a} years old"
# m=message_template.format(s_name=student_name,a=age)
# print(m)
# text="hello world"
# print(text.capitalize())
# print(text.lower())
# print(text.upper())
# print(text.swapcase())
# print(len(text))
# print(text.startswith("he"))
# print(text.endswith("ld"))
# print(text.count("l"))
# print(text.find("o"))
# print(text.split())
# print("234".isnumeric())
# students=["Afnan","Amritha","Aravind"]

# students[0]="Samplu"
# students.insert(2,"meera")
# print(students)
# fruits=["apple",'banana',"cherry","date","elderberry","fig"]
# print(fruits)
# print(fruits[:3])
# print(fruits[:-3])
# num=[1,5,34,56,90]
# num.sort()
# print(num)
# num.sort(reverse=True)
# print(num)

# def area_of_circle(radius):
#     A=3.14*radius*radius
#     return radius,A
# radius,A=area_of_circle(2)
# print("Area of the circle: ",A)
# print("Radius : ",radius)

# add=lambda num:num+10
# print("Sum: ",add(5))

# product= lambda num1,num2:num1*num2
# print("Product: ",product(2,3))

# area_of_circle=lambda radius:3.14*radius*radius
# print("Area: ",area_of_circle(2))

# iseven= lambda num: "True" if num % 2==0 else "False"
# print(iseven(4))
# print(iseven(3))

# num1=int(input("Enter a number: "))
# num2=int(input("Enter another number: "))
# op=input("Enter a operator + - * /: ")

# if op=="+":
#     print("ans: ",num1+num2)
# elif op=="-":
#     print("ans: ",num1-num2)
# elif op=="*":
#     print("ans: ",num1*num2)
# elif op=="/":
#     print("ans: ",num1/num2)
# else :
#     print("ans: invalid operation" )

# def factorial(n):

# orders=[1200,2000,5000,9900]
# for order in orders:
#     tax=order*10/100
#     print(f"Order amount: {order}, tax: {tax}")

# NAME="UPCODE"
# for i in NAME:
#     print(i)

# f=range(5,100,5)
# for i in f:
#     print(i)

num=0
print("Even numbers: ")
while num<=20:
    print("    ",num)
    num=num+2 