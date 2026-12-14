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
