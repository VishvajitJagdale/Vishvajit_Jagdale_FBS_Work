from Employee import Employee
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