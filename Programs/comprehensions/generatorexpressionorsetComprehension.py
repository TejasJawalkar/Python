import os
os.system("cls")

print("\nGenerator expressions")
numbers= (x for x in range(1,11))
print(numbers)

print("\n(expression for item in iterable if condition)")
numbers= (x for x in range(1,11) if x%2 ==0)
print(numbers)

print("\nTuple comprehensions")
numbers= tuple(x for x in range(1,11))
print(numbers)

print("\n(expression for item in iterable if condition)")
numbers= tuple(x for x in range(1,11) if x%2 ==0)
print(numbers)