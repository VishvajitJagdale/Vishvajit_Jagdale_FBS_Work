class Student:
  def __init__(self,id,name,marks):
    self.id = id
    self.name =name
    self.marks = marks

  def getID(self):
    return self.id
  def setID(self ,newID):
    self.id = newID

  def getname(self):
      return self.name
  def setName(self ,newName):
      self.name = newName

  def getmarks(self):
      return self.marks
  def setmarks(self ,newmarks):
      self.marks = newmarks

  def display(self):
    print(f"ID ={self.id} Name={self.name} Sal={self.marks}")


s1=Student(12,"Sachin",67)
s2 =Student(18,"Virat",85)

s1.display()
s2.display()

print(s1.getname())
s2.setName("Smriti")
print(s2.getname())
