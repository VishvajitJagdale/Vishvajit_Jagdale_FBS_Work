from Common import Book
# from main import Main

class bookManage:
    bookdetails={}

    def addBook(self):
        bookstore=None
        bid=int(input("Enter bookid if book="))
        if bid in bookManage.bookdetails:
            print("Id with this book already prsent ")
        else:
            # we can add different genrers of the book if possible
            name=input("Enter name of your book=")
            price=float(input("Enter price of your book="))
            author=input("Enter author of your book= ")
            bookstore=Book(bid,name,price,author)
        bookManage.bookdetails[bid]=bookstore

        

    def displayBook(self):
        if not bookManage.bookdetails:
            print("This book does not Exits...")

        else:
            for value in bookManage.bookdetails.values():
                print(f"{value}")



    def searchyBook(self):
        bid=int(input("Enter ID of your book ="))
        if bid in bookManage.bookdetails:
            print(bookManage.bookdetails[bid])
        else:
            print("Book with this ID is not present")


    def deleteBook(self):
        bid=int(input("Enter ID of your book="))
        if bid in bookManage.bookdetails:
            del bookManage.bookdetails[bid]
            print(f"{bid}bid is deleted successfully")

        else:
            print("Book with this ID is not present..")
            return
