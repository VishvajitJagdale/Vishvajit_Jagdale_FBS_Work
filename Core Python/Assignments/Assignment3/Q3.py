# Write a program to input angles of a triangle and check whether triangle is valid or not. 

angle1 =int(input("Enter the first angle:"))
angle2 =int(input("Enter the second angle:"))
angle3 =int(input("Enter the third angle:"))

Angle =angle1+angle2+angle3

if(Angle ==180):
  print("Its an Triagnle")

elif(Angle>180):
  print("Its not an Triangle")

else:
  print("Its not Triangle")