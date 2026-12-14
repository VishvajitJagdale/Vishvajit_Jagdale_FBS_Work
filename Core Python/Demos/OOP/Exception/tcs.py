list=[]
try:
  n=int(input("Enter your number="))
  for i in range(n):
    no=int(input("Enter numbers to add ="))
    list.append(no)
    
except Exception as e:
  print( f"Exception occured=",e)

else:
  print(list)



# without append method
# list=[]
# try:
#   n=int(input("Enter your number="))
#   list=[0]*n
#   for i in range(n):
#     no=int(input("Enter numbers to add ="))
#     list[i]=no
  
    
# except Exception as e:
#   print( f"Exception occured=",e)

# else:
#   print(list)


