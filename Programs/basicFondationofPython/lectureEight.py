import os
os.system("cls")

#OOP in python
print("class and objects")
class student:
  name= "harshad"
  address= 'India'
  sclass= "btec-II"

s= student()
print(s.name," ",s.address," ",s.sclass)

print("\nConstructor")
class patient:
  def __init__(self):
    print("object is initiated")
  pname= "harshad"
  paddress= 'India'
  pward= "emergency"

p=patient()
print(p.pname," ",p.paddress," ",p.pward)
  
print("\nConstructor self and other parameter")
class patient:
  #default constructor
  def __int__(self): #creating as per needed
    pass
  
  #parameterised constructor
  def __init__(self,name,address,ward):
    self.pname= name
    self.paddress= address
    self.pward= ward

p=patient("Kumar","India","general")
print(p.pname," ",p.paddress," ",p.pward,"\n")
p1=patient("Kumar prada","India","icu")
print(p1.pname," ",p1.paddress," ",p1.pward,"\n")
  
print("\nMethods")
class patient:
  #parameterised constructor
  def __init__(self,name,address,ward):
    self.pname= name
    self.paddress= address
    self.pward= ward

  def showpatient_Data(self):
    print("Welcome "+self.pname+" \n")

p=patient("Kumar","India","general")
p1=patient("Kumar prada","India","icu")

p.showpatient_Data()
p1.showpatient_Data() 

#practice question
#Create student class that takes name and marks of three subject as argument in constructor, then create a method to print the average
class Students:
  def __init__(self,name,marks):
    self.pname= name
    self.marks= marks

  def calculate_average(self):
    sum=0
    for m in self.marks:
      sum+= m
    avg = sum / len(self.marks)-1
    return avg
p=Students("Kumar",[78,88,98])
p1=Students("Komal",[68,89,78])
p2=Students("pranit",[58,69,80])

print("Name: ",p.pname," Average percentage:",p.calculate_average())
print("Name: ",p1.pname," Average percentage:",p1.calculate_average())
print("Name: ",p2.pname," Average percentage:",p2.calculate_average())

print("\nStatic methods")
class calculator:
  @staticmethod
  def addition(a, b):
    return a+b
print(calculator.addition(20,30))
c= calculator()
print(c.addition(10,10))

print("\nsuper keyword")
print("\nproblem without super keyword")
class employee:
  def __init__(self):
    print("parent constructor")
class developer(employee):
  def __init__(self):
    print("child constructor get called only without super keyword")
d = developer()


print("\nwith super keyword")
class employee:
  def __init__(self):
    print("parent constructor")
class developer(employee):
  def __init__(self):
    super().__init__()
    print("child constructor and parent constructor get called when you used super() keyword")
d = developer()


print("\nwithout property decorator")
class employee:
  def __init__(self,salary):
    self.esalary = salary
  def get_salary(self):
    return self.esalary
e=employee(50000)
print(e.get_salary())

print("\nproperty decorator")
class employee:
  def __init__(self,salary):
    self.esalary = salary
  @property
  def get_salary(self):
    return self.esalary
e=employee(5000)
print(e.get_salary)

print("\npolymorphism: operator overloading")
class overloadingclass:
  def __init__(self,a,b):
    self.A = a
    self.B = b
  @property
  def addtion(self):
    return self.A+self.B
oc= overloadingclass(1,2)
print(oc.addtion)
oc= overloadingclass("Pyt","hon")
print("\n",oc.addtion)
oc= overloadingclass([1,2,3],[4,5,6])
print("\n",oc.addtion)
oc= overloadingclass((1,2,3),(4,5,6))
print("\n",oc.addtion)

print("\ndunder methods")
print("operation on complex no")
class operations:
  def __init__(self,real,img):
    self.realno=real
    self.imgno=img

  def show_number(self,operator):
    print(self.realno,"i",operator,self.imgno,"j")

  def __add__(self,num):
    newrealno = self.realno + num.realno
    newimgno = self.imgno + num.imgno
    return operations(newrealno,newimgno)

  def __sub__(self,num):
    newrealno = self.realno - num.realno
    newimgno = self.imgno - num.imgno
    return operations(newrealno,newimgno)
  
num1=operations(3,3)
num1.show_number("-")
num2 = operations(2,3)
num2.show_number("-") 
print("-----------")
num4= num1.__sub__(num2)
num4.show_number("-")


#practical question
"""Define a Circle class to create a circle with radius r using the constructor. Define an Area() method of the class which calculates the area of the circle. Define a Perimeter() method of the class which allows you to calculate the perimeter of the circle."""

class circle:
  pi=22/7
  def __init__(self,r):
    self.radius=r

  def area(self):
        return  self.pi*self.radius**2

  def perimeter(self):
    return  2*self.pi*self.radius

c = circle(5)
print(c.area(),"\n")
print(c.perimeter(),"\n")

""""Define a Employee class with attributes role, department & salary. This class also has showDetails method and create an Engineer class that inherits properties from Employee & has additional attributes: name & age."""
class employee:
  def __init__(self,role,department,salary):
    self.role=role
    self.department=department
    self.salary=salary

  def showDetails(self):
    print("role:",self.role," department:",self.department," salary:",self.salary,"\n")  

class Engineer(employee):
  def __init__(self, name,age):
    super().__init__("QA Engineer","QA","30000")
    self.name=name
    self.age=age

  def showDetails(self):
    print("name",self.name," age:",self.age," role:",self.role," department:",self.department," salary:",self.salary,"\n" )  

emp=Engineer("Harshad Mehta",45)
emp.showDetails()

"""3)	Create a class order which stores item & price. Use dunder function __gt__() to convey that: Order1 > order2 if price of order1 > price of order2"""
class order:
  def __init__(self,item,price):
    self.item= item
    self.price= price

  def __gt__(self, order2):
    return self.price > order2.price
  
o1 = order("chips",20)
o2 = order("tea",10)
print(o1 > o2)