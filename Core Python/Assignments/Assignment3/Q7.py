# 7. Write a program to check if user has entered correct userid and password. 

id = input("Enter your userid:")
password =input("Enter your password:")

correct_userid="Admin"
correct_password = "1234"

if(correct_userid ==id and correct_password ==password):
  print("Access Granted")

else:
  print("Invalide id or Password ")

