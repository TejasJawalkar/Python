import os 
os.system("cls")

print("function and recursion \n")
print("function\n")

print("code without function\nsum of number \n")
a= 10 
b= 20
print(a+b)
print("\n")
a= 40 
b= 20
print(a+b)
print("\n")

print("code with function\nsum of number \n")
def calu_sum(a,b):
  print (a+b)
calu_sum(10,20)
calu_sum(20,40)

print("\ndifferent ways to create a function\n")
def func_noinputnoreturn():
  print("No input, no return value\n")
func_noinputnoreturn()

def func_noinputwithreturn():
  return "No input, with return value"
print(func_noinputwithreturn(),"\n")

def func_inputwithnoreturn(str_val):
  print(str_val,"\n")
func_inputwithnoreturn("No input, with return value")

def func_inputwithreturn(str_val1):
  return str_val1
print(func_inputwithnoreturn("with input, with return value"))
print('\n')

#default parameter
print("\n Default parameter")
print("\n Default parameter with argument error\n")
def defaultparamwithout(name):
  print(name)
  return name
defaultparamwithout("tejas")
  
print("\nDefault parameter without argument error\n")
def defaultparamwithout(name="argument passed"):
  print(name,"\n")
  return name
defaultparamwithout("argument 1 passed")
defaultparamwithout()

#Exercise
#print the legth of a list. (list is the parameter)
def countlistitem(lst:list):
  return len(lst)
print(countlistitem([1,"a","A",10,12.2]),"\n")

#print the element of a list in single line. (list is a parameter)
def listitemsingle(lst:list):
  for item in lst:
    print(item,"->", type(item),end=" ")
listitemsingle([True,1,"a","A",10,12.2,False])
print("\n")

#print to find the factorial of no (no is parameter)
def fact(fno =5):
  fact = 1;
  for i in range(1,fno+1):
    fact = fact*i
    print(fact,end=",")
fact(int(input("Enter no to find factorial\t")))
print("\n")

#convert usd to inr
def inr_convert(usd= 5):
  inr = usd * 93
  print(usd,"$ in INR =", inr)
inr_convert(int(input("Enter dollar\t")))

#print no is odd or even
def checkoddeven(no):
  if(no%2==0):
    print(no,"is Even")
  else:
    print(no,"is Odd")
checkoddeven(int(input("Enter no\t")))
checkoddeven(int(input("Enter no\t")))

#Recursion
print("\nRecursion\n")
#print value from no to 1
def show(n):
  if(n==0):
    return
  print(n)
  show(n-1)
show(10)

#factorial with recursion 
def fact(fno):
  if fno ==0 or fno ==1:
    return 1
  else:
    return fact(fno-1) * fno   
print(fact(int(input("Enter no to find factorial\t"))))
print("\n")

#Practice questions
#write a recursive func to calculate sum of first n natural number
def cal_sum_num(no):
  if (no==0):
    return 0
  return cal_sum_num(no-1) + no
print(cal_sum_num(int(input("Enter a no to cal sum "))))
print("\n")

#Write a recursive func to print elements ascending order  in a list.
def showlstitem(lst:list, index):
  if len(lst) == index:
    return []
  return [lst[index]]+showlstitem(lst,index+1)
new_lst = [1,"a","A",10,12.2]
print(showlstitem(new_lst, 0),"\n", end= " ")

#Write a recursive func to print elements descending order in a list.
def showlstitem(lst:list, index):
  if index < 0:
    return []
  return [lst[index]]+showlstitem(lst,index-1)
new_lst = [1,"a","A",10,12.2]
print(showlstitem(new_lst,len(new_lst)-1),"\n", end= " ")