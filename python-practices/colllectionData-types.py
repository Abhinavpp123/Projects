# List
List1=["Onnion","Tomato","Carrot"]
print(List1)
print(len(List1))
print(List1[0])
List2=[10,20,30,40,50]
sum=List2[3]+List2[0]
print(sum)
List1[0]="cabbage"
List1.append("Cabbage")
List1.insert(0,"cabbage")
List1.remove("Tomato")
List1.clear()
del List1
print(List1)
for x in List1:
    print(x)

# Tuple      -cannot add or remove elemeents
Tuple1=("Onion","Tomato","Carrot")
print(len(Tuple1))
del Tuple1
Tuple2=(1,2,3,4)
Tuple3=Tuple1+Tuple2
print(Tuple1)
for x in Tuple1:
    print(x)


# Set    -Unordered and unindexed
set1={"Onion","Tomato","Carrot"}
set1.add("Cabbage")
set1.update(["Cabbage","Bananana","Chilli"])
set1.remove("Carrot") #error while discard if the content is not in the set
set1.discard("Tomato") #no error while discard if the content is not in the set
set2={1,2,3,4}
set3=set1.union(set2)
set1.clear()
del set1
print(set1)
for x in set1:
    print(x)
print("Tomato" in set1)
print(len(set1))

# Dictionary   -
# dict1 ={
#     "name"= "john"
#     "email"= "john@gmail.com"
#     "phone"= 1234567891
# }
# print(dict1)