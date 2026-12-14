# Write an program to find greatest number between three digit.

num1 = int(input("enter the first digit:"))
num2 = int(input("enter the second digit:"))
num3 = int(input("enter the third digit:"))

if(num1 > num2):
  if(num1 > num3):
    print("number 1 is the greatest number between three!!")

elif(num2 > num3):
  print("number 2 is the greatest between these three!!")

else:
  print("number 3 is the greatest!!")

