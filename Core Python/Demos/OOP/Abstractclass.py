from abc import ABC,abstractmethod
class Employee (ABC):
  def __init__(self,id,name,sal):
    self.id =id
    self.name =name
    self.sal =sal
  def getID(self):
    return self.id
  def setID(self,nId):
    self.id =nId
  def getName(self):
    return self.name
  def setName(self,nName):
    self.name= nName
  def getSal(self):
    return self.sal
  def setSal(self,nSal):
    self.sal=nSal
  def __str__(self):
    return f"Id ={self.id} Name={self.name} Salary={self.sal}"

  @abstractmethod
  def calsal(self):
    pass


class Hr(Employee):
  def __init__ (self, id, name, sal,com):
    super().__init__ (id, name, sal)
    self.com=com
  def getCom(self):
    return self.com
  def setCom(self,ncom):
    self.com =ncom

  def __str__(self):
    return super().__str__()+f"\tCom={self.com}"
  def calsal(self):
    print(f"Sal of HR = {self.com +self.sal}")

class dev(Employee):
  def __init__ (self, id, name, sal,bonus):
    super().__init__ (id, name, sal)
    self.bonus=bonus
  def getbonus(self):
    return self.bonus
  def setbonus(self,nbonus):
    self.com =nbonus
  def __str__(self):
    return super().__str__()+ f"\tBonus={self.bonus}"
  def calsal(self):
    print(f"Sal of Developer = {self.bonus +self.sal}")
    print("Developer method is running")

# e=Employee(11,"Rahul",12345)
d=dev(23,"Amla",1264,1000)
h=Hr(17,"ABD",23457,10003)
#e.calsal()
d.calsal()
print(h)