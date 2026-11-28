import random
import os
os.system("cls")

print("Guess the number")
targetNo= random.randint(1,100)
count =1
while True:
  userInput = input("Enter Guessed Number and to exit enter Q you have 5 chance ")

  if count >= 5:
    os.system("cls")
    print("you reched the limit..better luck next time")
    exit()
  
  if(userInput=="Q"):
    exit()

  if(int(userInput) == targetNo):
    print("you guessed correctly success")
    break
  elif int(userInput)<targetNo:
    print("Guessed no is smaller than target no")
  else:
    print("Guessed no is greater than target no")

  count +=1

print("-----Game Over-----")