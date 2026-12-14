from EmpManage import EmpManage
class main:
  def login():
    userid=input("Enter your user id = ")
    passw=input("Enter your password = ")
    if userid=="Admin" and passw=="1234":
      m=main()
      m.showMenu()
    else:
      print("Invalid Details...")

  def showMenu(self):
    em=EmpManage()
    while True:
      print("1.Add Employee")
      print("2.Display Employee")
      print("3.Search Employee")
      print("4.Update Employee")
      print("5.Delete Employee")
      print("6.Exit Employee")
      cho=int(input("Enter your choice = "))
      if cho==1:
        em.addEmp()
      elif cho ==2:
        em.displayEmp()
      elif cho ==3:
        em.searchEmp()
      elif cho ==4:
        em.updateEmp()
      elif cho ==5:
        em.daleteEmp()
      elif cho ==6:
        print("Thank you Aap Ghar Jaa Sakte ho...")
      else:
        print("Invalid Input")
        break


main.login()








