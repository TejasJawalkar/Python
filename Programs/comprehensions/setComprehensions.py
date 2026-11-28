import os
os.system("cls")

print("\nset comprehensions")
print("\n{expression for item in set/string }")
print("\ncreate a set of number")
num = [1,2,4,5,10,10]
new_set= {x for x in num}
print(new_set)
print(type(new_set))

print("\ncreate a set of unique character")
str_val = "programming"
new_set = {x for x in str_val}
print("original string: ",str_val," unique value from string with set ", new_set)

print("\nNew_set = {expression for item in iterable if_condtion}")
print("\ncreate a set of evern numbers")
num = [1,2,4,5,10,10,22,88,77,91]
new_set= {x for x in num if x%2 == 0}
print(new_set)

print("\n{value_if_true if condition else value_if_false for item in iterable}")
lst1 = [1,21,2,3,5,32,21]
lst2={str(n)+" Even" if n%2==0 else str(n)+" Odd" for n in lst1 }
print(lst2)