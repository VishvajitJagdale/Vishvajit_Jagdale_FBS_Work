from Employee import Employee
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