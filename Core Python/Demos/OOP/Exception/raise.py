# try:
#   no1=int(input("Enterr your 1 number ="))
#   no2=int(input("Enterr your 2 number ="))

#   if no2 <=0:
#     raise Exception ("Aare o budbak... zero se kon devide karta hai be...")

#   else:
#     print(no1 // no2)

# except Exception as e:
#   print(e)

from userdefine import Ageerr

try:
  age=int(input("Enter your age="))

  if age<18:
    raise Ageerr (age)

  else:
    print("Your are eligible to became a pro coder")

except Exception as e:
  print(e)

