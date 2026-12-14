# 1. Write a program to prompt user to enter userid and password. If Id and  password is incorrect give him chance to re-enter the credentials. Let him try 3  times. After that program to terminate. 


Original_Userid="Admin"
Original_Password ="1234"

Attempts =3

for i in range(1,Attempts+1):
  user_id=input("Enter your userid: ")
  password =input("Enter your password:")
  if(Original_Userid==user_id and Original_Password==password ):
    print("Access Granted!!")
    break
  else:
    print("Re-enter your credential ")
    continue

else:
  print("Access Denied!!")
    

  

