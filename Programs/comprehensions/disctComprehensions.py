import os
os.system("cls")

print("\nDictionary comprehensions")
print("\n{key:value for item in iterable}")
print("print square dictionary of number ")
lst1 = [2,3,5,32,21]
dict1 = {x:x**2 for x in lst1}
print(dict1)

print("\n{key:value for key, value in iterable}")
dict1= {
  "john":60,
  "Alex": 45,
  "Sam": 90,
  "Peter": 55
}
result = {name:mark for name,mark in dict1.items()}
print(result)

print("\n{key:value for item in iterable if condition}")
print("get list of student who scored more than or equal 60")
dict1= {
  "john":60,
  "Alex": 45,
  "Sam": 90,
  "Peter": 55
}
result = {name:mark for name,mark in dict1.items() if mark>=60}
print(result)

print("\n{key: value_if_true if condition else value_if_false for item in iterable}")
marks = [35, 75, 90, 25, 60]
result = { x: "Pass" if x >= 40 else "Fail" for x in marks }
print(result)