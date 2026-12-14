# 1. Using Modules concept
# Create a class to store book details (bid, name, price and author).
# Write a menu driven program with following options:
# a. Add Book
# b. Display all books
# c. Search book by id
# d. Delete book by id
# Use dictionary to store all information.

from Manage import bookManage

class Main:
  def showmenu(self):
    bm=bookManage()
    while True:
      print(f"1.Add Book")
      print(f"2.Display Book")
      print(f"3.Search Book")
      print(f"4.Delete Book")
      print(f"5.Exit")

      choice=int(input("Enter your choice="))

      if choice==5:
        print("Thank you Visit again")

      elif choice ==1:
        bm.addBook()

      elif choice ==2:
        bm.displayBook()

      elif choice ==3:
        bm.searchyBook()

      elif choice ==4:
        bm.deleteBook()

      else:
        print("Invalide input..")
        break


m=Main()
m.showmenu()
      
      







