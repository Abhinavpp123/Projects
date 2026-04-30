# n=int(input("Enter the number of rows: "))
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for k in range(2*i+1):
#         print("*",end=" ")
#     print()

for i in range(1,100,5):
    print("")
    for j in range(i):
        print("*",end="")
for i in range(100,0,-5):
    print("")
    for j in range(i):
        print("*",end="")