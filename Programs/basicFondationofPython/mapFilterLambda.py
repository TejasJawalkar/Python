import os
from functools import reduce 
os.system("cls")

print("map(), filter(), lamba\n")
print("map()")

print("\n print square of every number from list")
numbers= [2,10,22,11,9,18]
def squareofnum(num):
  return num**2
result= list(map(squareofnum,numbers))
print(result)

print("\n print palindrome of every number from list")
numbers= [321,111,212,121,191,182]
def palindrome(num):
  num = str(num)
  if num == num[::-1]:
    return (num,True)
  else:
    return (num,False)  
result= dict(map(palindrome,numbers))
print(result)

print("\n mulitple iterable in map()")
def add(a,b):
  return a+b

num1= [1,3,5,7]
num2= [2,4,6,8]
result= list(map(add,num1,num2))
print(result)

print("\n filter()")

print("\nprint even number from tuple")
def evennumber(data):
  return data%2==0
numbers= [321,111,212,121,191,182]
result = list(filter(evennumber,numbers))
print(result)

print("\nprint count green light from tuple")
signals= ["Green","Red","green","GReen","REd"]
def signallight(signal):
  return signal =="Green"
result = list(filter(signallight,signals))
print(result," ",len(result))

print("\n find greater than 10 from list")
values = [21,11,7,42,3,7,12.3,10.5]
def greaterval(num):
  return num > 10

result = list(filter(greaterval,values))
print(result)

print("\nlambda function")
print("\nlamda with single argument, square of number with map()")
numbers= [2,10,22,11,9,18]
squares= list(map(lambda a: a*a,  numbers))
print(squares)

print("\nlamda with multiple argument, addition of number")
add = lambda a,b:a+b
print(add(10,20))
print(add(20,40))

print("\nlamda with condition")
find = lambda x: "Even" if x % 2==0 else "Odd"
print(find(12))


print("\nlambda with filter(), print all odd number")
values = [21,11,7,42,3,7,12.3,10.5]
result = list(filter(lambda x:x%2!=0 , values))
print(result)

print("\nreduce()")
print("\naddition of all number using lambda and reduce()")
values = [21,11,7,42,3,7,12.3,10.5]
result= reduce(lambda x,y:x+y, values)
print(result)


print("\nsorted()")
print("\nsort in ascending order using sorted()")
values = [21,11,7,42,3,7,12.3,10.5]
result= sorted(values)
print(result)

print("\nsort in descending order using sorted()")
values = [21,11,7,42,3,7,12.3,10.5]
result= sorted(values, reverse=True)
print(result)

print("sort in descending order by length")
values = ["121","11","7","142","3212","11117","12.3","101.5"]
result= sorted(values,key=len, reverse=True)
print(result)
