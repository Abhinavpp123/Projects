weight=float(input("Enter the weight: "))
unit=input("Enter the unit(K or L): ")

if unit=='K':
    result=weight*2.205
    print(f"{result} lbs")
elif unit=='L':
    result=weight/2.205
    print(f"{result} Kg")
else:
     print(f"{unit} unrecognizable unit")