class Employee:
  def __init__(self,id,name,sal):
    self.id = id
    self.name =name
    self.sal = sal

  def getID(self):
    return self.id
  def setID(self ,newID):
    self.id = newID

  def getname(self):
      return self.name
  def setName(self ,newName):
      self.name = newName

  def getsal(self):
      return self.sal
  def setSal(self ,newSal):
      self.sal = newSal

  def display(self):
    print(f"ID ={self.id} Name={self.name} Sal={self.sal}")


e1=Employee(12,"Sachin",12345)
e2 =Employee(18,"Virat",23432)

e1.display()
e2.display()

print(e1.getname())
e1.setName("Smriti")
print(e1.getname())
