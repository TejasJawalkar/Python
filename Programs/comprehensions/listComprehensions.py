import os
os.system("cls")

#comprehensions
print("comprehensions")
#create a list of squares without comprehensions and with comprehensions
print("\n list of square without comprehensions")
lst1 = [1,2,3,5,32,21]
lst2=[]
for n in lst1:
  lst2.append(n*n)
print(lst2)

print("\n list of square without comprehensions")
lst1 = [1,2,3,5,32,21]
lst2=[n*n for n in lst1]
print(lst2)

print("\n list comprehensions")
print("[expression for item in iterable] to print square or do any normal operation")
lst1 = [1,2,3,5,32,21]
lst2=[n*n for n in lst1]
print(lst2)

print("\n[expression for item in iterable if condition] to print value greater than given condition")
lst1 = [1,2,3,5,32,21]
lst2=[n for n in lst1 if n >10 ]
print(lst2)

print("\n[value_if_condition_true if conditon else value_if_condition_false for item in iterable] to print value even or odd in given list")
lst1 = [1,2,3,5,32,21]
lst2=[str(n)+" Even" if n%2==0 else str(n)+" Odd" for n in lst1 ]
print(lst2)

print("\n[expression for item1 in iterable1 for item2 in iterable2]")
print("\nGenerate pairs list")
lst2=[(x,y) for x in [1,2] for y in [3,4]]
print(lst2)

print("\nFlatten a nested list")
matrix = [[1,2,3], [4,5,6], [7,8,9]]
result = [x for row in matrix for x in row]
print(result)
