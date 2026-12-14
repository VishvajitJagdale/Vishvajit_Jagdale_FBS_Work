# Accept three sides of triagnle from the user and determine if its an equilateral, isoscales or scalene.


side1 = int(input("enter the first side:"))
side2 = int(input("enter the second side of triangle:"))
side3 = int(input("enter the third side of triangle:"))

if(side1 == side2 ==side3):
  print("The triangle is an Equalateral Triangle!!")

elif(side1 ==side2 or side2 == side3 or side3 == side1):
  print("The triangle is an isoscales !!")

elif(side1 !=side2 != side3):
  print("The triangle is an scalene triangle!!")

else:
  print("Enter valide sides of triangle!!")

