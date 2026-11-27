import os
os.system("cls")

print("File input/output\n")
print("open operation on file\n")
f = open("././files/demo1.txt","r")
f.close()


print("open and read operation with size on file\n")
f = open("././files/demo1.txt","r")
data2 = f.read(10)
print(data2)
f.close()

print("\nopen and read operation without size on file\n")
f = open("././files/demo1.txt","r")
data = f.read()
print(data,"\n")
f.close()

# print("\nFile operations\n")
print("Creating file\n")
#with x mode
f = open("./files/demo1.txt","x")
data = f.write("this is python program")
print(data,"\n")
f.close()

#with w mode
f = open("././files/demo1.txt","r")
print("before writing into file content is:", f.read())
f = open("././files/demo1.txt","w")
f.write("this is python programming")
f.close()
f = open("././files/demo1.txt","r")
print("\n",f.read(),"\n")
f.close()

#readline()
os.system("cls")
print("\n reading line one by one")
f = open("././files/demo1.txt","w")
f.write("this is python programming\n")
f.write(" this is python program\n")
f.write(" this is python")
f.close()
f = open("././files/demo1.txt","r")
print("\n",f.readline(),"\n")
print(f.readline(),"\n")
print(f.readline(),"\n")
f.close()

print("\n reading all line")
f = open("././files/demo1.txt","r")
print(f.readlines(),"\n")
f.close()

print("\n reading all line")
f = open("././files/demo1.txt","r")
print(f.readlines(),"\n")
f.close()

print("\nwriting into file")
f = open("././files/demo1.txt","w")
f.write("this is python programming and i am already an .net developer holding experience 3.10 yrs")
f = open("././files/demo1.txt","r")
print(f.read(),"\n")
f.close()

f = open("././files/demo1.txt","r")
print(f.readlines())
f = open("././files/demo1.txt","a")
f.write("and my tech stack is angular, typescript, sql, ai assistted development, .net core, di, ef core, dapper.")
f = open("././files/demo1.txt","r")
print(f.read(),"\n")
f.close()

print("\nwriting multiple lines into file with list")
f = open("././files/demo1.txt","w")
frtlst= ["banana ","mango ","1 ","10.2"]
f.writelines(frtlst)
print(type(frtlst))
f = open("././files/demo1.txt","r")
print(f.read(),"\n")
f.close()

print("\nwriting multiple lines into file with tuple")
f = open("././files/demo1.txt","w")
frtlst= ("banana ","mango ","1 ","10.2","Parrot")
print(type(frtlst))
f.writelines(frtlst)
f = open("././files/demo1.txt","r")
print(f.read(),"\n")
f.close()

#moving pointer in file seek()
print("\nseek(offset,whence=0)")
f = open("././files/demo1.txt","w")
f.write("Python")
f = open("././files/demo1.txt","r")
f.seek(6)
print(f.read())
print(f.tell(),"\n")
f.close()

print("\nseek(offset,whence=1)")
f = open("././files/demo1.txt","rb")
print("Initial position",f.tell())
print(f.read(2))
print("after read position",f.tell())
f.seek(2,1)
print("New position",f.tell(),"\n")
f.close()

print("\nseek(offset,whence=2)")
f = open("././files/demo1.txt","rb")
print(f.read())
f.seek(-4,2)
print(f.tell())
print(f.read(),"\n")
f.close()

f = open("././files/demo1.txt","rb")
print("before reading 3 bytes in file pinter location is",f.tell())
print("reading 3 bytes",f.read(3))
print("after reading 3 bytes from file pointer is:",f.tell())
print("after reading 3 bytes",f.read(3))
f.close()

print("flush data")
f=open("././files/demo1.txt","r+")
print(f.readlines())
f.flush()
f.write("advance python")
f.seek(0)
print(f.readlines())
f.close()

print("changing file size")
f=open("././files/demo1.txt","r+")
f.truncate(5)
print(f.readlines())
f=open("././files/demo1.txt","r+")
f.truncate(20)
f.close()

print("check file is readable")
f=open("././files/demo1.txt","r")
print(f.readable())
f.close()

print("\ncheck file is writable")
f=open("././files/demo1.txt","w")
print(f.writable())
f.close()

print("\ncheck file is pointer is accessed randomly.")
f=open("././files/demo1.txt","w")
print(f.seekable())
f.close()

print("\nGetting file descriptor.")
f=open("././files/demo1.txt","w")
print(f.fileno())
f.close()

print("\nChecking terminal connection.")
f=open("././files/demo1.txt","w")
print(f.isatty())
f.close()

print("\nChecking terminal connection using 'with open()'.")
with open("././files/demo1.txt","w") as f:
  print(f.isatty())
print(f.seekable())

print("removing file and check exists")
if os.path.exists("././files/demo1.txt"):
  os.remove("././files/demo1.txt")
  print("file removed")
else:
  print("file not available")

#Practice questions
"""
Create a new file practice.txt using python, and add the following text.
Hi everyone
We are learning file i/o
Using .Net core C#
I like programming in .net core C#
"""
with open("././files/practice.txt","w+") as f:
  content="Hi everyone\nWe are learning file i/o\nUsing .net core C#\nI like programming in .net core C#"
  f.write(content)
  f.seek(0)
  print(f.read(),"\n")

#Replace all occurrences of “.net core C#” with “python” in above file.
#without function
with open("././files/practice.txt","r+") as f:
  f.seek(0)
  strlist= f.read()
  strlist=strlist.replace(".net core C#","python")
  f.seek(0)
  f.write(strlist)
  f.truncate() #it will remove extra content after replacing python if there any
  f.seek(0)
  print(f.read(),"\n")

#without function
def replace_occurence(find_str,replace_str):
  with open("././files/practice.txt","r+") as f:
    f.seek(0)
    strlist=f.read()
    strlist=strlist.replace(find_str,replace_str)
    f.seek(0)
    f.write(strlist)
    f.truncate()
    f.seek(0)
    return(f.read())
print(replace_occurence(".Net core C#","python"),"\n")
print(replace_occurence("python",".Net core C#"),"\n")

#Search if the word learning is exists in the file or not 
# without function
with open("././files/practice.txt","r+") as f:
  if(f.read().find("learning")):
    print("word 'learning' found in file")
  else:
    print("word 'learning' not found in file")

#with function
def fine_substring(substr):
  isFound = ""
  with open("././files/practice.txt","r+") as f:
    if(f.read().find(substr)!=-1):
      isFound = substr+" Found in file content"
    else:
      isFound = substr+ " Not Found in file content"
  return isFound
print(fine_substring("learning"),"\n")
print(fine_substring("xlearning"),"\n")

#find in which line of the file does the word “learning” occur first, print -1 if no word found
#with function and while loop
def find_word_in_line(word):
  data = True
  line_no= 1
  with open("././files/practice.txt","r+") as f:
    while data:
      data= f.readline()
      if (word in data):
        return line_no
      line_no+=1
  return -1 
print("found on line ",find_word_in_line("learning"),"\n")
print("found on line ",find_word_in_line("xlearning"),"\n")

#with function and for loop
def find_word_in_line(word):
  line_no= 1
  with open("././files/practice.txt","r+") as f:
    for data in f:
      if word in data:
        return line_no
      line_no+=1
  return -1
print("found on line ",find_word_in_line("learning"),"\n")
print("found on line ",find_word_in_line("xlearning"),"\n")

def cretefile(filepath,filecontent):
  with open(filepath,"w+") as f:
    for i, content in enumerate(filecontent):
      f.write(str(content))
      if i!=len(filecontent)-1:
        f.write(", ")
    f.seek(0)
    print(f.read())

nolst = [1,2,35,76,12,90,44,22,11,10,100,99,55,64,"32"]
cretefile("././files/practiceno.txt",nolst)

#From a file containing numbers separated by comma, print the count of even numbers.
#with function and for loop
def find_everno_count():
  count=0
  with open("././files/practiceno.txt","r") as f:
    for num in f.read().split(", "):  
      if int(num)%2==0:
        count+=1 
  return count
print("with for loop",find_everno_count())

#with function and while loop
def find_everno_count():
  count=0
  num = 0
  with open("././files/practiceno.txt","r") as f: 
    nums= f.read().split(", ")
    while num < len(nums):
      if int(nums[num])%2==0:
        count+=1
      num+=1 
  return count
print("with for loop", find_everno_count())


