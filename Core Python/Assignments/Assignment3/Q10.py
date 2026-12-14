# 8. Write a program to prompt user to enter userid and password. After verifying userid and password display a 4 digit random number and ask user to enter the same. If user enters the same number then show him success message otherwise failed. (Something like captcha) 

id = input("Enter your userid:")
password =input("Enter your password:")


correct_userid="Admin"
correct_password = "1234"
correct_message="7890"

if(correct_userid ==id and correct_password ==password):
  print("Access Granted")

  user_message = input("enter the number i show (7890):")

  if(correct_message ==user_message):
    print("Are you an Hacker?")


else:
  print("Invalide id or Password ")

