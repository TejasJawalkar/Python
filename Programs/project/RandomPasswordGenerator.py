import os, random, string
os.system("cls")

class generatePassword:
  rPassowrd=""
  def __init__(self,length):
    self.lPassword = length

  def generatePassword(self):
    passstring= string.ascii_letters+string.punctuation+string.digits
    self.rPassowrd = "".join([random.choice(passstring) for i in range(1,self.lPassword+1)])
    self.showpassword()
    
  def showpassword(self):
    print(self.rPassowrd)
    print(len(self.rPassowrd))

gp = generatePassword(12)
gp.generatePassword()
