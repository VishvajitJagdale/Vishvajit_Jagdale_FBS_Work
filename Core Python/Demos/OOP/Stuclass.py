class Student:
  sCount=0
  def __init__(self, frn,name, batch):
    self.frn=frn
    self.name=name
    self.batch=batch
    Student.sCount+=1
  def getFRN(self):
    return self.frn
  def setFRN(self,nfrn):
    self.frm=nfrn
  def getName(self):
    return self.name
  def setName(self,nName):
    self.name=nName

  def getBatch(self):
    return self.batch
  def setBatch(self,nBatchName):
    self.batch=nBatchName

  def display(self):
    print(f"FRN ={self.frn} Name={self.name} Batch={self.batch}")


class PlacedStudent(Student):
  def __init (self, frn, name, batch,cName):
    super().__init__(frn, name, batch)
    self.cName=cName
  def setcName(self,cName):
    self.cName=cName
  def getcName(self):
    return self.cName
  def disply(self):
    super().display()
    print(f"CName= {self.cName}")


s1 = Student(12,"Vishvajit", "AugPython")
s2 =PlacedStudent(14,"Rohan", "Sep2026" "TCS")
s2.display()
print(Student.sCount)







