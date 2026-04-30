principal=0
rate=0
time=0

while principal<=0:
    principal=float(input("Enter the pricipal amount: "))
    if principal<=0:
        print("Principal cant be zeo or less than zero")

while rate<=0:
    rate=float(input("Enter the interest rate: "))
    if rate<=0:
        print("Interst rate cant be zeo or less than zero")

while time<=0:
    time=float(input("Enter the time in years: "))
    if rate<=0:
        print("Time cant be zeo or less than zero")

total=principal*pow((1+(rate/100)),time)
print(total)