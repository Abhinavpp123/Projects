operator=input("Enter an operator(+ - / *): ")
n1=float(input("Enter 1st number: "))
n2=float(input("Enter 2st number: "))

if operator =='+':
    print(n1+n2)
elif operator =='-':
    print(n1-n2)
elif operator =='*':
    print(n1*n2)
elif operator =='/':
    print(n1/n2)
else:
    print(f"{operator} is not valid")