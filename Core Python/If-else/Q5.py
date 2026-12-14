# 5. Accept the price from user. Ask the user if he is a student (user may say y or n). If he is a student and he has purchased more than 500 than discount is 20% otherwise discount is 10% But if he is not a student then if he has purchased more than 600 discount is 15% otherwise there is not discount.

student = input("Please mention you are student or not Y/N:").upper()
Amount = int(input("Enter the amount you want to spend:"))

if(student == "Y"):
  if(Amount >500):
    print("You can get discount upto 20%")

  else:
    print("You will get discount of 10% only")

else:
  if(Amount >600):
    print("You can get upto 15% in discount")

  else:
    print("Sorry there is no discount for you ")
