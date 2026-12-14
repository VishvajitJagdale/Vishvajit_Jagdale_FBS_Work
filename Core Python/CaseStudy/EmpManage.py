from Employee import Employee
from HR import Hr
from Devloper import dev
class EmpManage:
  empdetails={}
  def addEmp(self):
    emp=None
    eid=int(input("Enter your employee id = "))
    if eid in EmpManage.empdetails:
      print("Employee already exits ..")
    else:
      ename=input("Enter Name of Employee = ")
      esal=float(input("Enter the salary of Employee = "))
      ch=int(input("1. for HR = \n 2. for Dev = "))

      if ch==1:
        com=float(input("Enter the commission of HR = "))
        emp=Hr(eid,ename,esal,com)

      elif ch==2:
        bonus=float(input("Enter bonus of Employee = "))
        emp=dev(eid,ename,esal,bonus)

      else:
        print("Invalid Details..")
      EmpManage.empdetails[eid]=emp


  def displayEmp(self):
    if not EmpManage.empdetails:
      print("Employee Not Exists.")

    else:
      for value in EmpManage.empdetails.values():
        print(f"{value}")

  def searchEmp(self):
    eid=int(input("Enter the id of employee you wnat to search = "))
    if eid in EmpManage.empdetails:
      print(EmpManage.empdetails[eid])
    else:
      print("Employee with this id is not present.")

  def updateEmp(self):
    eid=int(input("Enter the id of employee you wnat to search = "))
    if eid in EmpManage.empdetails:
      newName=input("Enter the updated name of employee = ")
      newsal=float(input("Enter updated salary of employee= "))
      EmpManage.empdetails[eid].setName(newName)
      EmpManage.empdetails[eid].setSal(newsal)
      print("New name updated Successfully...")

    
  def daleteEmp(self):
    eid=int(input("Enter the id of employee you wnat to search = "))
    if eid in EmpManage.empdetails:
      del EmpManage.empdetails[eid]
      print("employee with {eid} is deleted sussesfully...")

    else:
      print("employee not exist.")
      return
    
